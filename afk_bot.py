import discord
from discord.ext import commands

TOKEN = 'MTQ1ODA3NTUwMTYyMDEwNTM1Mw.GF62HV.IhBgbcdVceAOAyzp6wcwUS_41KjtKh8lxS8iqs'
VOICE_CHANNEL_ID = 1427695962310053938

intents = discord.Intents.default()
intents.voice_states = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Бот {bot.user} на связи, выдвигаюсь в канал...')
    channel = bot.get_channel(VOICE_CHANNEL_ID)
    if channel:
        try:
            await channel.connect()
            print(f"Засел в канале: {channel.name}")
        except Exception as e:
            print(f"Не смог зайти: {e}")

bot.run(TOKEN)