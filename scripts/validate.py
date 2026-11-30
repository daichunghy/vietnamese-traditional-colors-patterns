import json, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tokens = json.load(open(os.path.join(root, "tokens/tokens.json")))["group"]
errors = []
for slug, colors in tokens.items():
    if not os.path.exists(os.path.join(root, f"groups/{slug}.md")): errors.append(f"missing groups/{slug}.md")
    if not os.path.exists(os.path.join(root, f"assets/palettes/{slug}.png")): errors.append(f"missing palette {slug}")
css = open(os.path.join(root, "tokens/tokens.css")).read()
for slug, colors in tokens.items():
    for name in colors:
        if f"--{name}" not in css: errors.append(f"tokens.css missing {name}")
print(f"groups in tokens: {len(tokens)}")
print("ERRORS:", errors if errors else "none")
sys.exit(1 if errors else 0)
