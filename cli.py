import argparse
from pathlib import Path

from config import load_or_create_config
from organizer import organize_directory, undo_lastest_sort


class CliArgs(argparse.Namespace):
    command: str = ""
    target : Path = Path.home() / "Downloads"
    dry_run: bool = False


def main() -> None:
    parser = argparse.ArgumentParser(

        description="Organize messy directories based on configurable rules"

    )
    _=subparsers = parser.add_subparsers(dest="command", required=True)

    sort_parser = subparsers.add_parser("sort", help="Sort files in a target directory")

    _=sort_parser.add_argument(
        "target",
        type=Path,
        nargs="?",
        default=Path.home()/ "Downloads",
        help="Directory to organize (default ~/Downloads)",

    )
    _=sort_parser.add_argument(
       "-d", "--dry-run",
        action="store_true",
        help="Preview changes without moving the files"

    )
    _=subparsers.add_parser("undo", help="Revert the most recent sort operation")
    _=args = parser.parse_args(namespace=CliArgs())

    if args.command == "sort":
        config = load_or_create_config(Path("config.json"))

        organize_directory(
            directory=args.target,
            extensions=config,
            dry_run=args.dry_run,

        )
    elif args.command == "undo":
        print("Undoing...")
        undo_lastest_sort()


if __name__ == "__main__":
    main()