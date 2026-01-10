"""
Database setup para Alfa ERP Flask
"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_db(app):
    """Inicializar database com a aplicação Flask"""
    db.init_app(app)
    with app.app_context():
        db.create_all()
        return db
