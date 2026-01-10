"""
Exceptions customizadas para Alfa ERP Flask
"""


class ClienteError(Exception):
    """Base exception para operações de Clientes"""
    pass


class ClienteJaExisteError(ClienteError):
    """Cliente já existe (duplicado por CPF/CNPJ ou código)"""
    pass


class ClienteNaoEncontradoError(ClienteError):
    """Cliente não encontrado"""
    pass
