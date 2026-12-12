"""Houseplant final bottle, approved by jroot 2026-12-12 21:35 WIB (duel +2/+2 vs leaf-cup)."""
import pathlib
ENTRY = 'Please, warm her bottle first; thirty-one mornings dry, I’ve folded my driest leaf into a cup for whatever your shower splashes.'
out = pathlib.Path('/output/entry.txt')
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding='utf-8')
print(ENTRY)
