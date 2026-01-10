"""
Aplicação Flask para Alfa ERP
"""
from flask import Flask, jsonify
from flask_cors import CORS

from alfa_erp_flask.config import get_config
from alfa_erp_flask.database import db, init_db
from alfa_erp_flask.routes.clientes import clientes_bp
from alfa_erp_flask.routes.vendas import vendas_bp


def create_app(config_class=None):
    """Factory para criar aplicação Flask"""
    app = Flask(__name__)

    # Configuração
    if config_class is None:
        config_class = get_config()
    app.config.from_object(config_class)

    # Database
    db.init_app(app)

    # CORS
    CORS(app)

    # Registrar blueprints
    app.register_blueprint(clientes_bp)
    app.register_blueprint(vendas_bp)

    # Health check
    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "app": "Alfa ERP Flask"}), 200

    # Root
    @app.route("/", methods=["GET"])
    def root():
        return jsonify({
            "title": "Alfa ERP Backend (Flask)",
            "version": "0.1.0a1",
            "description": "Backend em Flask - Compatível com ERP original",
        }), 200

    # Error handler
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"detail": "Recurso não encontrado"}), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({"detail": "Erro interno do servidor"}), 500

    # Criar tabelas
    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
