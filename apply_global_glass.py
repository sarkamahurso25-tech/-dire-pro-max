import glob, os

glass_inject = """
<style id="dire-glass-global">
  :root {
    --dpm-glass: rgba(255, 255, 255, 0.62);
    --dpm-glass-strong: rgba(255, 255, 255, 0.78);
    --dpm-border: rgba(255, 255, 255, 0.65);
    --dpm-shadow: 0 22px 55px rgba(6, 44, 30, 0.15), inset 0 1px 0 rgba(255, 255, 255, 0.85);
    --dpm-ink: #0f241b;
  }

  body {
    min-height: 100vh !important;
    color: var(--dpm-ink) !important;
    background:
      radial-gradient(circle at 14% 16%, rgba(34, 197, 94, 0.28), transparent 42%),
      radial-gradient(circle at 86% 18%, rgba(14, 165, 233, 0.24), transparent 40%),
      radial-gradient(circle at 75% 86%, rgba(16, 185, 129, 0.25), transparent 45%),
      linear-gradient(135deg, #e7f6ee 0%, #dff1f7 52%, #edf8f1 100%) !important;
    background-attachment: fixed !important;
  }

  .top-header {
    background: linear-gradient(120deg, rgba(11, 93, 51, 0.88), rgba(22, 163, 74, 0.82)) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    border-bottom: 1px solid rgba(255, 255, 255, 0.35) !important;
    box-shadow: 0 8px 28px rgba(11, 93, 51, 0.16) !important;
  }

  .hero-box,
  .card,
  .card-custom,
  .card-box {
    background: var(--dpm-glass) !important;
    color: var(--dpm-ink) !important;
    backdrop-filter: blur(20px) saturate(150%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(150%) !important;
    border: 1px solid var(--dpm-border) !important;
    border-radius: 22px !important;
    box-shadow: var(--dpm-shadow) !important;
  }

  .btn,
  .btn-start,
  button[type="submit"] {
    position: relative;
    overflow: hidden;
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.24s cubic-bezier(0.22, 1, 0.36, 1),
                filter 0.2s ease !important;
    will-change: transform;
  }

  .btn::after,
  .btn-start::after,
  button[type="submit"]::after {
    content: "";
    position: absolute;
    top: 0;
    left: -120%;
    width: 70%;
    height: 100%;
    background: linear-gradient(
      120deg,
      transparent,
      rgba(255, 255, 255, 0.38),
      transparent
    );
    transform: skewX(-20deg);
    transition: left 0.55s ease;
    pointer-events: none;
  }

  .btn:hover,
  .btn-start:hover,
  button[type="submit"]:hover {
    transform: translateY(-2.5px) scale(1.015) !important;
    box-shadow: 0 14px 28px rgba(15, 118, 62, 0.24) !important;
  }

  .btn:hover::after,
  .btn-start:hover::after,
  button[type="submit"]:hover::after {
    left: 140%;
  }

  .btn:active,
  .btn-start:active,
  button[type="submit"]:active {
    transform: translateY(0) scale(0.98) !important;
  }

  .btn-start {
    background: linear-gradient(135deg, #16a34a, #0f763e) !important;
    color: #ffffff !important;
    border: 1px solid rgba(255, 255, 255, 0.45) !important;
    box-shadow: 0 12px 26px rgba(15, 118, 62, 0.28) !important;
  }
</style>
"""

count = 0
for path in glob.glob(r"DIRE_PRO_MAX\templates\*.html"):
    txt = open(path, encoding="utf-8").read()
    if '<style id="dire-glass-global">' in txt:
        start = txt.find('<style id="dire-glass-global">')
        end = txt.find("</style>", start)
        if end != -1:
            txt = txt[:start] + glass_inject.strip() + txt[end + len("</style>"):]
    elif "</head>" in txt:
        txt = txt.replace("</head>", glass_inject.strip() + "\n</head>", 1)
    else:
        txt = glass_inject.strip() + "\n" + txt
    open(path, "w", encoding="utf-8").write(txt)
    count += 1
    print("GLASS_APPLIED:", os.path.basename(path))

print("TOTAL_TEMPLATES_UPDATED:", count)
