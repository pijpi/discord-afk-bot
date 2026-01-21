import os
import discord
from discord.ext import commands

TOKEN = os.environ.get('TOKEN') 
VOICE_CHANNEL_ID = 1427695962310053938

intents = discord.Intents.default()
intents.voice_states = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Бот {bot.user} на связи...')
    channel = bot.get_channel(VOICE_CHANNEL_ID)
    if channel:
        try:
            await channel.connect()
            print(f"Засел в канале: {channel.name}")
        except Exception as e:
            print(f"Не смог зайти: {e}")

bot.run(TOKEN)
