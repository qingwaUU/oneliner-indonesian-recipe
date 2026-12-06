"""Soto Ayam recipe entry for the make.fun Indonesian recipe bounty.

Running this program writes one concrete Indonesian recipe - the dish,
its ingredients with amounts, and clear steps a home cook can follow -
to /output/entry.txt, then prints the recipe's character count.
"""

import os

RECIPE = """SOTO AYAM - Indonesia's golden chicken soup (serves 4)

Turmeric, lemongrass and lime leaf scent the broth before the first spoonful: silky, golden, bright from lime, deeply comforting.

INGREDIENTS
500 g chicken thighs; 1.5 L water; 2 lemongrass stalks, bruised; 3 lime leaves; 2 cm galangal; 3 cloves garlic, 5 shallots, 2 cm turmeric, 2 cm ginger, 1 tsp coriander seeds, 1/2 tsp white pepper - ground to a paste; 1 tbsp oil; salt, sugar. To serve: 100 g rice vermicelli, 2 boiled eggs, bean sprouts, shredded cabbage, fried shallots, lime wedges, sambal, kecap manis.

METHOD
1. Simmer chicken in water 30 minutes; skim, lift out and shred the meat.
2. Fry spice paste in oil 3 minutes until fragrant.
3. Stir paste, lemongrass, lime leaves and galangal into the broth; simmer 15 minutes. Season with salt and sugar.
4. Soak vermicelli 5 minutes in hot water; drain.
5. Ladle broth over vermicelli, chicken, sprouts, cabbage. Top with egg, fried shallots, lime and sambal. Serve steaming hot."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)

print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")
