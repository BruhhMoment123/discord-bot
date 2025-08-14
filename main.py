import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

# Construct the full path to the .env file using os.path.join for reliability
basedir = os.path.abspath(os.path.dirname(__file__))
dotenv_path = os.path.join(basedir, '.env')
load_dotenv(dotenv_path)

TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise ValueError("❌ DISCORD_TOKEN not loaded! Check your .env file.")

# Create bot with necessary intents
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
async def intro(ctx):
    embed = discord.Embed(
        title="i7 - Shadow Esports",
        description=(
            "Hello! I’m **John Ralte**, better known in the esports world by my in-game name, **i7**. "
            "Hailing from the beautiful state of Mizoram, I began my competitive gaming journey in 2016 "
            "and have since risen to become the **Global #1 player** for both **Kagura** and **Gusion** in Mobile Legends.\n\n"
            "I was the founder of **Fate Team** and **IGN eSports**, two teams that made a strong mark in the competitive scene. "
            "My career highlights include winning **AGC** and **MDC-IN Season 1 & 2**.\n\n"
            "Beyond competing, I’m passionate about connecting with the gaming community — I stream Mobile Legends regularly, "
            "sharing high-level gameplay, competitive insights, and engaging sessions for my audience.\n\n"
            "I am now a player for **Shadow Esports**, continuing my journey in the competitive scene."
        ),
        color=discord.Color.red()
    )
    
    # The image URL has been correctly added here
    embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1120356898714177658/1405468632355700787/Image_2025-08-14_at_13.27.34.jpeg?ex=689ef02a&is=689d9eaa&hm=7588ed3c7f66f22eab52f3242b7c47dd1aeed901365fd45d8ddb37b59daab010&") 
    embed.set_footer(text="Follow i7 on social media!")

    # Social Media Buttons
    view = discord.ui.View()
    
    # Updated buttons with the custom emoji strings you provided
    view.add_item(discord.ui.Button(label="Instagram", style=discord.ButtonStyle.link, url="https://www.instagram.com/fate_i7?igsh=eWt5Ym80c3J4ZWhr", emoji="<:instagram:1405493908607078450>"))
    view.add_item(discord.ui.Button(label="Facebook", style=discord.ButtonStyle.link, url="https://www.facebook.com/share/19aWR8aiGZ/?mibextid=wwXIfr", emoji="<:facebook:1405493232846245909>"))
    view.add_item(discord.ui.Button(label="YouTube", style=discord.ButtonStyle.link, url="https://youtube.com/@i7official97?si=wuiiUDkZlOfEin8Y", emoji="<:youtube:1405493229784141926>"))

    await ctx.send(embed=embed, view=view)

bot.run(TOKEN)