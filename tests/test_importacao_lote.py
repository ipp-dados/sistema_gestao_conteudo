import json
from pathlib import Path
from re import subn
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch

import streamlit as st
from streamlit.testing.v1 import AppTest

from importacao_conteudos import analisar_lote, modelo_lote
from repositorio_sheets import (
    COLUNA_PLANILHA, cadastrar_conteudo, cadastrar_planilha_indicadores,
    cadastrar_projeto, listar_conteudos, listar_planilhas_indicadores, listar_projetos,
)


class TesteLote(TestCase):
    def setUp(self):
        pasta = self.enterContext(TemporaryDirectory())
        self.enterContext(patch.object(st, "secrets", {
            "dev": {"armazenamento": "csv", "arquivo_csv": str(Path(pasta) / "teste.csv")},
            "multiprojeto": {"habilitado": True},
        }))
        cadastrar_projeto("Teste")
        self.projeto = listar_projetos()[0]["id_projeto"]
        self.identificador = cadastrar_planilha_indicadores(self.projeto, "A", "drive:teste")
        self.planilha, = listar_planilhas_indicadores(self.projeto)
        self.dados = json.loads(modelo_lote(self.projeto, self.planilha))
        self.item = self.dados["conteudos"][0]
        self.item["fonte_texto"] = "Fonte de teste"

    def test_lote_misto(self):
        self.assertEqual(self.dados["projeto"][COLUNA_PLANILHA], self.identificador)
        self.assertEqual(self.item["arquivos_dados"], ["drive:teste"])
        self.dados["conteudos"] = [
            dict(self.item, id_conteudo=x) for x in ("novo", "a", " a ", "cadastrado", 42, "")
        ] + [None, dict(self.item, fonte_texto=" "), dict(self.item, arquivos_dados=["outro.csv"])]
        registros = [{"id_projeto": self.projeto, "id_conteudo": "cadastrado"},
                     {"id_projeto": "outro", "id_conteudo": "novo"}]
        validos, erros = analisar_lote(self.dados, self.projeto, self.planilha, registros)
        self.assertEqual(list(validos), ["novo"])
        self.assertEqual(len(erros), 8)
        self.assertEqual([e["Item"] for e in erros if e["Tipo"] == "Duplicado"], [2, 3, 4])
        self.dados["projeto"][COLUNA_PLANILHA] = "outra"
        with self.assertRaisesRegex(ValueError, "planilha"):
            analisar_lote(self.dados, self.projeto, self.planilha, [])

    def test_app_lote_concorrente(self):
        usuario = Mock(is_logged_in=True, tokens={"access": "ficticio"})
        usuario.get.return_value = "teste@example.com"
        self.enterContext(patch.object(st, "user", usuario))
        codigo, n = subn(r"(?ms)^USUARIOS_AUTORIZADOS = \{.*?^\}",
                         'USUARIOS_AUTORIZADOS = {"teste@example.com"}',
                         (Path(__file__).resolve().parents[1] / "app.py").read_text(encoding="utf-8"))
        self.assertEqual(n, 1)
        self.enterContext(patch("conexao_drive.listar_csvs_drive", return_value={"drive:teste": "Indicadores.csv"}))
        app = AppTest.from_string(codigo, default_timeout=15).run()
        app.sidebar.selectbox(key="projeto_contexto").select(self.projeto).run()
        app.sidebar.selectbox(key="planilha_contexto").select(self.identificador).run()
        app.sidebar.radio[0].set_value("Importação de conteúdos").run()
        next(r for r in app.radio if r.label == "Origem do JSON").set_value("Colar JSON").run()
        self.dados["conteudos"] = [dict(self.item, id_conteudo=i) for i in ("a", "b")]
        app.text_area[0].set_value(json.dumps(self.dados)).run()
        next(b for b in app.button if b.label == "Limpar seleção").click().run()
        self.assertFalse(app.checkbox)
        next(b for b in app.button if b.label == "Selecionar todos os válidos").click().run()
        self.assertEqual(app.multiselect[0].value, ["a", "b"])
        app.checkbox[0].check().run()
        next(s for s in app.selectbox if s.label == "Situação inicial").select("Em revisão").run()
        self.assertFalse(app.checkbox[0].value)
        app.checkbox[0].check().run()
        cadastrar_conteudo({"id_projeto": self.projeto, COLUNA_PLANILHA: self.identificador,
                            "id_conteudo": "a", "titulo": "Cadastro concorrente"})
        next(b for b in app.button if b.label == "Importar conteúdos novos").click().run()
        self.assertFalse(app.exception)
        self.assertFalse(app.checkbox[0].value)
        self.assertEqual(app.multiselect[0].value, ["b"])
        registro, = listar_conteudos(True)
        self.assertEqual(registro["titulo"], "Cadastro concorrente")

    def test_colagem_selecao_e_retomada(self):
        self.dados["conteudos"] = [
            dict(self.item, id_conteudo=x, arquivos_dados=[], status="Aprovado")
            for x in ("um", "dois", "tres")
        ]
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app_visual_demo.py"),
                                default_timeout=15).run()
        app.sidebar.selectbox(key="projeto_contexto").select(self.projeto).run()
        app.sidebar.selectbox(key="planilha_contexto").select(self.identificador).run()
        app.sidebar.radio[0].set_value("Importação de conteúdos").run()
        next(r for r in app.radio if r.label == "Origem do JSON").set_value("Colar JSON").run()
        app.text_area[0].set_value("{").run()
        self.assertIn("linha", app.error[0].value)
        app.text_area[0].set_value(json.dumps(self.dados)).run()
        self.assertFalse(app.exception)
        app.checkbox[0].check().run()
        app.multiselect[0].unselect("tres").run()
        self.assertFalse(app.checkbox[0].value)
        self.assertEqual(len(app.dataframe[0].value), 2)
        self.assertEqual(listar_conteudos(), [])

        def importar():
            app.checkbox[0].check().run()
            next(b for b in app.button if b.label == "Importar conteúdos novos").click().run()
            self.assertFalse(app.exception)

        def interromper(registro):
            if registro["id_conteudo"] == "dois":
                raise OSError("detalhe interno")
            cadastrar_conteudo(registro)

        with patch("importacao_conteudos.cadastrar_conteudo", side_effect=interromper):
            importar()
        self.assertIn("confirmadas: 1", app.error[0].value)
        self.assertNotIn("detalhe interno", app.error[0].value)
        self.assertFalse(app.checkbox[0].value)
        self.assertEqual(app.multiselect[0].value, ["dois"])
        importar()
        self.assertTrue(app.success)
        registros = listar_conteudos(True)
        self.assertEqual([r["id_conteudo"] for r in registros], ["um", "dois"])
        for r in registros:
            self.assertEqual(r["status"], "Rascunho")
            self.assertEqual(r["csv_associado"], "drive:teste")
            self.assertEqual(r[COLUNA_PLANILHA], self.identificador)
