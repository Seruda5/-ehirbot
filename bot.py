from config import *
from logic import *
import discord
from discord.ext import commands
from config import TOKEN

# Veri tabanı yöneticisini başlatma
manager = DB_Map("database.db")
manager.create_user_table()  # Tabloyu başlat

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot başlatıldı!")

@bot.command()
async def start(ctx: commands.Context):
    await ctx.send(f"Merhaba, {ctx.author.name}. Mevcut komutların listesini keşfetmek için !help_me yazın.")

@bot.command()
async def help_me(ctx: commands.Context):
    await ctx.send(
        "**Kullanılabilir Komutlar:**\n"
        "`!start` - Botu başlatır.\n"
        "`!remember_city <şehir>` - Şehri kaydeder.\n"
        "`!show_city <şehir>` - Belirtilen şehri haritada gösterir.\n"
        "`!show_my_cities` - Kaydettiğin şehirleri haritada gösterir.\n"
        "`!help_me` - Bu yardım mesajını gösterir."
    )

@bot.command()
async def show_city(ctx: commands.Context, *, city_name=""):
    coords = manager.get_coordinates(city_name)
    if coords:
        path = f"{city_name}_map.png"
        manager.create_graph(path, [city_name])
        file = discord.File(path, filename=path)
        await ctx.send(f"{city_name} haritası:", file=file)
    else:
        await ctx.send("Şehir bulunamadı. Lütfen İngilizce ve doğru formatta girin.")

@bot.command()
async def show_my_cities(ctx: commands.Context):
    cities = manager.select_cities(ctx.author.id)
    if cities:
        path = f"{ctx.author.id}_cities_map.png"
        manager.create_graph(path, cities)
        file = discord.File(path, filename=path)
        await ctx.send("Kaydettiğiniz şehirlerin haritası:", file=file)
    else:
        await ctx.send("Henüz hiç şehir kaydetmediniz.")

@bot.command()
async def remember_city(ctx: commands.Context, *, city_name=""):
    if manager.add_city(ctx.author.id, city_name):
        await ctx.send(f'{city_name} şehri başarıyla kaydedildi!')
    else:
        await ctx.send("Hatalı format. Lütfen şehir adını İngilizce olarak ve komuttan sonra bir boşluk bırakarak girin.")

if __name__ == "__main__":
    bot.run(TOKEN)
