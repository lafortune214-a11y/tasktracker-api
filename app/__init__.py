"""TaskTracker API application factory."""

from importlib.metadata import PackageNotFoundError, version

from flask import Flask

from app.tasks import bp as tasks_bp

try:
    __version__ = version("tasktracker-api")
except PackageNotFoundError:
    __version__ = "0.0.0.dev0"


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)
    if config:
        app.config.update(config)
    app.register_blueprint(tasks_bp)

    @app.get("/health")
    def health():
        return {"status": "ok", "version": app.config.get("VERSION", __version__)}

    return app
