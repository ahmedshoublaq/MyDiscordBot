import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'البوت شغال يا زميلي: {bot.user}')

@bot.command()
async def play(ctx, channel_name):
    await ctx.send(f'جاري تجهيز القناة يا بطل: {channel_name}')

bot.run('MTUyMTk0MjIwNjA5OTc1NTE1MA.GAfuvq.fBL3dEGXXl_-KK-CWcEOACoR4UXcmONngfxepg')
