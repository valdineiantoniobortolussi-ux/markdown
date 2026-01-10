"""
Entrada principal - Retaguarda do Alfa ERP.
"""

from fastapi import FastAPI

app = FastAPI(
    title="Alfa ERP Retaguarda - Admin API",
    description="Sistema de administração geral de clientes do Alfa ERP",
    version="0.1.0a1",
)

@app.get("/health")
async def health_check():
    """Health check."""
    return {"status": "healthy", "service": "alfa-erp-retaguarda"}

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Alfa ERP Retaguarda (Administração)",
        "version": "0.1.0a1",
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
