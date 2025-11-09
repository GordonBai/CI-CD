from flask import Flask, jsonify


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/healthz")
    def health_check():
        return jsonify({"status": "ok"})

    @app.get("/greet/<name>")
    def greet(name: str):
        return jsonify({"message": f"Hello, {name}!"})

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=True)

