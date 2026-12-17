from pathlib import Path
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock, patch

import streamlit as st
from google.auth.exceptions import RefreshError
from googleapiclient.errors import HttpError
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"
EMAIL_AUTORIZADO = "autorizado@example.com"
LINK = "https://drive.google.com/open?id=arquivo-de-teste"
APROVADO = {"id_conteudo": "aprovado", "status": "Aprovado", "titulo": "Aprovado"}
RASCUNHO = {"id_conteudo": "rascunho", "status": "Rascunho", "titulo": "Rascunho"}


class TesteExportacaoDrive(TestCase):
    def aplicar_patch(self, ajuste):
        self.addCleanup(ajuste.stop)
        return ajuste.start()

    def setUp(self):
        self.usuario = Mock(is_logged_in=True, tokens={"access": "token-ficticio"})
        self.usuario.get.return_value = EMAIL_AUTORIZADO
        self.registros = self.aplicar_patch(
            patch("repositorio_sheets.listar_conteudos", return_value=[APROVADO, RASCUNHO])
        )
        self.aplicar_patch(patch.object(st, "user", self.usuario))
        self.secrets = self.aplicar_patch(patch.object(st, "secrets", {}))
        self.secrets["acesso"] = {"usuarios_autorizados": [EMAIL_AUTORIZADO]}
        self.download = self.aplicar_patch(patch.object(st, "download_button", wraps=st.download_button))
        api = self.aplicar_patch(patch("conexao_drive.build"))
        self.criar = api.return_value.files.return_value.create
        self.executar = self.criar.return_value.execute
        self.executar.return_value = {"id": "arquivo-de-teste", "webViewLink": LINK}

    def iniciar_app(self):
        return AppTest.from_file(str(APP), default_timeout=15).run()

    def abrir_exportacao(self):
        app = self.iniciar_app()
        app.radio[0].set_value("Exportação de conteúdos").run()
        self.assertFalse(app.exception)
        return app

    def clicar_envio(self, app):
        self.assertTrue(app.button(key="enviar_csv_drive").disabled)
        app.checkbox[0].check().run()
        app.button(key="enviar_csv_drive").click().run()
        self.assertFalse(app.exception)

    def teste_envios_explicitos_usam_o_mesmo_csv_do_download(self):
        app = self.abrir_exportacao()
        self.criar.assert_not_called()
        self.clicar_envio(app)
        self.assertEqual(app.success[0].value, "CSV salvo em Meu Drive.")
        self.assertEqual(app.get("link_button")[0].proto.url, LINK)
        dados = self.criar.call_args.kwargs
        self.assertRegex(dados["body"]["name"], r"^conteudos_aprovados_\d{4}-\d\d-\d\d_.*Z\.csv$")
        self.assertNotIn("parents", dados["body"])
        csv = dados["media_body"].getbytes(0, dados["media_body"].size())
        self.assertEqual(csv, self.download.call_args.kwargs["data"])
        self.assertIn(b"aprovado", csv)
        self.assertNotIn(b"rascunho", csv)
        app.run()
        self.criar.assert_called_once()
        self.clicar_envio(app)
        self.assertEqual(self.criar.call_count, 2)

    def teste_exportacao_sem_selecao_e_retomada(self):
        app = self.abrir_exportacao()
        self.assertTrue(app.button(key="enviar_csv_drive").disabled)
        next(x for x in app.button if x.label == "Limpar seleção").click().run()
        self.assertFalse(app.get("download_button"))
        self.assertFalse(app.checkbox)
        next(x for x in app.button if x.label == "Selecionar todos os aprovados").click().run()
        self.assertTrue(app.get("download_button"))
        self.assertFalse(app.checkbox[0].value)
        self.criar.assert_not_called()

    def teste_sem_aprovados(self):
        self.registros.return_value = [RASCUNHO]
        app = self.abrir_exportacao()
        self.assertFalse(any(botao.key == "enviar_csv_drive" for botao in app.button))
        self.criar.assert_not_called()

    def teste_sem_token_preserva_download(self):
        self.usuario.tokens = {}
        app = self.abrir_exportacao()
        self.assertFalse(any(botao.key == "enviar_csv_drive" for botao in app.button))
        self.download.assert_called_once()
        self.criar.assert_not_called()

    def teste_sair_apos_falha_do_drive_permite_novo_login(self):
        def encerrar_sessao():
            self.usuario.is_logged_in = False

        logout = self.aplicar_patch(patch.object(st, "logout", side_effect=encerrar_sessao))
        login = self.aplicar_patch(patch.object(st, "login"))
        self.executar.side_effect = HttpError(
            SimpleNamespace(status=401, reason="Unauthorized"), b""
        )
        app = self.abrir_exportacao()
        self.clicar_envio(app)
        self.assertTrue(app.error)
        self.assertTrue(app.get("download_button"))
        app.sidebar.button(key="reautenticar_google_drive").click().run()
        logout.assert_called_once_with()

        nova_sessao = self.iniciar_app()
        self.assertFalse(nova_sessao.sidebar.button)
        nova_sessao.button[0].click().run()
        login.assert_called_once_with("google")
        self.criar.assert_called_once()

    def teste_bypass_local_preserva_download_sem_botao_sair(self):
        self.secrets["dev"] = {"bypass_login": True, "email": EMAIL_AUTORIZADO}
        self.usuario.is_logged_in = False
        app = self.abrir_exportacao()
        self.assertFalse(app.sidebar.button)
        self.assertFalse(any(botao.key == "enviar_csv_drive" for botao in app.button))
        self.download.assert_called_once()
        self.criar.assert_not_called()

    def teste_falhas_preservam_download_sem_expor_erro_bruto(self):
        respostas = [
            (HttpError(SimpleNamespace(status=403, reason="Forbidden"), b"token-ficticio"), "permissão"),
            (TimeoutError("token-ficticio"), "confirmar o envio"),
            (RefreshError("token-ficticio"), "Entre novamente"),
            (HttpError(SimpleNamespace(status=429, reason="limite"), b""), "limite"),
            (HttpError(SimpleNamespace(status=403, reason="limite"),
                       b'{"error":{"errors":[{"reason":"rateLimitExceeded"}]}}'), "limite"),
        ]
        for erro, mensagem in respostas:
            with self.subTest(tipo=type(erro).__name__):
                self.executar.side_effect = erro
                app = self.abrir_exportacao()
                with self.assertLogs("conexao_drive", level="WARNING") as logs:
                    self.clicar_envio(app)
                self.assertNotIn("token-ficticio", "\n".join(logs.output))
                self.assertIn(mensagem, app.error[0].value)
                self.assertNotIn("token-ficticio", app.error[0].value)
                self.assertTrue(app.get("download_button"))
                self.assertEqual(
                    any(botao.label == "Reconectar ao Drive" for botao in app.sidebar.button),
                    isinstance(erro, RefreshError),
                )

    def test_acesso_lista_invalida_ou_ausente(self):
        self.secrets["hml"] = {"email_temporario": EMAIL_AUTORIZADO}
        for acesso in (None, "texto", {}, *(
            {"usuarios_autorizados": valor} for valor in (
                [], EMAIL_AUTORIZADO, [EMAIL_AUTORIZADO, 1],
                [EMAIL_AUTORIZADO, "  "], [EMAIL_AUTORIZADO, "a@@example.com"],
                [EMAIL_AUTORIZADO, "a@-example.com"],
            )
        )):
            with self.subTest(acesso=acesso):
                if acesso is None:
                    self.secrets.pop("acesso")
                else:
                    self.secrets["acesso"] = acesso
                app = self.iniciar_app()
                self.assertFalse(app.exception)
                self.assertIn("não está autorizada", app.error[0].value)
                self.assertFalse(app.radio)
        self.registros.assert_not_called()
        self.criar.assert_not_called()

    def test_acesso_normalizacao_e_remocao(self):
        self.usuario.get.return_value = "  Editor@EXAMPLE.com "
        self.secrets["acesso"]["usuarios_autorizados"].append(" EDITOR@example.com ")
        app = self.iniciar_app()
        self.assertFalse(app.exception)
        self.assertTrue(app.radio)
        self.registros.reset_mock()
        self.secrets["acesso"]["usuarios_autorizados"].pop()
        app.run()
        self.assertIn("não está autorizada", app.error[0].value)
        self.registros.assert_not_called()

    def test_acesso_sem_identidade_e_bypass_fora_da_lista(self):
        self.usuario.get.return_value = None
        self.assertTrue(self.iniciar_app().error)
        self.secrets["dev"] = {"bypass_login": True, "email": "fora@example.com"}
        self.assertTrue(self.iniciar_app().error)
        self.registros.assert_not_called()

    def test_acesso_exige_login_google(self):
        self.usuario.is_logged_in = False
        app = self.iniciar_app()
        self.assertEqual(app.button[0].label, "Entrar com Google")
        self.registros.assert_not_called()

    def teste_usuario_nao_autorizado(self):
        self.usuario.get.return_value = "fora-da-lista@example.com"
        app = self.iniciar_app()
        self.assertIn("não está autorizada", app.error[0].value)
        self.assertFalse(app.radio)
        self.registros.assert_not_called()
        self.criar.assert_not_called()

    def teste_link_alternativo_quando_drive_retorna_apenas_id(self):
        self.executar.return_value = {"id": "arquivo-de-teste"}
        app = self.abrir_exportacao()
        self.clicar_envio(app)
        self.assertEqual(app.get("link_button")[0].proto.url, LINK)
