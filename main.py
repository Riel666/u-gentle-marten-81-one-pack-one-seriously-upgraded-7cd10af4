"""One upgraded recipe for a single pack of instant noodles, 1000 characters at most.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "One pack chicken instant noodles. Broth boost: 1 tsp white miso, 1 tsp chilli crisp, 1 tsp soy sauce, a squeeze of lime. Protein: 1 chicken thigh, sliced thin. Vegetables: 2 spring onions, sliced; a handful of spinach. Egg: 1, soft-boiled 6 minutes. Toppings: toasted sesame seeds, chilli oil. Boil 500 ml water; cook noodles 2 minutes on medium-high, add thigh and spinach for 1 minute more. Stir in miso, chilli crisp and soy; simmer 30 seconds. Serve in a bowl topped with the peeled halved egg, spring onions, sesame and chilli oil, lime on the side. Variations: 4 prawns instead of the thigh, or a spoon of peanut butter instead of miso. Tips: keep the noodles slightly underdone, they finish in the hot broth; season after the flavour sachet, not before; eat at once, the noodles drink the broth fast."


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
