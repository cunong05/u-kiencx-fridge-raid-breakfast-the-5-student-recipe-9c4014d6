#!/usr/bin/env python3
"""The 8am Hero Scramble — make.fun bounty
u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.

Writes one complete recipe for a 10-minute, high-protein breakfast a
student can make from a basic fridge to /output/entry.txt. The gate
requires UTF-8 text of 1 to 1000 characters, not only whitespace.
"""

import os

# The entry: cheesy egg, oat and spinach scramble on toast with a cool
# yogurt dollop. Every ingredient is from the brief's basic-fridge list
# (eggs, oats, yogurt, bread, frozen veg); one pan and a hob; about
# $1.50 a plate; protein is an honest rough sum (2 eggs ~12 g, 100 g
# Greek yogurt ~10 g, 40 g oats ~5 g, 30 g cheddar ~7 g, bread ~4 g,
# spinach ~2 g = ~40 g), stated conservatively as ~35 g.
ENTRY = """THE 8AM HERO SCRAMBLE - a diner-style breakfast from the fridge, for about $1.50.

Serves 1 - 10 minutes - 1 pan + hob - about 35 g protein per serving

Ingredients
- 2 large eggs
- 40 g rolled oats
- 100 g Greek yogurt
- 1 slice bread
- 30 g cheddar, grated
- 80 g frozen spinach
- 1 tsp butter or oil
- Salt, black pepper and a pinch of paprika

Steps
1. Melt the butter in a pan over medium heat, add the spinach and cook 2 minutes until wilted; season with salt and pepper.
2. Beat the eggs with half the yogurt until smooth, then stir in the oats and cheddar.
3. Pour in the egg mix and scramble gently for 2-3 minutes until just set and creamy, not dry.
4. Toast the bread while the eggs finish; pile the scramble on top.
5. Spoon the remaining yogurt on the side, dust with paprika, and eat hot.

The oats make it filling, the cheddar melts through, and the cool yogurt cuts the richness."""

OUT_DIR = "/output"


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Verify what was written: same text, within the gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "written file differs from entry"
    assert 1 <= len(written) <= 1000, f"written file is {len(written)} chars"
    print(f"Wrote {len(text)} chars (+newline) to {path}")


if __name__ == "__main__":
    main()
