from contextlib import closing
import hashlib
import hmac
import sqlite3

PBKDF2_ITERATIONS = 600_000
DUMMY_SALT = b"\x00" * 16
DUMMY_HASH = b"\x00" * 32


def verificar_senha(senha_fornecida: str, salt: bytes, hash_armazenado: bytes) -> bool:
    """Verifica a senha usando PBKDF2-HMAC-SHA256 com comparação em tempo constante."""
    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha_fornecida.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return hmac.compare_digest(hash_calculado, hash_armazenado)


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        with conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT password_salt, password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            )
            resultado = cursor.fetchone()

    if resultado:
        salt, hash_armazenado = resultado
        if verificar_senha(senha, salt, hash_armazenado):
            return "Acesso Permitido!"
        return "Acesso Negado."

    # Executa derivação dummy para manter o tempo de resposta uniforme e evitar enumeração
    verificar_senha(senha, DUMMY_SALT, DUMMY_HASH)
    return "Acesso Negado."