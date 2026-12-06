import discord 
import asyncio
import random
from modelo import get_class
from secretos import TOKEN
from discord.ext import commands 

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def inicio(ctx):
    await ctx.send(f"Hola, bienvenido a mi servidor, soy {bot.user}")

@bot.command()
async def suma(ctx, num1:int, num2:int):
    resultado = num1 + num2 
    await ctx.send(f"El resultado de la suma es: {resultado}")

@bot.command()
async def archivo(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url

            await attachment.save(f"./{file_name}")
            await ctx.send(get_class(model_path="./keras_model.h5", labels_path="labels.txt", image_path=f"./{attachment.filename}"))
    else:
        await ctx.send("Debes enviar un archivo para guardarlo!")

@bot.command()
async def ppt(ctx):
    opciones = ["piedra","papel","tijera"]
    gana = {"piedra":"tijera", "papel":"piedra","tijera":"papel"}

    victorias = 0
    derrotas = 0
    empates = 0

    await ctx.send("Bievenido al juego de piedra, papel o tijera, escribe tu jugada o escribe salir terminar!")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel 

    while True:
        try:
            msg = await bot.wait_for("message", check = check, timeout=120)
        except asyncio.TimeoutError:
            await ctx.send("Pasaron 2 minutos sin responder, juego terminado")
            break
        jugada = msg.content.lower()

        if jugada == "salir":
            await ctx.send("Gracias por jugar, regresa pronto!")
            break 

        if jugada not in opciones:
            await ctx.send("Opcion no valida, escribe piedra, papel o tijeras")
            continue

        bot_jugada = random.choice(opciones)
        if jugada == bot_jugada:
            resultado = "Empate"
            empates += 1
        elif gana[jugada] ==  bot_jugada:
            resultado = "Ganaste"
            victorias += 1 
        else:
            resultado = "Perdiste"
            derrotas += 1 

        await ctx.send(f"El bot a elegido: {bot_jugada}")
        await ctx.send(f"El resultado es: {resultado}")

        await ctx.send(f"Los marcadores son:")
        await ctx.send(f"Partidas ganadas: {victorias}")
        await ctx.send(f"Partidas perdidas: {derrotas}")
        await ctx.send(f"Partidas emapatadas: {empates}")


bot.run(TOKEN)