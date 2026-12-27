import os
import threading
import discord
from discord import app_commands
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

client = MyBot()

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

@client.tree.command(name="hi", description="Says hi back to you")
async def hi_command(interaction: discord.Interaction):
    await interaction.response.send_message("Hi!")

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    client.run(os.environ.get("DISCORD_TOKEN"))
