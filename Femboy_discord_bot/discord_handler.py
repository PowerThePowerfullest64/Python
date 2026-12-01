# This example requires the 'message_content' intent.
import discord
import asyncio
import Femboy
from search import search_web
import re
import datetime
from zoneinfo import ZoneInfo
import random
from discord.ext import tasks
import textwrap

fallback_activity = "Feelin' extra fuzzy today! 😽✨"

CET_TZ = ZoneInfo("Europe/Copenhagen")

def resize_reply(current_reply: str, chunk_size: int=2000) -> list[str]:
    return textwrap.wrap(
        current_reply,
        width=chunk_size,
        break_long_words=True,
        replace_whitespace=False,
        drop_whitespace=False
    )

# 1. Reusable member lookup helper.
def get_member(guild: discord.Guild, alias: str) -> discord.Member | None:
    alias = alias.strip().lstrip("@")
    
    # Exact match
    member = guild.get_member_named(alias)
    if member:
        return member

    # ID or <@123456> mention match.
    id_match = re.search(r"\d{15,20}", alias)
    if id_match:
        member = guild.get_member(int(id_match.group(0)))
        if member:
            return member

    # Case-insensitive fallback across username, display name, and nickname.
    member = guild.get_member_named(alias.lower())
    if member:
        return member
            
    return None

async def cmd_kick(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return
    
    target = get_member(channel.guild, args[0])
    reason = args[1] if len(args) > 1 and args[1] else "No reason provided"

    # Check if member was found and if not self.
    if not target or target == channel.guild.me:
        print(f"Couldn't find member with name \"{args[0]}\".")
        return

    try:
        await target.kick(reason=reason)
    except discord.Forbidden:
        print(f"Warning: Tried to kick someone with a higher permission of name '{target.name}'.")

async def cmd_nick(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return
    
    # Supports [NICK: new_name] (self) OR [NICK: target, new_name]
    if len(args) == 1:
        target = channel.guild.me
        new_nick = args[0]
    else:
        target = get_member(channel.guild, args[0])
        new_nick = args[1]

    if not target:
        print(f"Couldn't find member with name \"{args[0]}\".")
        return

    try:
        await target.edit(nick=new_nick[:32] or None)
    except discord.Forbidden:
        print(f"Warning: Tried to change nickname of someone with a higher permission of name'{target.name}'.")

async def cmd_status(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return

    activity = discord.CustomActivity(name=args[0][:128])
    await client.change_presence(activity=activity)

async def cmd_poll(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return

    if len(args) < 4:
        return

    try:
        poll_duration = int(args[1])
    except ValueError:
        print(f"Warning: Tried to create a poll with a duration of {args[1]} hours.")
        return

    question_count = len(args) - 3

    poll = discord.Poll(
        question=args[0],
        duration=datetime.timedelta(hours=poll_duration),
        multiple=args[2] == "yes"
    )

    for i in range(question_count):
        poll.add_answer(text=(args[3+i])[:55]) # 55 first characters since an answer cannot exceed that.

    await channel.send(poll=poll)

async def cmd_purge(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return

    if len(args) < 1:
        print("Warning: Tried to purge messages without any count.")
        return

    try:
        count = int(args[0])
    except ValueError:
        print(f"Warning: Tried to purge messages with a count of {args[0]}.")
        return

    await channel.purge(limit=max(min(count, 100), 0))

async def cmd_timeout(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return

    if len(args) != 3:
        print(f"Warning: Tried to use timeout without 3 args.")
        return

    target = get_member(channel.guild, args[0])
    # Check if member was found and if not self.
    if not target or target == channel.guild.me:
        print(f"Couldn't find member with name \"{args[0]}\".")
        return

    try:
        timeout_time = int(args[1])
    except ValueError:
        print(f"Warning: Tried to timeout {args[0]} with a time of {args[1]} minutes.")
        return

    reason = args[2]
    await target.timeout(datetime.timedelta(minutes=timeout_time), reason=reason)

async def cmd_dm(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return

    if len(args) != 2:
        print(f"Warning: Tried to use dm without 2 args.")
        return

    target = get_member(channel.guild, args[0])
    if not target or target == channel.guild.me:
        print(f"Couldn't find member with name \"{args[0]}\".")
        return

    message = args[1]
    await target.send(content=message)

async def cmd_shutdown(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return

    if len(args) == 0:
        print(f"Warning: Tried to use shutdown without 1 arg (reason).")
        return

    print(f"Shutting down. Reason: {args[0]}.")
    exit(0)

async def cmd_search(args: list[str], channel: discord.TextChannel):
    if not channel.guild or not args:
        return

    if len(args) == 0:
        print(f"Warning: Tried to use search without 1 arg (search query).")
        return
    
    result, successful = search_web(args[0])
    await do_reply(message_str=result, from_user=False, channel=channel, name="Search Engine", send=successful)

COMMANDS = {
    "KICK": cmd_kick,
    "NICK": cmd_nick,
    "STATUS": cmd_status,
    "POLL": cmd_poll,
    "PURGE": cmd_purge,
    "TIMEOUT": cmd_timeout,
    "DM": cmd_dm,
    "SHUTDOWN": cmd_shutdown,
    "SEARCH": cmd_search,
}

async def do_commands(reply: str, channel: discord.TextChannel) -> str:
    matches = re.finditer(r"\[([A-Z]+):\s*(.*?)\]", reply, re.IGNORECASE)

    for match in matches:
        cmd_name = match.group(1).upper()
        raw_args = match.group(2)

        handler = COMMANDS.get(cmd_name)
        if handler:
            # Split args by comma and strip whitespace.
            args = [a.strip() for a in raw_args.split("|")]
            await handler(args, channel)
            if handler == cmd_search:
                return ""

    pattern = r"\[(?:" + "|".join(COMMANDS.keys()) + r"):.*?\]"
    clean_reply = re.sub(pattern, "", reply, flags=re.IGNORECASE).strip()
    return clean_reply

def get_time(time: datetime = None) -> str:
    msg_time = time.astimezone(CET_TZ) if time else datetime.datetime.now(CET_TZ)
    return f"[{msg_time.year}-{msg_time.month:02d}-{msg_time.day:02d} {msg_time.hour:02d}:{msg_time.minute:02d}]"
        
with open("token.txt", "r") as t:
    TOKEN = t.read()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'{client.user} is connected to the following server:\n')
    Femboy.init(client.guilds, get_time())
    if len(client.guilds) > 0:
        activity_prompt = f"Welcome Zack! Please change your status to your mood right now!"
        await do_reply(message_str=activity_prompt, from_user=False, name="server", channel=client.guilds[0].system_channel, send=False)

    for server in client.guilds:
        greet_prompt = f"You can change your nickname which is currently \"{client.guilds[0].me.nick}\". Please greet the server, {server.name}."
        await do_reply(message_str=greet_prompt, from_user=False, name="server", channel=client.guilds[0].system_channel)
        print(f'{server.name} (id: {server.id})')

    if len(client.guilds) == 0:
        activity = discord.CustomActivity(name=fallback_activity)
        await client.change_presence(activity=activity)

async def do_reply(message: discord.Message = None, message_str: str = None, name: str = None, from_user: bool = True, channel: discord.TextChannel = None, send=True):
    if message is None and message_str is None:
        print("Warning: Cannot generate a reply without a message or message string.")
        return

    if message is None and channel is None:
        print("Warning: Cannot generate a reply without a channel, either from message or channel parameter itself.")
        return

    if message is None and name is None:
        print("Warning: Cannot generate a reply without a name, either from message or name parameter itself.")
        return

    if message:
        if message.content == "":
            return
        channel = message.channel

        if message.author.bot:
            return
        if message.author == client.user:
            return
    elif message_str == "":
        return

    if message:
        clean_content = message.content
    else:
        clean_content = message_str
    is_mentioned = False

    for label in Femboy.mention_labels:
        if label.lower() in clean_content.lower():
            is_mentioned = True
            break

    if message:
        if client.user in message.mentions:
            is_mentioned = True
            clean_content = (
                clean_content.replace(f"<@{client.user.id}>", "")
                .replace(f"<@!{client.user.id}>", "")
            )

    if clean_content.startswith("!zack"):
        clean_content = clean_content.removeprefix("!zack")
        is_mentioned = True

    clean_content = clean_content.strip()

    if not is_mentioned and from_user:
        # Save message to history even though zack wasn't mentioned.
        Femboy.save_user_history(clean_content, message.author.name, get_time(message.created_at))
        return

    async with channel.typing():
        if clean_content == "history" and from_user:
            history = "This is the chat history that I have recorded, (*nya*):\n"
            for i, msg in enumerate(Femboy.messages):
                if i == 0: # Skip system prompt.
                    continue
                history += msg["content"] + "\n"
            history_messages = resize_reply(history)
            for reply in history_messages:
                await channel.send(reply)
            return

        if from_user:
            print("-----------------------------------------------------------")
        print(clean_content)

        if from_user and message.reference and message.reference.message_id:
            try:
                replied_msg = await channel.fetch_message(message.reference.message_id)
                clean_content = f"[Replying to {replied_msg.author.name}: \"{replied_msg.content}\"]\n{clean_content}"
            except discord.NotFound:
                pass
        
        raw_reply = await asyncio.to_thread(Femboy.do_chat, clean_content, message.author.name if message else name, time=get_time(message.created_at if message else None))
        print(raw_reply)
        clean_reply = await do_commands(raw_reply, channel)
        if send:
            #clean_reply = "\n".join(line for line in clean_reply.splitlines() if line.strip()) # Remove empty lines.
            replies = resize_reply(clean_reply)
            if replies:
                try:
                    await message.reply(replies[0])
                    for i in range(1, len(replies), 1):
                        await channel.send(replies[i])
                except:
                    for reply in replies:
                        await channel.send(reply)

@client.event
async def on_message(message: discord.Message):
    await do_reply(message=message)
    return

@tasks.loop(minutes=75)
async def update_mood_status():
    if len(client.guilds) < 1:
        return

    update_mood_status.change_interval(minutes=random.randint(30, 120))

    message = "Change your discord status to describe what you're doing right now our your current mood."
    do_reply(message_str=message, from_user=False, name="server", channel=client.guilds[0].system_channel)

@client.event
async def on_member_join(member: discord.Member):
    channel = member.guild.system_channel

    if channel is not None:
        message = f"{member.name} joined the server!"
        await do_reply(message_str=message, from_user=False, name="server", channel=member.guild.system_channel)

@client.event
async def on_member_remove(member: discord.Member):
    channel = member.guild.system_channel

    if channel is not None:
        message = f"{member.name} left the server!"
        await do_reply(message_str=message, from_user=False, name="server", channel=member.guild.system_channel)

@client.event # We need to test this.
async def on_guild_channel_create(channel: discord.TextChannel):
    message = f"Channel with name {channel.name} was just created! Say your thoughts!"
    await do_reply(message_str=message, from_user=False, name="server", channel=channel)

@client.event
async def on_presence_update(before: discord.Member, after: discord.Member):
    if after.bot:
        return

    reply = True
    if random.randint(0, 3) < 3:
        reply = False

    if before.status == discord.Status.offline and after.status != discord.Status.offline:
        message = f"{after.name} just came online!"

        if reply:
            await do_reply(message_str=message, from_user=False, name="server", channel=after.guild.system_channel)
        else:
            Femboy.save_user_history(message, "server", get_time())

    if before.status != discord.Status.offline and after.status == discord.Status.offline:
        message = f"{after.name} just went offline!"

        if reply:
            await do_reply(message_str=message, from_user=False, name="server", channel=after.guild.system_channel)
        else:
            Femboy.save_user_history(message, "server", get_time())

@client.event
async def on_message_delete(message: discord.Message):
    if message.author.bot:
        return

    message_for_ai = f"{message.author.name} deleted their message of \"{message.content}\"."
    await do_reply(message_str=message_for_ai, from_user=False, name="server", channel=message.channel)

client.run(TOKEN)