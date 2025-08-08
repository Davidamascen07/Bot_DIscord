import discord
from discord.ext import commands
from config import TOKEN
from voice_recorder import salvar_audio
import asyncio
import datetime
import os

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix='!', intents=intents)

gravação_ativa = False
gravação_task = None
gravação_tipo = None

def get_voice_client(ctx):
    return ctx.voice_client or discord.utils.get(ctx.bot.voice_clients, guild=ctx.guild)

@bot.event
async def on_ready():
    print(f'Bot {bot.user} está online.')

@bot.command()
async def entrar(ctx):
    if ctx.author.voice:
        canal = ctx.author.voice.channel
        await canal.connect()
        await ctx.send('Sou o Dono da bola PORRAAAA!')
    else:
        await ctx.send('Você é Burro? Entra na call seu ruim.')

@bot.command()
async def sair(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send('Saí do canal de voz!')
    else:
        await ctx.send('Não estou em nenhum canal de voz.')

@bot.command()
async def status(ctx):
    global gravação_ativa, gravação_tipo
    if gravação_ativa:
        await ctx.send(f'Gravação ativa: {gravação_tipo}')
    else:
        await ctx.send('Bot está online e pronto para gravar.')

@bot.command()
async def gravar_canal(ctx):
    global gravação_ativa, gravação_task, gravação_tipo
    if gravação_ativa:
        await ctx.send('Já existe uma gravação em andamento.')
        return
    if ctx.author.voice:
        canal = ctx.author.voice.channel
        if ctx.voice_client is None:
            await canal.connect()
        voice_client = get_voice_client(ctx)
        if not voice_client:
            await ctx.send('Não consegui conectar ao canal de voz.')
            return
        gravação_ativa = True
        gravação_tipo = 'canal'
        await ctx.send('Gravação geral do canal iniciada!')
        gravação_task = asyncio.create_task(gravar_audio_canal(ctx, voice_client))
    else:
        await ctx.send('Você precisa estar em um canal de voz para iniciar a gravação.')

async def gravar_audio_canal(ctx, voice_client):
    global gravação_ativa
    caminho = os.path.join('gravacoes', 'canal', f"canal_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.wav")
    # Simulação: gravação real exigiria manipulação de áudio PCM
    await asyncio.sleep(10)  # Simula gravação de 10 segundos
    with open(caminho, 'wb') as f:
        f.write(b'')  # Arquivo vazio para simulação
    gravação_ativa = False
    await ctx.send(f'Gravação do canal salva em {caminho}')

@bot.command()
async def gravar_usuarios(ctx):
    global gravação_ativa, gravação_task, gravação_tipo
    if gravação_ativa:
        await ctx.send('Já existe uma gravação em andamento.')
        return
    if ctx.author.voice:
        canal = ctx.author.voice.channel
        if ctx.voice_client is None:
            await canal.connect()
        voice_client = get_voice_client(ctx)
        if not voice_client:
            await ctx.send('Não consegui conectar ao canal de voz.')
            return
        gravação_ativa = True
        gravação_tipo = 'usuarios'
        await ctx.send('Gravação separada por usuário iniciada!')
        gravação_task = asyncio.create_task(gravar_audio_usuarios(ctx, voice_client))
    else:
        await ctx.send('Você precisa estar em um canal de voz para iniciar a gravação.')

async def gravar_audio_usuarios(ctx, voice_client):
    global gravação_ativa
    # Simulação: gravação real exigiria manipulação de áudio PCM por usuário
    await asyncio.sleep(10)  # Simula gravação de 10 segundos
    for usuario in ['usuario1', 'usuario2']:
        caminho = os.path.join('gravacoes', 'usuarios', usuario, f"{usuario}_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.wav")
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        with open(caminho, 'wb') as f:
            f.write(b'')  # Arquivo vazio para simulação
    gravação_ativa = False
    await ctx.send('Gravação separada por usuário salva!')

@bot.command()
async def parar_gravacao(ctx):
    global gravação_ativa, gravação_task
    if not gravação_ativa:
        await ctx.send('Não há gravação em andamento.')
        return
    if gravação_task:
        gravação_task.cancel()
        gravação_task = None
    gravação_ativa = False
    await ctx.send('Gravação parada!')

bot.run(TOKEN)
