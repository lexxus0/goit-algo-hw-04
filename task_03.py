import sys
from pathlib import Path
from colorama import Fore

def print_tree(path, indent=""):
    path = Path(path)
    if not path.exists():
        print("Path not found")
        return
    for item in path.iterdir():
        if item.is_dir():
            print(indent + Fore.BLUE + "├── " + item.name)
            print_tree(item, indent + "    ")
        else:
            print(indent + Fore.GREEN + "└── " + item.name)

if __name__ == "__main__":
    print_tree(sys.argv[1])