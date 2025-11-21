import discord, os
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.presences = True
bot = commands.Bot(command_prefix="!", intents=intents)

BEDEL_ROL_ID = 123456789012345678          # BEDEN ROL ID
DISCORDGG_ROL_ID = 987654321098765432      # discord.gg/revoltex ROL ID

TRIGGERS = ["/revoltex", "revoltex", "discord.gg/revoltex"]

def check(acts):
    if not acts: return False
    text = " ".join([str(getattr(a, x, "")) for a in acts for x in ["name","state","details"]]).lower()
    return any(t.lower() in text for t in TRIGGERS)

@bot.event
async def on_ready():
    print("REVOLTEX BOT 7/24 AKTIF AMK")

@bot.event
async def on_presence_update(b, a):
    once = check(b.activities)
    now = check(a.activities)
    try:
        if now and not once:
            await a.add_roles(discord.Object(BEDEL_ROL_ID), discord.Object(DISCORDGG_ROL_ID))
            print(f"{a.display_name} → 2 ROL VERİLDİ")
        elif once and not now:
            await a.remove_roles(discord.Object(BEDEL_ROL_ID), discord.Object(DISCORDGG_ROL_ID))
            print(f"{a.display_name} → 2 ROL ALINDI")
    except: pass

bot.run(os.getenv("TOKEN"))
