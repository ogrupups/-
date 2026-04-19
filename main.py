 
import discord
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()
intents.message_content = True #Работать с сообщениями
intents.members = True

#Создает экземпляр класса бота, устанавливая префикс (что писать перед командой) и возможности
bot = commands.Bot(command_prefix='/', intents=intents)
tree = bot.tree

@bot.command()
async def hello(ctx):
    await ctx.send("Привет, мир")

@tree.command(name="кик", description="послать прочь")
async def kick_user(interaction: discord.Interaction, member: discord.Member, reason: str = "не указана"):
    
    if not interaction.user.guild_permissions.kick_members:
        await interaction.response.send_message("ти хто баля", ephemeral=True)
        return

    if not interaction.guild.me.guild_permissions.kick_members:
        await interaction.response.send_message("у меня нет прав", ephemeral=True)
        return

    if member.top_role >= interaction.guild.me.top_role:
        await interaction.response.send_message("бро это депутат", ephemeral=True)
        return

    try:
        await member.kick(reason=f"{reason} | модератор: {interaction.user}")
        await interaction.response.send_message(f"{member} был ПОСЛАН ПРОЧЬ. Потому шта: {reason}")
    except discord.Forbidden:
        await interaction.response.send_message("Ошибка прав", ephemeral=True)
    except discord.HTTPException as e:
        await interaction.response.send_message(f"Ошибка: {e}", ephemeral=True)

@tree.command(name="банан", description="послать на банановые острова эпштийна")
async def ban_user(interaction: discord.Interaction, member: discord.Member, reason: str = "не указана"):
    if not interaction.guild.me.guild_permissions.ban_members:
        await interaction.response.send_message("у меня нет прав на банан :(", ephemeral=True)
        return

    if not interaction.user.guild_permissions.kick_members:
        await interaction.response.send_message("ти хто баля", ephemeral=True)
        return

    if member.top_role >= interaction.guild.me.top_role:
        await interaction.response.send_message("бро это депутат", ephemeral=True)
        return

    try:
        await member.ban(reason=f"{reason} | модератор: {interaction.user}")
        await interaction.response.send_message(f"{member} был послан на банановые острова. Потому што: {reason}")
    except discord.Forbidden:
        await interaction.response.send_message("у меня нет прав (Forbidden)", ephemeral=True)
    except discord.HTTPException as e:
        await interaction.response.send_message(f"не смог дат: {e}", ephemeral=True)

import datetime

@tree.command(name="мут", description="заставить молчать")
async def mute_user(interaction: discord.Interaction, member: discord.Member, minutes: int, reason: str = "не указана"):

    if not interaction.user.guild_permissions.moderate_members:
        await interaction.response.send_message("ти хто баля", ephemeral=True)
        return

    if not interaction.guild.me.guild_permissions.moderate_members:
        await interaction.response.send_message("у меня нет прав", ephemeral=True)
        return

    if member.top_role >= interaction.guild.me.top_role:
        await interaction.response.send_message("это глава кортеля", ephemeral=True)
        return

    try:
        duration = datetime.timedelta(minutes=minutes)
        await member.timeout(duration, reason=f"{reason} | кортел: {interaction.user}")
        await interaction.response.send_message(
            f"{member} заставили молчать на {minutes} минут. Потому шта: {reason}"
        )
    except discord.Forbidden:
        await interaction.response.send_message("Ошибка прав", ephemeral=True)
    except discord.HTTPException as e:
        await interaction.response.send_message(f"Ошибка: {e}", ephemeral=True)

@tree.command(name="выдать_роль", description="Выдача роли пользователю")
async def give_role(interaction: discord.Interaction, member: discord.Member, role: discord.Role):
    if not interaction.guild.me.guild_permissions.manage_roles:
        await interaction.response.send_message("у мужлан нет прав", ephemeral=True)
        return
    if member.top_role >= interaction.guild.me.top_role:
        await interaction.response.send_message("я ни магу (роль выше меня).", ephemeral=True)
        return
    try:
        await member.add_roles(role, reason=f"дал {interaction.user} через команду")
        await interaction.response.send_message(f"Ролы {role.name} дана гользователю {member.display_name}.")
    except discord.Forbidden:
        await interaction.response.send_message("у меня нет прав (Forbidden).", ephemeral=True)
    except discord.HTTPException as e:
        await interaction.response.send_message(f"не смог дат: {e}", ephemeral=True)

@tree.command(name="никминея", description="Выдача ника гользователю")
async def change_nick(interaction: discord.Interaction, member: discord.Member, new_nick: str):
    if member.top_role >= interaction.guild.me.top_role:
        await interaction.response.send_message("я не магу изменитт чото")
        return
    try:
        await member.edit(nick=new_nick, reason="попалачь")
        await interaction.response.send_message("все чики пуки")
    except discord.Forbidden:
        await interaction.response.send_message("error14.87")
    except HTTPException:
        await interaction.response.send_message("error 140488")

@tree.command(name="переместить_в_комнату", description="Занимаемся перемещением")
async def move_to_rest_room(interaction: discord.Interaction, member: discord.Member):
    if not interaction.guild.me.guild_permissions.move_members:
        await interaction.response.send_message("Что-то явно идет не так")
        return

    if not member.voice or not member.voice.channel:
        await interaction.response.send_message("Пользователя нет в голосовом канале")
        return
    voice_channel = discord.utils.get(interaction.guild.voice_channels, name="Комната отдыха")
    if voice_channel is None:
        await interaction.response.send_message("ет такого баля")
    try:
        await member.move_to(voice_channel)
        await interaction.response.send_message("канал усо изменен")
    except discord.Forbidden:
        await interaction.response.send_message("Ошибка работы бота")
    except discord.HTTPException as e:
        await interaction.response.send_message("Что-то пошло не так")

bot.run("MTA5MzQzNDMwNDg2MTgzMTE2OQ.GwmxPx.6B6TK7yFmR_QcvI8K-Wqrp43F7Wlv5p4EEHNrk")