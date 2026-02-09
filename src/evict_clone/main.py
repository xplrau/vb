from __future__ import annotations

import os
import threading

from evict_clone.bot import run_bot
from evict_clone.dashboard import run_dashboard


def main() -> None:
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN is required to start the bot.")

    dashboard_thread = threading.Thread(target=run_dashboard, daemon=True)
    dashboard_thread.start()

    run_bot(token)


if __name__ == "__main__":
    main()
