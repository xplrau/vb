from __future__ import annotations

import logging
from typing import Callable

import discord
from discord import app_commands
from discord.ext import commands

from evict_clone.commands import CommandSpec, iter_commands


LOGGER = logging.getLogger(__name__)


def _register_dynamic_command(tree: app_commands.CommandTree, spec: CommandSpec) -> None:
    async def handler(interaction: discord.Interaction) -> None:
        await interaction.response.send_message(
            f"`{spec.name}` is scaffolded. Wire this to your Evict logic.",
            ephemeral=True,
        )

    handler.__name__ = f"cmd_{spec.name}"
    command = app_commands.Command(
        name=spec.name,
        description=spec.description,
        callback=handler,
    )
    tree.add_command(command)


def _register_prefix_command(bot: commands.Bot, spec: CommandSpec) -> None:
    async def handler(ctx: commands.Context) -> None:
        await ctx.send(f"`{spec.name}` is scaffolded. Wire this to your Evict logic.")

    handler.__name__ = f"prefix_{spec.name}"
    bot.command(name=spec.name, help=spec.description)(handler)


def create_bot(command_prefix: str = "!") -> commands.Bot:
    intents = discord.Intents.default()
    bot = commands.Bot(command_prefix=command_prefix, intents=intents)

    @bot.event
    async def on_ready() -> None:
        LOGGER.info("Logged in as %s", bot.user)
        try:
            synced = await bot.tree.sync()
            LOGGER.info("Synced %s slash commands", len(synced))
        except discord.HTTPException as exc:
            LOGGER.warning("Failed to sync commands: %s", exc)

    for spec in iter_commands():
        _register_dynamic_command(bot.tree, spec)
        _register_prefix_command(bot, spec)

    return bot


def run_bot(token: str, command_prefix: str = "!") -> None:
    logging.basicConfig(level=logging.INFO)
    bot = create_bot(command_prefix=command_prefix)
    bot.run(token)
