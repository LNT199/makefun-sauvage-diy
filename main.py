import os

ENTRY = (
    "Sauvage at Home — inspired-by DIY, 30 g EDP at 18% (not Dior's formula).\n"
    "CONCENTRATE 5.40 g, weigh base-first in amber glass: ambroxan 1.35 g + vanilla "
    "absolute 0.60 g (12 drops) — warm gently till the ambroxan melts clear; "
    "lavender 1.20 g (24 drops), Sichuan pepper 0.30 g (6), star anise 0.15 g (3); "
    "Calabrian bergamot FCF 1.80 g (36 drops) last.\n"
    "MACERATE 14 days, dark and cool, shake daily; blotter-test day 7 and 14 — "
    "bergamot still bright on top, ambroxan-vanilla on the drydown.\n"
    "DILUTE with 24.60 g perfumer's alcohol (95% ethanol), rest 7 more days, filter "
    "into a spray bottle. Final: 18% EDP.\n"
    "SAFETY: patch-test 1 drop of the diluted blend on your inner forearm, wait "
    "24 h. Ethanol is flammable — no flame, mix away from the stove, open a window. "
    "FCF bergamot is furocoumarin-free, so no sun sensitivity. Store amber glass, "
    "cool and dark, labelled with the date, away from children."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
