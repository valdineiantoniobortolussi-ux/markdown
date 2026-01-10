"""
Alfa ERP Backend - Sistema modular de gestão empresarial.

Módulos disponíveis:
- clientes: Gestão de clientes e contatos
- auth: Autenticação e autorização
- vendas: Gestão de vendas e pedidos
- compras: Gestão de compras e fornecedores
- estoque: Controle de inventário
- financeiro: Gestão financeira e contas a pagar/receber
- rh: Gestão de recursos humanos
- fiscal: Conformidade fiscal
- producao: Planejamento e execução de produção
- e mais 23 módulos...
"""

__version__ = "0.1.0a1"
__author__ = "Seu Nome"
__email__ = "seu-email@empresa.com"

from .config import settings
from .database import get_db
from .main import app
from .models import Cliente
from .schemas.clientes import ClienteCreate, ClienteResponse, ClienteUpdate
from .services import ClienteService

__all__ = [
    "app",
    "Cliente",
    "ClienteCreate",
    "ClienteUpdate",
    "ClienteResponse",
    "ClienteService",
    "settings",
    "get_db"
]
