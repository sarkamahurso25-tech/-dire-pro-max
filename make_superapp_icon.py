import os, json

static_img = r"DIRE_PRO_MAX\static\img"
os.makedirs(static_img, exist_ok=True)

svg_icon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b5d33"/>
      <stop offset="55%" stop-color="#16a34a"/>
      <stop offset="100%" stop-color="#76bc21"/>
    </linearGradient>
    <linearGradient id="shineGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.0"/>
    </linearGradient>
  </defs>
  <rect x="24" y="24" width="464" height="464" rx="112" fill="url(#bgGrad)"/>
  <rect x="24" y="24" width="464" height="230" rx="112" fill="url(#shineGrad)"/>
  <circle cx="256" cy="236" r="118" fill="rgba(255,255,255,0.16)" stroke="rgba(255,255,255,0.55)" stroke-width="6"/>
  <path d="M186 286 L256 156 L326 286 Z" fill="none" stroke="#ffffff" stroke-width="24" stroke-linejoin="round"/>
  <circle cx="256" cy="244" r="22" fill="#fde047"/>
  <text x="256" y="408" text-anchor="middle" fill="#ffffff" font-family="Arial, sans-serif" font-weight="800" font-size="56" letter-spacing="2">DIRE PRO</text>
</svg>
"""

svg_path = os.path.join(static_img, "dire_pro_max_icon.svg")
open(svg_path, "w", encoding="utf-8").write(svg_icon.strip())

png_path = os.path.join(static_img, "dire_pro_max_icon.png")
rendered_png = False
try:
    from PIL import Image, ImageDraw, ImageFont
    size = 1024
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Rounded square card with green gradient steps
    pad = 48
    w = size - pad * 2
    for y in range(pad, size - pad):
        t = (y - pad) / max(1, w)
        r = int(11 + (118 - 11) * t)
        g = int(93 + (188 - 93) * t)
        b = int(51 + (33 - 51) * t)
        draw.line([(pad, y), (size - pad, y)], fill=(r, g, b, 255))

    # Mask to rounded rectangle
    mask = Image.new("L", (size, size), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle([pad, pad, size - pad, size - pad], radius=220, fill=255)
    img.putalpha(mask)

    draw = ImageDraw.Draw(img)
    cx, cy = 512, 465
    draw.ellipse([cx - 225, cy - 225, cx + 225, cy + 225], fill=(255, 255, 255, 42), outline=(255, 255, 255, 165), width=12)
    draw.polygon([(cx, cy - 135), (cx - 135, cy + 105), (cx + 135, cy + 105)], outline=(255, 255, 255, 255), width=42)
    draw.ellipse([cx - 42, cy + 15, cx + 42, cy + 125], fill=(253, 224, 71, 255))

    font_lg = ImageFont.load_default(size=108)
    font_sm = ImageFont.load_default(size=44)
    draw.text((512, 785), "DIRE PRO MAX", fill=(255, 255, 255, 255), font=font_lg, anchor="mm")
    draw.text((512, 855), "SUPER MINI-APP", fill=(236, 253, 245, 235), font=font_sm, anchor="mm")

    img.save(png_path, "PNG")
    rendered_png = True
except Exception as e:
    print("PIL_FALLBACK_NOTE:", e)

manifest = {
    "name": "DIRE PRO MAX",
    "short_name": "DIRE PRO MAX",
    "description": "Lowest Unique Confirmed Bid Auction Mini-App on Telebirr SuperApp",
    "start_url": "/miniapp",
    "display": "standalone",
    "background_color": "#ffffff",
    "theme_color": "#76bc21",
    "icons": [
        {
            "src": "/static/img/dire_pro_max_icon.svg",
            "sizes": "any",
            "type": "image/svg+xml",
            "purpose": "any"
        }
    ]
}
if rendered_png:
    manifest["icons"].insert(0, {
        "src": "/static/img/dire_pro_max_icon.png",
        "sizes": "1024x1024",
        "type": "image/png",
        "purpose": "any"
    })

manifest_path = os.path.join(r"DIRE_PRO_MAX\static", "telebirr-miniapp.json")
open(manifest_path, "w", encoding="utf-8").write(json.dumps(manifest, indent=2))
print("ICON_CREATED_SVG:", os.path.exists(svg_path), "PNG:", rendered_png, "MANIFEST:", os.path.exists(manifest_path))
