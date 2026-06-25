from rich.console import Console
import os
from cache import pokemon_download, moves_download
from team_builder import team_builder
from rival_team import rival_team
from battle import battle

console = Console()

POKEMON_LIST = "pokemon_list.json"
MOVE_LIST = "move_list.json"

def setup():
    if not os.path.exists(POKEMON_LIST):
        console.print("[yellow]Pokemon List not found![/yellow]")
        pokemon_download()
        
    if not os.path.exists(MOVE_LIST):
        console.print("[yellow]Move List not found![/yellow]")
        moves_download()
        
    return

def main():
    setup()
    player_team = team_builder()
    rivals_team = rival_team()
    
    battle(player_team, rivals_team)
    

if __name__ == "__main__":
    main()