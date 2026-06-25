import random
from rich.console import Console
from rich.panel import Panel
from cache import local_pokemon, local_moves
from natures import NATURES, apply_nature

console = Console()


def rival_team():
    pokemons = local_pokemon()
    moves = local_moves()

    npc_team = []
    
    all_pokemon_names = list(pokemons.keys())
    chosen_pokemon = random.sample(all_pokemon_names, 6)

    console.print("\n[bold red] Generating rival team...[/bold red]")

    for nome_poke in chosen_pokemon:
        pokemon_db = pokemons[nome_poke]
        
        if "abilities" in pokemon_db and pokemon_db["abilities"]:
            ability_chosen = random.choice(pokemon_db["abilities"])
            ability_string = f"{ability_chosen['name'].capitalize()} {'(Hidden)' if ability_chosen['is_hidden'] else ''}"
        else:
            ability_string = "Overgrow"

        chosen_nature = random.choice(NATURES)

        possible_moves = [m["name"] for m in pokemon_db["moves"] if m["name"] in moves]
        
        max_moves = min(4, len(possible_moves))
        chosen_moves = random.sample(possible_moves, max_moves)
        formatted_moves = [g.capitalize() for g in chosen_moves]
        
        stats_with_nature = apply_nature(pokemon_db["stats"], chosen_nature)

        pokemon_rival = {
            "name": nome_poke.capitalize(),
            "ability": ability_string,
            "nature": chosen_nature,
            "moves": formatted_moves,
            "stats": stats_with_nature,
            "sprites": pokemon_db["sprites"]
        }
        
        npc_team.append(pokemon_rival)

    console.print(Panel("[bold red]Rival's Team[/bold red]", expand=False))
    for p in npc_team:
        console.print(f"• [bold red]{p['name']}[/bold red] | Ability: [yellow]{p['ability']}[/yellow] | Nature: [cyan]{p['nature']}[/cyan]")
        console.print(f"  Moves: [gray]{', '.join(p['moves'])}[/gray]\n")

    return npc_team