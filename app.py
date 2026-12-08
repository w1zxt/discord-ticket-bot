import os
import discord
from discord.ext import commands

def ticket_name(user_id):
    return "ticket-"+str(int(user_id))

def build_bot(role_id):
    bot=commands.Bot(command_prefix="!",intents=discord.Intents.default())
    @bot.event
    async def on_ready():
        await bot.tree.sync()
    @bot.tree.command(name="ticket",description="Open a private support ticket")
    async def ticket(interaction:discord.Interaction):
        guild=interaction.guild
        if not guild:
            await interaction.response.send_message("Use in a server.",ephemeral=True);return
        role=guild.get_role(role_id)
        if not role:
            await interaction.response.send_message("Support role is missing.",ephemeral=True);return
        name=ticket_name(interaction.user.id)
        existing=discord.utils.get(guild.text_channels,name=name)
        if existing:
            await interaction.response.send_message(f"Existing ticket: {existing.mention}",ephemeral=True);return
        await interaction.response.defer(ephemeral=True)
        overwrites={guild.default_role:discord.PermissionOverwrite(view_channel=False),interaction.user:discord.PermissionOverwrite(view_channel=True,send_messages=True),role:discord.PermissionOverwrite(view_channel=True,send_messages=True),guild.me:discord.PermissionOverwrite(view_channel=True,send_messages=True,manage_channels=True)}
        channel=await guild.create_text_channel(name,overwrites=overwrites,topic=f"Support ticket for {interaction.user.id}")
        await channel.send("Describe your issue. Support staff can close this ticket with /close_ticket.")
        await interaction.followup.send(channel.mention,ephemeral=True)
    @bot.tree.command(name="close_ticket",description="Close a support ticket")
    async def close_ticket(interaction:discord.Interaction):
        guild=interaction.guild
        channel=interaction.channel
        if not guild or not isinstance(channel,discord.TextChannel) or not channel.name.startswith("ticket-") or not channel.topic or not channel.topic.startswith("Support ticket for "):
            await interaction.response.send_message("Not a ticket channel.",ephemeral=True);return
        if role_id not in {r.id for r in interaction.user.roles}:
            await interaction.response.send_message("Support staff only.",ephemeral=True);return
        await interaction.response.send_message("Closing ticket.",ephemeral=True)
        await channel.delete(reason="Closed by support")
    return bot
if __name__=="__main__":
    build_bot(int(os.environ["SUPPORT_ROLE_ID"])).run(os.environ["DISCORD_TOKEN"])
