import json
import requests
from rich.console import Console
from rich.progress import track

console = Console()

def local_pokemon():
    try:
        with open("pokemon_list.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        console.print("[bold red]Error: Could not find Pokemon List[/bold red]")
        return None

def pokemon_download():
    console.print("[bold cyan]Initializing Pokemon List download...[/bold cyan]")
    
    url_base = "https://pokeapi.co/api/v2/pokemon?limit=151"
    pokemon_list = requests.get(url_base).json()["results"]
    
    pokemon_local = {}
    
    for poke in track(pokemon_list, description="Downloading Pokemon List..."):
        name = poke["name"]
        complete_db = requests.get(poke["url"]).json()
        
        stats = {}
        for s in complete_db["stats"]:
            stat_name = s["stat"]["name"]
            stats[stat_name] = s["base_stat"]
            
        moves = []
        for m in complete_db["moves"]:
            moves.append({
                "name": m["move"]["name"],
                "url": m["move"]["url"]
            })
            
        abilities = []
        for a in complete_db["abilities"]:
            abilities.append({
                "name": a["ability"]["name"],
                "is_hidden": a["is_hidden"]
            })
            
        pokemon_local[name] = {
            "id": complete_db["id"],
            "name": name,
            "stats": stats,
            "abilities": abilities,
            "moves": moves,
            "sprites": {
                "front": complete_db["sprites"]["front_default"],
                "back": complete_db["sprites"]["back_default"]
            }
        }
        
    with open("pokemon_list.json", "w", encoding="utf-8") as f:
        json.dump(pokemon_local, f, indent=4, ensure_ascii=False)
        
    console.print("[bold green]Pokemon List downloaded successfully[/bold green]")
    
def local_moves():
    try:
        with open("move_list.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        console.print("[bold red]Error: Could not find Move List[/bold red]")
        return None

def moves_download():
    console.print("[bold cyan]Initializing Move List download...[/bold cyan]")
    
    pokemon_db = local_pokemon()
    if not pokemon_db:
        pokemon_download()
        pokemon_db = local_pokemon()

    urls_moves = set()
    for poke in pokemon_db.values():
        for m in poke["moves"]:
            urls_moves.add((m["name"], m["url"]))

    moves_local = {}

    for name, url in track(list(urls_moves), description="Downloading Move List..."):
        try:
            complete_db = requests.get(url).json()
            moves_local[name] = {
                "name": name,
                "power": complete_db.get("power"),
                "accuracy": complete_db.get("accuracy"),
                "pp": complete_db.get("pp"),
                "type": complete_db["type"]["name"],
                "damage_class": complete_db["damage_class"]["name"]
            }
        except Exception:
            continue

    with open("move_list.json", "w", encoding="utf-8") as f:
        json.dump(moves_local, f, indent=4, ensure_ascii=False)

    console.print("[bold green]Move List downloaded successfully[/bold green]")