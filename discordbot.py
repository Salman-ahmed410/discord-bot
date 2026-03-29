import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="-", intents=intents)

# Replace this with your channel's ID
ALLOWED_CHANNEL_ID = 1487415067497463998

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def start(ctx):
    if ctx.channel.id != ALLOWED_CHANNEL_ID:
        await ctx.send("❌ This command can only be used in #bot-commands!")
        return
    await ctx.send("Click here to start your server:\nhttps://aternos.org/server/")

import os
bot.run(os.environ['DISCORD_TOKEN']) 