import os
from pathlib import Path
import json


def build_tree(root_path: Path, ignore_dirs=None):
    if ignore_dirs is None:
        ignore_dirs = {".venv", "__pycache__", ".git", ".idea"}

    def walk(dir_path):
        tree = {}
        try:
            for item in sorted(dir_path.iterdir()):
                if item.is_dir():
                    if item.name in ignore_dirs:
                        continue
                    tree[item.name] = walk(item)
                else:
                    tree.setdefault("__files__", []).append(item.name)
        except PermissionError:
            pass
        return tree

    return {root_path.name: walk(root_path)}


def print_tree(tree, indent=0):
    for key, value in tree.items():
        if key == "__files__":
            for file in value:
                print("  " * indent + f"- {file}")
        else:
            print("  " * indent + f"{key}/")
            print_tree(value, indent + 1)


def main():
    # 1. Ask for root folder path
    root_input = input("Enter the root folder path: ").strip()

    root_path = Path(root_input)

    if not root_path.exists() or not root_path.is_dir():
        print("Invalid folder path. Please try again.")
        return

    # 2. Build structure
    tree = build_tree(root_path)

    # 3. Ask output format
    choice = input("Output format? (json / print): ").strip().lower()

    # 4. Display accordingly
    if choice == "json":
        print(json.dumps(tree, indent=2))
    else:
        print_tree(tree)


if __name__ == "__main__":
    main()
