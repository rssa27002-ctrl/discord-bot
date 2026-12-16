import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)
@bot.event
async def on_ready():
print(f'Logged in as {bot.user}')
bot.run('MTU4Mjg1MDkzMDIwOTIwMjM3Mg.GJNxD8.fZo3NMbzTW61d4FnK-4AW_pPQJgsH1DsqxJn8s')"
