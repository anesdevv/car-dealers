import os

brands = [
    ("dacia", "Dacia"),
    ("mercedes", "Mercedes"),
    ("fiat", "FIAT"),
    ("renault", "Renault"),
    ("kia", "KIA"),
    ("suzuki", "Suzuki"),
    ("peugeot", "Peugeot"),
    ("hyundai", "Hyundai")
]

svg_template = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="100%" height="100%">
    <rect width="400" height="300" fill="#2d2d2d" rx="20" />
    <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" fill="#ffffff" font-family="system-ui, -apple-system, sans-serif" font-size="48" font-weight="bold">{brand_name}</text>
</svg>"""

out_dir = r"C:\Users\Admin\Documents\Antigravity\Car dealers\docs\logos"
os.makedirs(out_dir, exist_ok=True)

for file_name, brand_name in brands:
    path = os.path.join(out_dir, f"{file_name}.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg_template.format(brand_name=brand_name))

print("Created SVGs.")
