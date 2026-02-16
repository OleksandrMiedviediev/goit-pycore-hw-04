from colorama import Fore, Back, Style
from pathlib import Path
import sys

def parse_path(path: Path, prefix: str = ""):
    for el in path.iterdir():
        if el.is_dir():
            print(f"{prefix}{Fore.BLUE}{el.name}/")
            parse_path(el, prefix + (" " * len(el.name)))
        else:
            print(f"{prefix}{Fore.GREEN}{el.name}")

def main():
    args = sys.argv[1::]

    if len(args) != 1:
        print(Fore.YELLOW + "To run script enter one param.")
        return

    path = Path(args[0])

    if not path.exists():
        print(Fore.RED + f"Path '{path}' doesn't exist.")
        return
    if not path.is_dir():
        print(Fore.RED + f"Path '{path}' doesn't point to a directory.")
        return

    print(Fore.CYAN + f"Directory structure: {path.resolve()}")
    parse_path(path)

if __name__ == "__main__":
    main()