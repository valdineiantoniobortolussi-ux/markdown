"""
Entrada principal da aplicação Alfa ERP Backend.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .database import criar_tabelas
from .routes import clientes

# Criar tabelas ao iniciar
try:
    criar_tabelas()
except Exception as e:
    print(f"Nota: {e}")

app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION_NUM,
    docs_url="/docs",
    openapi_url="/openapi.json",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=settings.CORS_ALLOW_METHODS,
    allow_headers=settings.CORS_ALLOW_HEADERS,
)

# Registrar rotas
app.include_router(clientes.router)

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "alfa-erp-backend",
        "version": settings.API_VERSION_NUM
    }

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Alfa ERP Backend API",
        "version": "0.1.0a1",
        "docs": "/docs",
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
