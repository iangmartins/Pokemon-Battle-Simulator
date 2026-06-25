import random
from InquirerPy import inquirer
from rich.console import Console
from rich.panel import Panel
from cache import local_moves

console = Console()

def first_attacker(player_pokemon, rival_pokemon):
    player_speed = player_pokemon["stats"]["speed"]
    rival_speed = rival_pokemon["stats"]["speed"]
    
    if player_speed > rival_speed:
        return "player", "rival"
    elif rival_speed > player_speed:
        return "rival", "player"
    else:
        return random.choice([("player", "rival"), ("rival", "player")])
    
def choose_pokemon(player_team):
    alive = [p for p in player_team if p["stats"]["hp"] > 0]
    
    options = [p["name"] for p in alive]
    
    choice = inquirer.select(
        message="Select next Pokemon:",
        choices=options
    ).execute()
    
    for p in alive:
        if p["name"] == choice:
            return p

def pokemon_attack(attacker, receiver, move_name, moves):
    move = moves.get(move_name.lower())
    
    move_power = move.get("power") if move else 40
    if move_power is None: 
        move_power = 0
        
    #Simplified damage formula for now   
    damage = int(move_power * (attacker["stats"]["attack"] / receiver["stats"]["defense"]) * 0.1)
    damage = max(5, damage)
    
    receiver["stats"]["hp"] -= damage
    if receiver["stats"]["hp"] < 0:
        receiver["stats"]["hp"] = 0
        
    console.print(f"[bold]{attacker['name']}[/bold] used [cyan]{move_name}[/cyan]!")
    console.print(f"[bold]{receiver['name']}[/bold] received  [bold red]{damage} damage[/bold red].")

def battle(player_team, rival_team):
    moves = local_moves()
    
    player_pokemon = player_team[0]
    rival_pokemon = rival_team[0]
    
    console.print(Panel.fit(
        f"[bold green]BATTLE STARTED![/bold green]\n"
        f"You sent: [bold cyan]{player_pokemon['name']}[/bold cyan] (HP: {player_pokemon['stats']['hp']})\n"
        f"Rival sent: [bold red]{rival_pokemon['name']}[/bold red] (HP: {rival_pokemon['stats']['hp']})",
        title="ARENA POKÉMON"
    ))

    while any(p["stats"]["hp"] > 0 for p in player_team) and any(p["stats"]["hp"] > 0 for p in rival_team):
        console.print(f"\n[bold yellow]--- STATUS ---[/bold yellow]")
        console.print(f"Your {player_pokemon['name']}: [green]{player_pokemon['stats']['hp']} HP[/green]")
        console.print(f"Rival {rival_pokemon['name']}: [red]{rival_pokemon['stats']['hp']} HP[/red]\n")
        
        move_player = inquirer.select(
            message=f"What {player_pokemon['name']} should do?",
            choices=player_pokemon["moves"]
        ).execute()
        
        move_rival = random.choice(rival_pokemon["moves"])
        
        first, second = first_attacker(player_pokemon, rival_pokemon)
        
        if first == "player":
            pokemon_attack(player_pokemon, rival_pokemon, move_player, moves)
            
            if rival_pokemon["stats"]["hp"] <= 0:
                console.print(f"\n[bold red]{rival_pokemon['name']} is out of combat![/bold red]")
                
                rival_alive = [p for p in rival_team if p["stats"]["hp"] > 0]
                if rival_alive:
                    rival_pokemon = random.choice(rival_alive)
                    console.print(f"Rival sent [bold red]{rival_pokemon['name']}[/bold red]!")
                continue
                
            pokemon_attack(rival_pokemon, player_pokemon, move_rival, moves)
            
        else:
            pokemon_attack(rival_pokemon, player_pokemon, move_rival, moves)
            
            if player_pokemon["stats"]["hp"] <= 0:
                console.print(f"\n[bold red]{player_pokemon['name']}[/bold red] is out of combat!")
                if any(p["stats"]["hp"] > 0 for p in player_team):
                    player_pokemon = choose_pokemon(player_team)
                    console.print(f"Your sent [bold red]{player_pokemon['name']}[/bold red]!")
                continue
                
            pokemon_attack(player_pokemon, rival_pokemon, move_player, moves)
            if rival_pokemon["stats"]["hp"] <= 0:
                console.print(f"\n{rival_pokemon['name']} is out of combat!")
                rival_alive = [p for p in rival_team if p["stats"]["hp"] > 0]
                if rival_alive:
                    rival_pokemon = random.choice(rival_alive)
                    console.print(f"Rival sent [bold red]{rival_pokemon['name']}[/bold red]!")
                continue
            
        if player_pokemon["stats"]["hp"] <= 0:
            console.print(f"\n[bold red]{player_pokemon['name']}[/bold red] is out of combat!")
            if any(p["stats"]["hp"] > 0 for p in player_team):
                player_pokemon = choose_pokemon(player_team)
                console.print(f"Your sent [bold red]{player_pokemon['name']}[/bold red]!")
                
    console.print("\n" + "="*40)
    if any(p["stats"]["hp"] > 0 for p in player_team):
        console.print(Panel("[bold green]Congratulations! You Won![/bold green]"))
    else:
        console.print(Panel("[bold red]Game Over! You Lost![/bold red]"))