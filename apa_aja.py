import discord
from discord.ext import commands
from logic import get_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')
    await ctx.send(f'saya benci prabowo')

@bot.command()
async def prabowo(ctx):
    await ctx.send(f'ceo mbg')

@bot.command()
async def heh(ctx, count_heh = 1000):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name=attachment.filename
            file_url=attachment.url
            await attachment.save(f"./{file_name}")
            await ctx.send(get_class(model_path="./keras_model.h5", label_path="./labels.txt", image_path=f"./{file_name}"))
    else:
        await ctx.send("Maaf kamu belum mengupload gambar")


bot.run("MTUyNzI4MDc5NzMxNTIzNTk1Mg.GprE0p.zlt_xgEWF9cq8hV_FoAXg2u03Iw8xDBhzHukrU")

