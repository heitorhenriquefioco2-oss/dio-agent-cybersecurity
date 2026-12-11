"""Login corrigido: consulta parametrizada + senha armazenada como hash (PBKDF2-HMAC-SHA256)."""

import contextlib
import hashlib
import hmac
import os
import sqlite3

DB_PATH = "users.db"

ALGORITHM = "pbkdf2_sha256"
ITERATIONS = 600_000
SALT_BYTES = 16


def hash_password(password: str, salt: bytes | None = None) -> str:
    """Gera 'pbkdf2_sha256$iteracoes$salt_hex$hash_hex' com salt por usuário."""
    if salt is None:
        salt = os.urandom(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return f"{ALGORITHM}${ITERATIONS}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Compara a senha recebida com o hash armazenado em tempo constante."""
    try:
        algorithm, iterations, salt_hex, digest_hex = stored.split("$")
        if algorithm != ALGORITHM:
            return False
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
        iterations = int(iterations)
    except (ValueError, AttributeError):
        return False

    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(candidate, expected)


def login(username: str, password: str) -> bool:
    if not username or not password:
        return False

    with contextlib.closing(sqlite3.connect(DB_PATH)) as conn:
        cursor = conn.cursor()
        # Parâmetros (?): os valores são enviados ao driver separados da
        # instrução SQL, então nenhum caractere da entrada pode virar SQL.
        cursor.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,),
        )
        row = cursor.fetchone()

    if row is None:
        # Custo de tempo equivalente para não revelar se o usuário existe.
        verify_password(password, hash_password("timing-equalizer"))
        return False

    return verify_password(password, row[0])


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(usuario, senha):
        print("Acesso permitido.")
    else:
        # Mensagem genérica: não indica se o problema é o usuário ou a senha.
        print("Credenciais inválidas.")