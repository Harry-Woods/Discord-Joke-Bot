import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True  # Needed to read messages

bot = commands.Bot(command_prefix='!', intents=intents)

# Jokes list
jokes = [
    'your mum',
    'John’s forehead',
    'Guess what?'
]

# Dictionary to store how many times users got shushed
user_shush_count = {}

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}!')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    print(f"Handling message: {message.content} from {message.author}")  # debug log

    ctx = await bot.get_context(message)

    if ctx.command is not None:
        await bot.process_commands(message)
        return  # prevents double processing

    user_id = str(message.author.id)
    user_shush_count[user_id] = user_shush_count.get(user_id, 0) + 1
    await message.channel.send("shush")


@bot.command() #joke command
async def joke(ctx):
    joke = random.choice(jokes)
    await ctx.send(joke)

@bot.command()
async def ping(ctx):
    await ctx.send('Pong!')

@bot.command()
async def shushed(ctx, member: discord.Member = None):
    member = member or ctx.author
    user_id = str(member.id)
    count = user_shush_count.get(user_id, 0)
    await ctx.send(f"{member.name} has been shushed {count} times.")


#insert token here

bot.run('')