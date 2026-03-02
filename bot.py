import discord
from discord.ext import commands
from config import TOKEN
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)

project = {
    "Çoraptan Kardan Adam Maketi Yapma": "https://www.youtube.com/watch?v=tQzkAQkv1AI",
    "Oyuncak Araba Yapımı": "https://www.youtube.com/watch?v=FiRtZr3Od8o",
    "Pet Şişeden Oyuncak Bebek Yapımı": "https://www.youtube.com/watch?v=kEMSEC8XQ-0"
}

@bot.event
async def on_ready():
    print(f"{bot.user} aktif!")

@bot.command()
async def project(ctx):
    secim = random.choice(list(project.keys()))
    link = project[secim]

    await ctx.send(
        f" Seçilen Proje: **{secim}**\n"
        f" {link}"
    )

bot.run(TOKEN)