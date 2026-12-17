# Draft notes — Midnight Pantry Rescue Recipe Cards
# Dish: tuna + white bean pasta; both tins live in almost every
# cupboard, need no defrosting or fresh shopping, so a tired cook
# starts with one pot and one pan only.
# Ratio anchor: 90g pasta : 120g beans : one 145g tuna tin keeps
# every forkful sauced without turning the bowl into bean stew.
# Tuna oil is an ingredient, not waste: it toasts the crumbs and
# carries garlic/chilli, so no extra oil is opened at 1 a.m.
# Breadcrumbs supply the crunch soft beans and tuna lack; toasting
# them first seasons them and leaves the pan ready for sauce.
# Salt is layered late because tuna, beans and pasta water are
# already salty; the card tastes at the end, not blind per stage.
# Acid goes in off the heat so vinegar/lemon stays bright instead
# of cooking dull; flat flavour is fixed with acid before salt.
# Pasta water makes the sauce: its starch emulsifies tuna oil to
# a glossy coating, hence 200ml is reserved before draining.
# Timing overlaps (crumbs while pasta cooks, beans in 3 min) so
# the 12-minute promise is honest; layout is scan-first: title,
# one ingredient block, numbered steps with heat/time, one tip.
import os
from pathlib import Path

ENTRY = """MIDNIGHT TUNA, WHITE BEAN & CHILLI PASTA — serves 1, 12 min
Need: 90g spaghetti; 145g tuna in oil; 120g drained white beans; 2 garlic cloves, sliced; 1/2 tsp chilli flakes; 25g breadcrumbs; 1 tsp vinegar/lemon; 1/4 tsp salt; pepper.
1. Boil pasta in 1.5L water + 1 tsp salt, 1 min shy of packet time. Save 200ml pasta water; drain.
2. Meanwhile toast crumbs in tuna oil (about 2 tbsp), medium, 2-3 min to deep gold. Set aside.
3. Same pan, low: garlic + chilli 60-90 sec, fragrant not brown. Add beans + 80ml pasta water; simmer 3 min, mashing a third.
4. Add pasta + 60ml pasta water; toss 30 sec. Fold in tuna in flakes; toss 30 sec till glossy.
5. Off heat: vinegar, salt, pepper. Flat? 1/2 tsp more vinegar before more salt.
Pro tip: mash only a third of the beans — it makes a creamy sauce with no cream, whole beans keep it hearty, crumbs at the table stay crisp.
Crumbs on top. No tuna: 240g beans + 2 tbsp oil + 1/2 tsp paprika."""

def main() -> None:
    text = ENTRY.strip() + "\n"
    # Gate self-check: UTF-8 text, 1-1000 chars, not only whitespace;
    # this card also targets the brief's 600-950 character range.
    assert 600 <= len(text) <= 950, len(text)
    assert text.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
