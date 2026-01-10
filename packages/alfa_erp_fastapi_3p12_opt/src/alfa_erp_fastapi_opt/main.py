"""
App FastAPI principal
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from alfa_erp_fastapi_opt.config import get_settings
from alfa_erp_fastapi_opt.database import criar_tabelas
from alfa_erp_fastapi_opt.routes import clientes, vendas

settings = get_settings()

# Criar app com ORJSONResponse para máxima performance
app = FastAPI(
    title=settings.app_title,
    version=settings.app_version,
    debug=settings.debug,
    default_response_class=ORJSONResponse,  # JSON parser otimizado
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas
app.include_router(clientes.router, prefix=settings.api_prefix)
app.include_router(vendas.router, prefix=settings.api_prefix)


@app.on_event("startup")
async def startup():
    """Executar ao iniciar"""
    criar_tabelas()


@app.get("/health")
async def health():
    """Health check"""
    return {"status": "ok", "app": "Alfa ERP FastAPI (Otimizado)"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "title": settings.app_title,
        "version": settings.app_version,
        "description": "Backend FastAPI otimizado para máximo desempenho",
    }
