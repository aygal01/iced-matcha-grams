import os

TEXT = """Iced Matcha Latte
4 g ceremonial matcha, sifted
60 g water, 75°C
10 g honey or sugar
180 g cold milk
120 g ice
1. Whisk matcha with 15 g water to a smooth paste. Add the rest; whisk fast in an M motion 20-30 seconds till foamy. Stir in sweetener.
2. Add ice to a glass, pour in milk, then slowly pour matcha over ice to layer. Stir to drink.
Tip: never use boiling water—75°C keeps matcha sweet, not bitter; 4:60:180 is vivid, not milky.
Clumps? Sift and paste first; bitter = water too hot.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT, end="")


if __name__ == "__main__":
    main()
