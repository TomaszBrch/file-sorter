import json
import shutil
from pathlib import Path

HISTORY_FILE = Path("last_run.json")

def get_category_for_extension(extension: str, extensions: dict[str,list[str]]) -> str:

    for key, value in extensions.items():
        if extension in value:
            return(key)
    return("Other")
def move_file(directory:Path, destination_directory:Path) -> None:

    _ = shutil.move(src=directory, dst=destination_directory)

def get_unique_path(destination: Path, )-> Path:
    if not destination.exists():
        return destination
    

    parent : Path = destination.parent

    stem: str = destination.stem

    suffix : str = destination.suffix.lower()

    counter : int = 1

    while destination.exists():
        destination = parent / f"{stem} ({counter}){suffix}"
        counter += 1
        
    return destination

def organize_directory(directory:Path, extensions:dict[str,list[str]], dry_run: bool = False,) -> None:
    
    moves: list[dict[str,str]] = []
    for item in directory.iterdir():
        if item.is_file():

            
            extension: str = item.suffix.lower()
            
            category = get_category_for_extension(extension, extensions)
            
            source: Path = directory / item.name

            if dry_run:
                print(f"[DRY RUN] would move: {item.name} -> {category}/{item.name}")
                
            else:
                target_folder:Path = directory / category
                target_folder.mkdir(parents=True,exist_ok=True)
                
                # destination: Path = target_folder / item.name

                destination : Path = get_unique_path(destination=target_folder / item.name)

                move_file(directory=source, destination_directory=destination)
                moves.append({"source":str(item), "destination":str(destination)})
                print(f"Moved: {item.name} -> {category}/{item.name} ")
                
        if not dry_run and moves:
            with HISTORY_FILE.open("w") as f:
                json.dump(moves, f, indent=4)
def undo_lastest_sort(history_path:Path = HISTORY_FILE):
    if not history_path.exists():
        print("Nothing to undo.")
        return
    with history_path.open("r") as f:
        last_run = json.load(f)  # pyright: ignore[reportAny]

    if not isinstance(last_run, list):
        print("Error: History file is corrupted")
        return
        
    for move in reversed(last_run):  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType]
        dst = Path(move["destination"])  # pyright: ignore[reportUnknownArgumentType]
        src: Path = Path(move["source"])  # pyright: ignore[reportUnknownArgumentType]
        
        if dst.exists():
            move_file(dst,src)

        print(f"Restored {dst.name}")

        if dst.parent.exists() and not any(dst.parent.iterdir()):
            dst.parent.rmdir()
            
    history_path.unlink()














