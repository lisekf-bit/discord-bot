import discord
from discord.ext import commands
from datetime import datetime
import os

TOKEN = os.getenv("3c4ChzEBkwKnsF9uHRLCBZsnUXy4A9Uq")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

sluzba = {}

class SluzbaView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="🟢 Rozpocznij służbę", style=discord.ButtonStyle.success)
    async def start(self, interaction: discord.Interaction, button: discord.ui.Button):
        user_id = interaction.user.id

        if user_id in sluzba:
            await interaction.response.send_message("❌ Już jesteś na służbie!", ephemeral=True)
            return

        sluzba[user_id] = datetime.now()
        await interaction.response.send_message("✅ Rozpoczęto służbę!", ephemeral=True)

    @discord.ui.button(label="🔴 Zakończ służbę", style=discord.ButtonStyle.danger)
    async def stop(self, interaction: discord.Interaction, button: discord.ui.Button):
        user_id = interaction.user.id

        if user_id not in sluzba:
            await interaction.response.send_message("❌ Nie jesteś na służbie!", ephemeral=True)
            return

        start = sluzba.pop(user_id)
        end = datetime.now()
        czas = end - start

        godziny, reszta = divmod(int(czas.total_seconds()), 3600)
        minuty, sekundy = divmod(reszta, 60)

        await interaction.response.send_message(
            f"⏱️ Czas służby: {godziny}h {minuty}m {sekundy}s",
            ephemeral=True
        )

@bot.event
async def on_ready():
    print(f"✅ Bot działa jako {bot.user}")

@bot.command()
async def sluzba_panel(ctx):
    await ctx.send("📋 Panel służby:", view=SluzbaView())

bot.run(TOKEN)