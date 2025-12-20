import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import webserver

load_dotenv()
token = os.getenv("DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

secret_role = "serious"

@bot.event
async def on_ready():
    print(f"We are ready to go in, {bot.user.name}")

@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server!!{member.name}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return


    if "dawg" in message.content.lower():

        await message.channel.send(f"{message.author.mention} I know what you were trying to do , you sneaky boi")
        await message.delete()


    if message.content.lower() == "what ra sudeep":
        await message.channel.send(f"{message.author.mention} What ra Sudeep too much cock you are showing bro. Frankly i'll tell you sudeep you are showing too much cock bro you come to Malleshwaram area I'll pop you with my gang I said you once and I'm saiding you once more time ra Sudeep i'll pop you if you show too much cock to me again, you and that fucker friend vi no, I'll pop both of you ra I have one gangster on my side ra Reddy anna I'll pop you. What bro Sudeep too much cock you are showing second time uh. Frankly speaking where you got second cock from masala (inaudible) again. What you putting ice in my girl in the bar your body will leave in my car ra Sudeep you put ice on her again I will pluck that ice and keep in your hand ra Sudeep too much cock dont show I will pop you. Im in my reddy anna gangster annas house ra. What man Sudeep and whose that fellow fucker friend vi what man what you showing cock buying phone from apple I will beat you with one chappal man bastard dont act too much I know which and all localities your wife is going to actually (inaudible) ma I know that one. I will cut her into pieces and put all across Bengaluru then you go search for her like collecting coins in temple run okay ma after long time all this matters has made me drink alcohol ma I dont like it okay 10 words you want to put if in your caption means 10 bodies I can put in front of your house okay. ahh punchline. see Mavi im very calm fellow collected fellow just one thing you remember ladies blouse and politicians house you should not go nearby")

    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")


@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=secret_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} You are now assigned to {secret_role}")
    else:
        await ctx.send("Role doesn't exist")


@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=secret_role)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} has had the {secret_role} role removed")
    else:
        await ctx.send("Role doesn't exist")


@bot.command()
async def dm(ctx, *,msg):
    await ctx.author.send(f"You said {msg}")


@bot.command()
async def reply(ctx):
    await ctx.reply("This is a reply to your message")

@bot.command()
async def poll(ctx, *, question):
    embed = discord.Embed(title="New Poll", description=question)
    poll_message = await ctx.send(embed=embed)
    await poll_message.add_reaction("✅")
    await poll_message.add_reaction("❌")


@bot.command()
@commands.has_role(secret_role)
async def secret(ctx):
   await ctx.send("Welcome to the server [secret]!!")

@secret.error
async def secret_error(ctx,error):
    if isinstance(error, commands.MissingRole):
        await ctx.send("You do not have permission to do that!")

webserver.keep_alive()
bot.run(token, log_handler=handler, log_level = logging.DEBUG)
