import os

RECIPE = """2 AM Tuna Seaweed Tacos

Three ingredients:
- 1 small can or pouch of tuna
- Mayonnaise
- Roasted seaweed snack sheets

Make it:
1. Drain the tuna into a small bowl and flake it with a fork.
2. Stir in a heaped spoonful of mayonnaise until glossy and creamy.
3. Put a small spoonful of tuna on a seaweed sheet, fold it like a taco, and bite at once.
4. Build the next taco only after finishing the last.

Cool, rich tuna in a shatter-crisp, toasty shell. One bowl, one fork, no stove, no soggy bites — just creamy crunch at 2 AM.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(RECIPE)


if __name__ == "__main__":
    main()
