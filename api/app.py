from flask import Flask, send_from_directory
from api.routes import bp as routes_bp
import os


def create_app():
    app = Flask(__name__, static_folder="../web", static_url_path="/")

    # Registrar rotas da API
    app.register_blueprint(routes_bp)

    # Rota para a interface web (index.html)
    @app.route("/")
    def index():
        return send_from_directory(app.static_folder, "index.html")

    # Servir qualquer outro arquivo estático (CSS, JS, etc.)
    @app.route("/<path:filename>")
    def static_files(filename):
        return send_from_directory(app.static_folder, filename)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
