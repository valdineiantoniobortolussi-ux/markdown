"""
Exceções customizadas do Alfa ERP.
"""


class AlfaERPException(Exception):
    """Exceção base do Alfa ERP."""
    pass


class ClienteNaoEncontradoError(AlfaERPException):
    """Cliente não encontrado."""
    pass


class ClienteJaExisteError(AlfaERPException):
    """Cliente já existe."""
    pass


class EstoqueInsuficienteError(AlfaERPException):
    """Estoque insuficiente."""
    pass


class CreditoInsuficienteError(AlfaERPException):
    """Crédito insuficiente."""
    pass


class ValidationError(AlfaERPException):
    """Erro de validação."""
    pass
