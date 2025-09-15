import discord
from discord.ext import commands
import random
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

rutinas = {
    "Lunes": [
        "Calentamiento: 3 series de 30 jumpingjacks, 3 series de 30s skipping, movimientos de articulación",
        "Trotar 5k en 30min ",
        "5 series de 10 flexiones",
        "5 series de 20 abdominales",
        "5 series de 15 biseps",
        "5 series de 10 espalda",
        "Estirar",
    ]
    ,
    "Martes": [
        "Calentamiento: 3 series de 30 jumpingjacks, 3 series de caballitos, movimientos de articulación",
        "Trotar 5k en 30min ",
        "4 series de 50 veces pantorrilla",
        "4 series de 15 sentadillas",
        "4 series de 10 bailarinas con cada pierna",
        "4 series de 20 sentadillas bulgaras",
        "4 series de 15 tijeras",
        "Estirar",
    ]
    ,
    "Miércoles": [
        "Calentamiento: ejercicios de banda y movimiento de articulación",
        "Trotar 3k en 20min",
        "3 series de 20 peso muerto",
        "3 series de 20 abdominales",
        "3 series de 20 sentadillas",
        "3 series de 15 hombros",
        "3 series de 10 patadas"
        "Estirar",
    ]
    ,
    "Jueves": [
        "Calentamiento: dominadas, movimiento de articulación",
        "3 series de 4 sigsag, enganche, patear",
        "3 series de Bicicletas, elastica y pase",
        "3 series de Pisar el balon por 1min",
        "3 series de Saltar lazo por 1min"
        "Estirar",
    ]
    ,
    "Viernes": [
        "Estiramiento",
    ]
}
comida = {
    "Con fruta": [
        "Batido de banano",
        "Fresas con crema Why Not",
        "Pan con guacate y huevo",
        "yogur griego con avena y arandanos",
    ]
    ,
    "Con Galletas": [
        "galletas saltin con mermelada",
        "tostadas con chocolate",
        "galleta de chips con leche de almendras",
    ]
    ,
    "Para la sed": [
        "Agua con limon",
        "Batido de banano",
        "Gelatina con yogur griego",
        "Hatsu",
        "limonada",
    ]
}
@bot.command()
async def rutina(ctx, *, dia: str):
    if dia in rutinas:
        ejercicios = "\n".join(rutinas[dia])
        await ctx.send(f"Aqui tienes la rutina del día {dia}:\n{ejercicios}")
    else:
        await ctx.send("Ese día no tiene rutina registrada.")

@bot.command()
async def comidas(ctx, *, tipo: str):
    if tipo in comida:
        recetas = "\n".join(comida[tipo])
        await ctx.send(f"Aqui tienes la comida saludable {tipo}:\n{recetas}")
    else:
        await ctx.send("Este tipo de comdida no esta registrada.")


bot.run()
