"""
utils/security.py
Módulo de segurança e utilitários de criptografia da aplicação.
Fornece funções de geração e validação de Hash SHA-256 para senhas.
"""

import hashlib


def hash_sha256(senha: str) -> str:
    """Gera o hash criptográfico SHA-256 da senha em formato hexadecimal.
    Evita re-hashing caso a string fornecida já seja um hash SHA-256 válido (64 caracteres hexadecimais).

    Args:
        senha (str): Senha em texto puro ou hash existente.

    Returns:
        str: String hexadecimal de 64 caracteres do hash SHA-256.
    """
    if not senha:
        return ""
    if len(senha) == 64 and all(c in "0123456789abcdefABCDEF" for c in senha):
        return senha.lower()
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()


