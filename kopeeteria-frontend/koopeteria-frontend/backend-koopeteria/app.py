from flask import Flask
from flask_cors import CORS
from controller.order_controller import order_bp

def create_app():
    app = Flask(__name__)

    CORS(app, origins=["http://localhost:5173"])

    app.register_blueprint(order_bp)
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8082, debug=True)
