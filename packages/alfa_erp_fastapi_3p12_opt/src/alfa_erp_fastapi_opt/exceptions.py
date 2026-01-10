"""
Exceptions para FastAPI
"""


class ClienteError(Exception):
    """Base exception"""
    pass


class ClienteJaExisteError(ClienteError):
    """Cliente já existe"""
    pass


class ClienteNaoEncontradoError(ClienteError):
    """Cliente não encontrado"""
    pass
