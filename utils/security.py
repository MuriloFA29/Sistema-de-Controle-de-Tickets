import hashlib


def hash_sha256(senha: str) -> str:
    """Retorna o hash SHA-256 da senha em formato hexadecimal."""
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()
