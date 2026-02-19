import discord
from discord.ext import commands
import os

TOKEN = os.getenv("TOKEN")

# 🎯 여기에 특정 채널 ID 넣기
TARGET_CHANNEL_ID = 1436612356451991584  # ← 바꿔라

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    # 봇 메시지 무시
    if message.author.bot:
        return

    # 🎯 특정 채널에서만 작동
    if message.channel.id != TARGET_CHANNEL_ID:
        return

    try:
        thread = await message.create_thread(
            name=f"{message.author.name}의 팀 채팅",
            auto_archive_duration=10080  # 🔥 최대 7일
        )
        await thread.send("이 팀 채팅에서 이야기 해주세요!")
    except Exception as e:
        print(e)

    await bot.process_commands(message)

bot.run(TOKEN)
