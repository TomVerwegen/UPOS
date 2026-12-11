"""Controleert of alle links tussen de Markdown-documenten van UPOS werken.

Kijkt alleen naar links binnen de repository (geen websites).
Links in sjablonen die pas in een echt project gaan werken, staan in IGNORE.
"""
import glob
import os
import re
import sys

# (bestand, link) die bewust pas werken nadat het sjabloon in een project is gezet.
IGNORE = {
    ("templates/PROJECT_README.md", "upos/UPOS_RULES.md"),
}

LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")

broken = []
for path in sorted(glob.glob("**/*.md", recursive=True)):
    folder = os.path.dirname(path)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if (path, target) in IGNORE:
            continue
        if not os.path.exists(os.path.normpath(os.path.join(folder, target))):
            broken.append(f"{path}: {target}")

if broken:
    print("Kapotte links gevonden:")
    for b in broken:
        print("  -", b)
    sys.exit(1)

print("Alle links werken.")
