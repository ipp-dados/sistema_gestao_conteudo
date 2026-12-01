from datetime import datetime, timezone
from io import BytesIO
from urllib.parse import quote

import pandas as pd
import streamlit as st
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaInMemoryUpload, MediaIoBaseDownload

PREFIXO_CSV_DRIVE = "drive:"
LIMITE_CSV_DRIVE = 5 * 1024 * 1024


class TokenDriveIndisponivel(RuntimeError):
    """O login atual não disponibiliza um token para o Drive."""


class ErroCSVDrive(ValueError):
    """Falha que pode ser exibida sem mostrar detalhes da API."""


class _BufferCSV(BytesIO):
    def write(self, dados):
        if self.tell() + len(dados) > LIMITE_CSV_DRIVE:
            raise ErroCSVDrive("O CSV do Drive excede o limite de 5 MiB.")
        return super().write(dados)


def _eh_csv(arquivo):
    mime = arquivo.get("mimeType", "")
    return (
        not arquivo.get("trashed", False)
        and not mime.startswith("application/vnd.google-apps.")
        and (mime in ("text/csv", "application/csv") or arquivo["name"].lower().endswith(".csv"))
    )


def _erro_consulta_drive(erro):
    if isinstance(erro, TokenDriveIndisponivel) or (
        isinstance(erro, HttpError) and erro.resp.status == 401
    ):
        return ErroCSVDrive("Entre novamente com o Google para consultar CSVs do Drive.")
    if isinstance(erro, HttpError) and erro.resp.status in (403, 404):
        return ErroCSVDrive("O arquivo ou a lista do Drive está indisponível para esta conta.")
    return ErroCSVDrive("Não foi possível consultar o Google Drive. Tente novamente.")


def listar_csvs_drive():
    """Retorna referências e rótulos dos CSVs acessíveis à sessão atual."""
    arquivos_csv = {}
    pagina = None
    try:
        arquivos = conectar_drive().files()
        while True:
            resposta = arquivos.list(
                q="trashed = false",
                fields="nextPageToken,files(id,name,mimeType,trashed)",
                pageSize=100,
                pageToken=pagina,
            ).execute()
            for arquivo in resposta.get("files", []):
                if _eh_csv(arquivo):
                    referencia = PREFIXO_CSV_DRIVE + arquivo["id"]
                    arquivos_csv[referencia] = f'{arquivo["name"]} (Drive · {arquivo["id"]})'
            pagina = resposta.get("nextPageToken")
            if not pagina:
                return dict(sorted(arquivos_csv.items(), key=lambda item: item[1].casefold()))
    except Exception as erro:
        raise _erro_consulta_drive(erro) from None


def ler_csv_drive(referencia):
    """Lê um CSV autorizado pelo ID, sem baixar para disco."""
    prefixo, _, id_arquivo = referencia.partition(":")
    if prefixo + ":" != PREFIXO_CSV_DRIVE or not id_arquivo:
        raise ErroCSVDrive("A referência do CSV do Drive é inválida.")

    try:
        arquivos = conectar_drive().files()
        arquivo = arquivos.get(
            fileId=id_arquivo, fields="name,mimeType,trashed,size,capabilities(canDownload)"
        ).execute()
        if not _eh_csv(arquivo):
            raise ErroCSVDrive("O arquivo não é um CSV disponível no Drive.")
        if not arquivo.get("capabilities", {}).get("canDownload", True):
            raise ErroCSVDrive("Esta conta não tem permissão para baixar o arquivo do Drive.")
        if int(arquivo.get("size", 0)) > LIMITE_CSV_DRIVE:
            raise ErroCSVDrive("O CSV do Drive excede o limite de 5 MiB.")
        with _BufferCSV() as buffer:
            download = MediaIoBaseDownload(
                buffer, arquivos.get_media(fileId=id_arquivo), chunksize=256 * 1024
            )
            concluido = False
            while not concluido:
                _, concluido = download.next_chunk()
            buffer.seek(0)
            dados = pd.read_csv(buffer, encoding="utf-8-sig")
            if dados.empty:
                raise ErroCSVDrive("O CSV do Drive não contém registros.")
    except ErroCSVDrive:
        raise
    except (UnicodeError, pd.errors.ParserError, pd.errors.EmptyDataError):
        raise ErroCSVDrive("O arquivo do Drive não é um CSV UTF-8 legível.") from None
    except Exception as erro:
        raise _erro_consulta_drive(erro) from None
    return arquivo["name"], dados


def conectar_drive():
    """Estabelece a conexão com o Google Drive do usuário autenticado."""

    token = st.user.tokens.get("access")

    if not token:
        raise TokenDriveIndisponivel(
            "Token de acesso Google indisponível."
        )

    credenciais = Credentials(token=token)

    return build(
        "drive",
        "v3",
        credentials=credenciais,
        cache_discovery=False,
    )


def testar_conexao_drive():
    """Verifica a comunicação com a API do Google Drive."""

    servico = conectar_drive()

    resultado = servico.about().get(
        fields="user(displayName)"
    ).execute()

    return resultado


def enviar_csv_drive(csv: bytes) -> str:
    """Cria um CSV na raiz de Meu Drive e retorna o link do arquivo."""
    servico = conectar_drive()
    data_hora = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S-%fZ")
    arquivo = servico.files().create(
        body={"name": f"conteudos_aprovados_{data_hora}.csv"},
        media_body=MediaInMemoryUpload(csv, mimetype="text/csv"),
        fields="id,webViewLink",
    ).execute()

    return arquivo.get("webViewLink") or (
        f"https://drive.google.com/open?id={quote(arquivo['id'], safe='')}"
    )
