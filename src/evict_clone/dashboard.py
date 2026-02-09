from __future__ import annotations

import os
from typing import List

from flask import Flask, render_template

from evict_clone.commands import CommandSpec, iter_commands


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = os.getenv("DASHBOARD_SECRET", "change-me")

    @app.route("/")
    def index() -> str:
        commands: List[CommandSpec] = list(iter_commands())
        return render_template("index.html", commands=commands)

    return app


def run_dashboard(host: str = "0.0.0.0", port: int = 8000) -> None:
    app = create_app()
    app.run(host=host, port=port, debug=True)
