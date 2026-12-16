from pathlib import Path
from re import subn
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock, patch

import pandas as pd
from googleapiclient.errors import HttpError
from google.auth.exceptions import RefreshError
from streamlit.testing.v1 import AppTest

import conexao_drive
import importador_json
import repositorio_sheets
from armazenamento_local import AbaCSV
from repositorio_sheets import COLUNAS

EMAIL = "editor@example.com"
REFERENCIA = "drive:arquivo-1"
APP = Path(__file__).resolve().parents[1] / "app.py"
REGISTRO = dict(zip(COLUNAS, (
    "projeto", "101", "Conteúdo", "Descrição", "Texto", "Aprovado",
    REFERENCIA, "2026-12-01T12:00:00+00:00", "Fonte",
)))


class TesteClienteCSVDrive(TestCase):
    def test_lista_vazia_retorna_sem_opcoes(self):
        with patch.object(conexao_drive, "conectar_drive") as conectar:
            listar = conectar.return_value.files.return_value.list
            listar.return_value.execute.return_value = {"files": []}
            self.assertEqual(conexao_drive.listar_csvs_drive(), {})

    def test_lista_paginada_filtra_e_distingue_homonimos(self):
        with patch.object(conexao_drive, "conectar_drive") as conectar:
            listar = conectar.return_value.files.return_value.list
            csv = {"name": "indicadores.csv", "mimeType": "text/csv"}
            listar.return_value.execute.side_effect = [
                {"files": [dict(csv, id="a"), dict(csv, id="lixeira", trashed=True)],
                 "nextPageToken": "proxima"},
                {"files": [dict(csv, id="b"), {"id": "c", "name": "imagem.png"}]},
            ]
            opcoes = conexao_drive.listar_csvs_drive()

        self.assertEqual(set(opcoes), {"drive:a", "drive:b"})
        self.assertNotEqual(opcoes["drive:a"], opcoes["drive:b"])
        self.assertEqual([chamada.kwargs["pageToken"] for chamada in listar.call_args_list],
                         [None, "proxima"])

    def test_leitura_por_id_apos_renomear(self):
        with patch.object(conexao_drive, "conectar_drive") as conectar, patch.object(
            conexao_drive, "MediaIoBaseDownload"
        ) as download:
            arquivos = conectar.return_value.files.return_value
            arquivos.get.return_value.execute.return_value = {
                "name": "renomeado.csv", "mimeType": "text/csv",
            }

            def baixar(buffer, pedido, *, chunksize):
                buffer.write(b"indicador,valor\nalfa,3\n")
                return Mock(next_chunk=Mock(return_value=(None, True)))

            download.side_effect = baixar
            nome, dados = conexao_drive.ler_csv_drive(REFERENCIA)

        arquivos.get_media.assert_called_once_with(fileId="arquivo-1")
        self.assertEqual(nome, "renomeado.csv")
        self.assertEqual(dados.to_dict("records"), [{"indicador": "alfa", "valor": 3}])

    def test_falhas_de_api_nao_expoem_detalhes(self):
        falhas = [
            (conexao_drive.TokenDriveIndisponivel("segredo"), "novamente"),
            (RefreshError("segredo"), "novamente"),
            (HttpError(SimpleNamespace(status=401, reason="segredo"), b"segredo"), "novamente"),
            (HttpError(SimpleNamespace(status=403, reason="segredo"), b"segredo"), "permissão"),
            (HttpError(SimpleNamespace(status=404, reason="segredo"), b"segredo"), "não foi encontrado"),
            (TimeoutError("segredo"), "Tente novamente"),
        ]
        for falha, mensagem in falhas:
            with self.subTest(falha=type(falha)), patch.object(
                conexao_drive, "conectar_drive", side_effect=falha
            ):
                for operacao, argumentos in (
                    (conexao_drive.listar_csvs_drive, ()),
                    (conexao_drive.ler_csv_drive, (REFERENCIA,)),
                ):
                    with self.assertRaisesRegex(conexao_drive.ErroCSVDrive, mensagem) as erro:
                        operacao(*argumentos)
                    self.assertNotIn("segredo", str(erro.exception))

    def test_rejeita_csv_invalido_e_tamanho_excessivo(self):
        with patch.object(conexao_drive, "conectar_drive") as conectar, patch.object(
            conexao_drive, "MediaIoBaseDownload"
        ) as download:
            obter = conectar.return_value.files.return_value.get.return_value.execute
            obter.return_value = {"name": "dados.csv", "size": conexao_drive.LIMITE_CSV_DRIVE + 1}
            with self.assertRaisesRegex(conexao_drive.ErroCSVDrive, "limite"):
                conexao_drive.ler_csv_drive(REFERENCIA)
            download.assert_not_called()

            obter.return_value = {"name": "dados.csv"}
            for conteudo, mensagem in ((b"\xff", "UTF-8"), (b"coluna\n", "registros"),
                                        (b"x" * (conexao_drive.LIMITE_CSV_DRIVE + 1), "limite")):
                with self.subTest(mensagem=mensagem):
                    def baixar(buffer, pedido, *, chunksize):
                        buffer.write(conteudo)
                        return Mock(next_chunk=Mock(return_value=(None, True)))

                    download.side_effect = baixar
                    with self.assertRaisesRegex(conexao_drive.ErroCSVDrive, mensagem):
                        conexao_drive.ler_csv_drive(REFERENCIA)


class TesteInterfaceCSVDrive(TestCase):
    def simular(self, alvo, **opcoes):
        ajuste = patch(alvo, **opcoes)
        self.addCleanup(ajuste.stop)
        return ajuste.start()

    def setUp(self):
        self.usuario = Mock(is_logged_in=True, tokens={"access": "ficticio"})
        self.usuario.get.return_value = EMAIL
        self.simular("streamlit.user", new=self.usuario)
        self.simular("streamlit.secrets", new={})
        self.registros = self.simular("repositorio_sheets.listar_conteudos",
                                     return_value=[REGISTRO.copy()])
        self.cadastrar = self.simular("repositorio_sheets.cadastrar_conteudo")
        self.atualizar = self.simular("repositorio_sheets.atualizar_conteudo")
        self.listar = self.simular("conexao_drive.listar_csvs_drive",
                                  return_value={REFERENCIA: "dados.csv", "drive:novo": "novo.csv"})
        self.ler = self.simular("conexao_drive.ler_csv_drive",
                               return_value=("dados.csv", pd.DataFrame({"valor": [42]})))
        self.simular("leitor_csv.listar_csvs", return_value=["local.csv"])
        self.ler_local = self.simular("leitor_csv.ler_csv",
                                      return_value=pd.DataFrame({"local": [1]}))

    def abrir(self, pagina):
        codigo, substituicoes = subn(
            r"(?ms)^USUARIOS_AUTORIZADOS = \{.*?^\}",
            f"USUARIOS_AUTORIZADOS = {{{EMAIL!r}}}", APP.read_text(encoding="utf-8"),
        )
        self.assertEqual(substituicoes, 1)
        app = AppTest.from_string(codigo, default_timeout=15).run()
        app.radio[0].set_value(pagina).run()
        self.assertFalse(app.exception)
        return app

    def clicar(self, app, rotulo, ocorrencia=0):
        botoes = [botao for botao in app.button if botao.label == rotulo]
        botoes[ocorrencia].click().run()
        self.assertFalse(app.exception)

    def test_cadastro_previa_sem_gravar_e_salvamento_por_id(self):
        app = self.abrir("Conteúdos")
        app.selectbox(key=f"csv_cadastro_{EMAIL}_0").select(REFERENCIA)
        self.clicar(app, "Ver prévia do Drive")
        self.assertTrue(any("valor" in tabela.value.columns for tabela in app.dataframe))
        self.cadastrar.assert_not_called()
        for campo in app.text_input:
            if campo.label in ("ID do projeto", "Código do conteúdo", "Título"):
                campo.set_value("teste")
        for campo in app.text_area:
            if campo.label in ("Descrição", "Origem do texto"):
                campo.set_value("teste")
        self.clicar(app, "Salvar conteúdo")
        self.assertEqual(self.cadastrar.call_args.args[0]["csv_associado"], REFERENCIA)
        self.assertEqual(app.selectbox(key=f"csv_cadastro_{EMAIL}_1").value, "")

    def test_consulta_e_indicadores_leem_sem_gravar(self):
        app = self.abrir("Conteúdos")
        self.ler.assert_not_called()
        self.clicar(app, "Visualizar CSV associado")
        self.ler.assert_called_once_with(REFERENCIA)
        app.radio[0].set_value("Indicadores").run()
        self.ler_local.assert_called_once_with("local.csv")
        app.selectbox(key=f"csv_indicadores_{EMAIL}").select("drive:novo").run()
        self.assertFalse(app.exception)
        self.ler.assert_called_with("drive:novo")
        self.cadastrar.assert_not_called()
        self.atualizar.assert_not_called()

    def test_edicao_previa_e_substituicao_explicita(self):
        app = self.abrir("Conteúdos")
        app.selectbox(key=f"csv_edicao_{EMAIL}_projeto|101").select("drive:novo")
        self.clicar(app, "Ver prévia do Drive", ocorrencia=1)
        self.atualizar.assert_not_called()
        self.ler.assert_called_once_with("drive:novo")
        self.clicar(app, "Atualizar conteúdo")
        dados, original = self.atualizar.call_args.args
        self.assertEqual(dados["csv_associado"], "drive:novo")
        self.assertEqual(original["csv_associado"], REFERENCIA)

    def test_sair_da_edicao_sem_salvar_preserva_vinculo(self):
        app = self.abrir("Conteúdos")
        chave = f"csv_edicao_{EMAIL}_projeto|101"
        app.selectbox(key=chave).select("drive:novo")
        self.clicar(app, "Ver prévia do Drive", ocorrencia=1)
        app.radio[0].set_value("Início").run()
        app.radio[0].set_value("Conteúdos").run()
        self.assertFalse(app.exception)
        self.assertEqual(app.selectbox(key=chave).value, REFERENCIA)
        self.atualizar.assert_not_called()

    def test_edita_outro_campo_com_vinculo_indisponivel_ou_legado(self):
        for referencia in (REFERENCIA, "local.csv;antigo.csv"):
            with self.subTest(referencia=referencia):
                self.atualizar.reset_mock()
                self.registros.return_value = [dict(REGISTRO, csv_associado=referencia)]
                self.usuario.tokens = {}
                app = self.abrir("Conteúdos")
                self.assertEqual(app.selectbox(key=f"csv_edicao_{EMAIL}_projeto|101").value,
                                 referencia)
                self.clicar(app, "Atualizar conteúdo")
                self.assertEqual(self.atualizar.call_args.args[0]["csv_associado"], referencia)
        self.listar.assert_not_called()
        self.ler.assert_not_called()

    def test_falha_impede_substituir_csv_e_conflito_mantem_snapshot(self):
        app = self.abrir("Conteúdos")
        self.ler.side_effect = conexao_drive.ErroCSVDrive("Arquivo indisponível.")
        app.selectbox(key=f"csv_edicao_{EMAIL}_projeto|101").select("drive:novo")
        self.clicar(app, "Atualizar conteúdo")
        self.assertIn("indisponível", app.error[0].value)
        self.atualizar.assert_not_called()

        self.ler.side_effect = None
        self.atualizar.side_effect = ValueError("Conteúdo alterado por outra pessoa.")
        self.clicar(app, "Atualizar conteúdo")
        self.assertIn("outra pessoa", app.error[0].value)
        self.assertEqual(self.atualizar.call_args.args[1]["csv_associado"], REFERENCIA)

    def test_exportacao_mantem_referencia_sem_ler_anexo(self):
        download = self.simular("streamlit.download_button")
        enviar = self.simular("conexao_drive.enviar_csv_drive",
                              return_value="https://drive.google.com/open?id=exportado")
        app = self.abrir("Exportação de conteúdos")
        dados = download.call_args.kwargs["data"]
        self.assertIn(REFERENCIA.encode(), dados)
        app.checkbox[0].check().run()
        self.clicar(app, "Enviar ao Google Drive")
        enviar.assert_called_once_with(dados)
        self.listar.assert_not_called()
        self.ler.assert_not_called()

    def test_indicadores_filtra_por_projeto_sem_misturar_referencias(self):
        self.registros.return_value = [
            dict(REGISTRO, id_projeto=1, csv_associado=REFERENCIA),
            dict(REGISTRO, id_projeto="1", csv_associado="local.csv; antigo.csv"),
            dict(REGISTRO, id_projeto=2, csv_associado=REFERENCIA),
            dict(REGISTRO, id_projeto=2, csv_associado="drive:novo"),
            dict(REGISTRO, id_projeto=3, csv_associado="drive:indisponivel"),
        ]
        app = self.abrir("Indicadores")
        chave_projeto = f"projeto_indicadores_{EMAIL}"
        chave_csv = f"csv_indicadores_{EMAIL}"
        for projeto, opcoes in (
            ("1", ["local.csv", "dados.csv"]),
            ("2", ["dados.csv", "novo.csv"]),
        ):
            app.selectbox(key=chave_projeto).select(projeto).run()
            self.assertFalse(app.exception)
            self.assertEqual(app.selectbox(key=chave_csv).options, opcoes)
        app.selectbox(key=chave_projeto).select("3").run()
        self.assertFalse(app.exception)
        self.assertFalse(any(campo.key == chave_csv for campo in app.selectbox))
        self.cadastrar.assert_not_called()
        self.atualizar.assert_not_called()


class TestePersistenciaAssociacao(TestCase):
    def test_mantem_nove_colunas_e_detecta_conflito_no_csv_local(self):
        with TemporaryDirectory() as pasta:
            aba = AbaCSV(Path(pasta) / "teste.csv")
            with patch.object(repositorio_sheets, "conectar_planilha", return_value=aba):
                repositorio_sheets.cadastrar_conteudo(REGISTRO)
                original, = repositorio_sheets.listar_conteudos()
                self.assertEqual(list(original), COLUNAS)
                self.assertEqual(len(original), 9)
                self.assertEqual(original["csv_associado"], REFERENCIA)
                repositorio_sheets.atualizar_conteudo(
                    dict(original, csv_associado="drive:novo"), original
                )
                with self.assertRaisesRegex(ValueError, "csv_associado"):
                    repositorio_sheets.atualizar_conteudo(original, original)
                atual, = repositorio_sheets.listar_conteudos()
                self.assertEqual(atual["csv_associado"], "drive:novo")

    def test_importacao_continua_preservando_lista_legada(self):
        conteudo = dict(REGISTRO, arquivos_dados=["local.csv", "antigo.csv"])
        resultado = importador_json.preparar_conteudo_sheets("projeto", conteudo)
        self.assertEqual(resultado["csv_associado"], "local.csv;antigo.csv")
