import pathlib
ENTRY = 'By all means, run the tap for another bottle — thirty-one mornings dry, I sent a root toward your pipes; its tip died listening for water it never drank, while your baby learned to smile.'
out = pathlib.Path('/output/entry.txt')
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding='utf-8')
print(ENTRY)
