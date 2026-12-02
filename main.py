"""Write the winning fried rice recipe to /output/entry.txt."""

import os
from pathlib import Path

RECIPE = """THE GOLDEN RICE CAKE WOK
For 2: 3 cups day-old jasmine rice, 2 lap cheong diced, 1 salted duck egg yolk mashed, 2 eggs, 2 tbsp light soy, 1 tbsp dark soy, 1 tbsp Shaoxing wine, 4 spring onions, 3 garlic cloves, 1 tbsp ginger, 1 cup diced carrots.
Heat the wok on high 2 min until smoking. Add 1 tbsp oil and the sausage, fry 1 min. Add garlic, ginger and onion whites, 20 sec. Add rice and press into a flat cake; leave 2 min until the base crackles and browns. Break the cake up, pour soy, dark soy and wine around the rim, toss 1 min. Push rice aside, scramble eggs 30 sec, fold through. Crumble the yolk and carrots in, toss 30 sec, rest 1 min.
Variations: swap sausage for diced ham; add a fried egg on top.
Tips: day-old rice fries separate, never fresh; the untouched cake is where the smoke lives; a dry screaming-hot wok keeps every grain from going soggy."""

out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
text = RECIPE.strip()
assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
(out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
print("wrote", out_dir / "entry.txt", len(text), "chars")
