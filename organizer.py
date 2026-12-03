import json
import shutil
from pathlib import Path


def get_category_for_extension(extension: str, extensions: dict[str,list[str]]) -> str:

    for key, value in extensions.items():
        if extension in value:
            return(key)
    return("Other")
def move_file(directory:Path, destination_directory:Path) -> None:

    _ = shutil.move(src=directory, dst=destination_directory)

def organize_directory(directory:Path, extensions:dict[str,list[str]], dry_run: bool = False,) -> None:
    
    moves: list[dict[str,str]] = []
    for item in directory.iterdir():
        if item.is_file():

            
            extension: str = item.suffix.lower()
            
            category = get_category_for_extension(extension, extensions)
            
            source: Path = directory / item.name

            target_folder:Path = directory / category
            target_folder.mkdir(parents=True,exist_ok=True)

            if dry_run:
                print(f"[DRY RUN] would move: {item.name} -> {category}/{item.name}")
                
            else:
                destination: Path = target_folder / item.name
                move_file(directory=source, destination_directory=destination)
                moves.append({"source":str(item), "destination":str(destination)})
                print(f"Moved: {item.name} -> {category}/{item.name} ")
        if not dry_run and moves:
            with open("SORT_HISTORY.json", "w") as f:
                json.dump(moves, f, indent=4)




