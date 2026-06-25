from InquirerPy import inquirer
from rich.console import Console
from rich.panel import Panel
from cache import local_moves, local_pokemon
from natures import NATURES, apply_nature


console = Console()


def team_builder():
    pokemons = local_pokemon()
    moves = local_moves()
    
    player_team = []
    pokemon_options = [name.capitalize() for name in pokemons.keys()]

    console.print(Panel.fit("[bold green] POKÉMON TEAM BUILDER [/bold green]\nSelect 6 Pokemons for your team"))

    for i in range(1, 7):
        console.print(f"\n[bold cyan]=== Choosing Pokémon #{i} ===[/bold cyan]")
        
        chosen_pokemon = inquirer.select(
            message=f"Selecting team member number {i}:",
            choices=pokemon_options
        ).execute()
        
        pokemon_options.remove(chosen_pokemon)
        
        pokemon_db = pokemons[chosen_pokemon.lower()]
        
        if "abilities" in pokemon_db:
            ability_options = [
                f"{a['name'].capitalize()} {'(Hidden)' if a['is_hidden'] else ''}" 
                for a in pokemon_db["abilities"]
            ]
        else:
            ability_options = ["Overgrow", "Chlorophyll (Hidden)"]

        chosen_ability = inquirer.select(
            message=f"Escolha a habilidade de {chosen_pokemon}:",
            choices=ability_options
        ).execute()

        chosen_nature = inquirer.select(
            message=f"Escolha a Nature de {chosen_pokemon}:",
            choices=NATURES
        ).execute()

        possible_moves = [m["name"].capitalize() for m in pokemon_db["moves"] if m["name"] in moves]
        
        max_moves = min(4, len(possible_moves))
        
        console.print(f"[yellow]Select {max_moves} moves for {chosen_pokemon} (Use SPACE to mark and ENTER to confirm):[/yellow]")
        
        chosen_moves = inquirer.checkbox(
            message=f"Moves for {chosen_pokemon}:",
            choices=possible_moves,
            validate=lambda resultado: len(resultado) == max_moves,
            invalid_message=f"You need to choose {max_moves} moves!"
        ).execute()
        
        stats_with_nature = apply_nature(pokemon_db["stats"], chosen_nature)

        selected_pokemon = {
            "name": chosen_pokemon,
            "ability": chosen_ability,
            "nature": chosen_nature,
            "moves": chosen_moves,
            "stats": stats_with_nature,
            "sprites": pokemon_db["sprites"]
        }
        
        player_team.append(selected_pokemon)
        console.print(f"[green]{chosen_pokemon} added to the team![/green]")

    console.clear()
    console.print(Panel("[bold green] YOUR TEAM IS READY FOR BATTLE! [/bold green]", expand=False))
    for p in player_team:
        console.print(f"• [bold magenta]{p['name']}[/bold magenta] | Ability: [yellow]{p['ability']}[/yellow] | Nature: [cyan]{p['nature']}[/cyan]")
        console.print(f"  Moves: [gray]{', '.join(p['moves'])}[/gray]\n")

    return player_team