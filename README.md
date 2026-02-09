# Evict-style Discord Bot + Dashboard Scaffold

This repo provides a scaffold for a Discord moderation bot inspired by Evict, plus a lightweight web dashboard that lists the available commands.

## What's included

- Slash + prefix command scaffolds for an Evict-like command set.
- Flask dashboard showing the same command list.
- Single entrypoint that runs both the bot and dashboard.

## Setup

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Copy the env file and set your Discord token:

```bash
cp .env.example .env
```

> **Security note:** Keep your bot token in `.env` (or another secret store) and never commit it to source control.

3. Run the bot + dashboard:

```bash
PYTHONPATH=src python -m evict_clone.main
```

The dashboard will be available on <http://localhost:8000>.

## Customizing commands

Command definitions live in `src/evict_clone/commands.py`. Update the list to match the exact Evict command catalog, then wire real logic inside `src/evict_clone/bot.py`.
