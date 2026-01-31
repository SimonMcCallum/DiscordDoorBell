import os
import discord
import pygame
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID", "0"))

if not TOKEN or TOKEN == "paste_your_bot_token_here":
    print("ERROR: Set your DISCORD_TOKEN in the .env file")
    exit(1)
if CHANNEL_ID == 0:
    print("ERROR: Set your CHANNEL_ID in the .env file")
    exit(1)

pygame.mixer.init()
doorbell = pygame.mixer.Sound("doorbell.wav")

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Bot connected as {client.user}")
    print(f"Monitoring channel ID: {CHANNEL_ID}")
    print("Waiting for messages...")


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.channel.id == CHANNEL_ID:
        doorbell.play(loops=2)  # plays 3 times total (initial + 2 loops)
        print(f"DOORBELL! {message.author}: {message.content}")


client.run(TOKEN)
