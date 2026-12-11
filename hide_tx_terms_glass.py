import re

p = r"DIRE_PRO_MAX\templates\detail.html"
txt = open(p, encoding="utf-8").read()

# 1. Replace <style> block with modern glassmorphism styling
start_tag = "<style>"
end_tag = "</style>"
s_idx = txt.find(start_tag)
e_idx = txt.find(end_tag)
assert s_idx != -1 and e_idx != -1, "<style> block not found"

glass_css = """<style>
        :root {
            --glass-card: rgba(255, 255, 255, 0.66);
            --glass-input: rgba(255, 255, 255, 0.80);
            --glass-border: rgba(255, 255, 255, 0.62);
            --glass-shadow: 0 22px 54px rgba(6, 44, 30, 0.16), inset 0 1px 0 rgba(255, 255, 255, 0.85);
            --emerald-deep: #0b5d33;
            --emerald-glow: #16a34a;
            --text-dark: #0f241b;
        }

        * { box-sizing: border-box; }

        body {
            min-height: 100vh;
            margin: 0;
            color: var(--text-dark);
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background:
                radial-gradient(circle at 12% 18%, rgba(34, 197, 94, 0.28), transparent 42%),
                radial-gradient(circle at 88% 14%, rgba(14, 165, 233, 0.24), transparent 40%),
                radial-gradient(circle at 78% 85%, rgba(16, 185, 129, 0.26), transparent 45%),
                linear-gradient(135deg, #e7f6ee 0%, #dff1f7 52%, #edf8f1 100%);
            background-attachment: fixed;
            position: relative;
            overflow-x: hidden;
        }

        body::before,
        body::after {
            content: "";
            position: fixed;
            border-radius: 50%;
            filter: blur(70px);
            z-index: 0;
            pointer-events: none;
        }

        body::before {
            width: 340px;
            height: 340px;
            top: -80px;
            left: -80px;
            background: rgba(15, 118, 62, 0.22);
        }

        body::after {
            width: 380px;
            height: 380px;
            bottom: -100px;
            right: -90px;
            background: rgba(2, 132, 199, 0.18);
        }

        .top-header {
            position: relative;
            z-index: 2;
            background: linear-gradient(120deg, rgba(11, 93, 51, 0.88), rgba(22, 163, 74, 0.82));
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-bottom: 1px solid rgba(255, 255, 255, 0.35);
            color: #ffffff;
            padding: 18px 20px;
            text-align: center;
            font-size: 23px;
            font-weight: 700;
            letter-spacing: 0.8px;
            box-shadow: 0 8px 30px rgba(11, 93, 51, 0.18);
        }

        .container.my-4 {
            position: relative;
            z-index: 2;
            max-width: 1080px;
        }

        .btn-secondary,
        .btn-secondary.mb-3 {
            background: rgba(255, 255, 255, 0.65) !important;
            color: var(--text-dark) !important;
            border: 1px solid var(--glass-border) !important;
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-radius: 12px;
            font-weight: 600;
            padding: 8px 16px;
            box-shadow: 0 6px 18px rgba(15, 36, 27, 0.08);
            transition: all 0.22s ease;
        }

        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.9) !important;
            transform: translateY(-1px);
        }

        .card-custom {
            background: var(--glass-card);
            backdrop-filter: blur(20px) saturate(150%);
            -webkit-backdrop-filter: blur(20px) saturate(150%);
            border: 1px solid var(--glass-border);
            border-radius: 22px;
            padding: 26px;
            box-shadow: var(--glass-shadow);
            margin-top: 12px;
            transition: transform 0.25s ease, box-shadow 0.25s ease;
        }

        .item-img {
            width: 100%;
            height: 290px;
            object-fit: cover;
            border-radius: 16px;
            margin-bottom: 20px;
            border: 1px solid rgba(255, 255, 255, 0.7);
            box-shadow: 0 12px 28px rgba(15, 36, 27, 0.14);
            cursor: zoom-in;
            transition: transform 0.28s ease;
        }

        .item-img:hover {
            transform: scale(1.012);
        }

        .form-control {
            background: var(--glass-input);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(15, 118, 62, 0.18);
            border-radius: 12px;
            padding: 11px 14px;
            color: var(--text-dark);
            font-weight: 500;
            box-shadow: inset 0 1px 2px rgba(255, 255, 255, 0.7);
            transition: all 0.2s ease;
        }

        .form-control:focus {
            background: rgba(255, 255, 255, 0.95);
            border-color: var(--emerald-glow);
            box-shadow: 0 0 0 4px rgba(22, 163, 74, 0.16);
        }

        .btn-success {
            background: linear-gradient(135deg, #0f763e, #16a34a) !important;
            border: 1px solid rgba(255, 255, 255, 0.35) !important;
            border-radius: 14px !important;
            padding: 12px 18px !important;
            font-size: 16px;
            letter-spacing: 0.3px;
            box-shadow: 0 12px 26px rgba(15, 118, 62, 0.28);
            transition: all 0.22s ease;
        }

        .btn-success:hover {
            transform: translateY(-2px);
            box-shadow: 0 16px 32px rgba(15, 118, 62, 0.36);
        }

        hr {
            border-color: rgba(15, 36, 27, 0.12);
        }

        .telebirr-box {
            background: rgba(239, 246, 255, 0.65);
            backdrop-filter: blur(12px);
            border: 1.5px dashed rgba(15, 118, 62, 0.45);
            border-radius: 14px;
            padding: 15px;
            margin-bottom: 20px;
        }

        .image-preview[hidden] { display: none !important; }
        .image-preview {
            position: fixed; inset: 0; z-index: 99999;
            background: rgba(6, 18, 14, 0.88);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            display: flex; flex-direction: column;
            align-items: center; justify-content: center;
            padding: 16px; gap: 16px;
        }
        .image-preview img {
            display: block; max-width: 96vw; max-height: 78vh;
            width: auto; height: auto; object-fit: contain;
            border-radius: 14px;
            border: 1px solid rgba(255, 255, 255, 0.25);
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
        }
        .image-preview-actions {
            display: flex; gap: 14px; justify-content: center;
        }
        .image-preview-actions a,
        .image-preview-actions button {
            min-width: 115px; padding: 11px 22px;
            border: 0; border-radius: 11px;
            font-size: 16px; font-weight: bold;
            text-decoration: none; text-align: center;
            cursor: pointer;
        }
        .image-preview-save { background: #16a34a; color: white; }
        .image-preview-back { background: rgba(255, 255, 255, 0.9); color: #111; }
    </style>"""

txt = txt[:s_idx] + glass_css + txt[e_idx + len(end_tag):]

# 2. Hide bidder_name, user_phone, tx_id, terms_accepted, and telebirr-box
txt = re.sub(
    r'<div class="mb-3"[^>]*>\s*<label[^>]*>\s*Your Full Name\s*</label>\s*<input[^>]*name="bidder_name"[^>]*>',
    r'<div class="mb-3" style="display:none;">\n                            <label class="form-label fw-bold">Your Full Name</label>\n                            <input type="text" name="bidder_name" class="form-control" value="Bidder">',
    txt,
    flags=re.S,
)

txt = re.sub(
    r'<div class="mb-3"[^>]*>\s*<label[^>]*>\s*Your Phone Number\s*</label>\s*<input[^>]*name="user_phone"[^>]*>',
    r'<div class="mb-3" style="display:none;">\n                            <label class="form-label fw-bold">Your Phone Number</label>\n                            <input type="text" name="user_phone" class="form-control" value="+251900000000">',
    txt,
    flags=re.S,
)

txt = re.sub(
    r'<div class="mb-4"[^>]*>\s*<label[^>]*>\s*Telebirr Transaction ID\s*</label>\s*<input[^>]*name="tx_id"[^>]*>\s*</div>',
    r'<div class="mb-4" style="display:none;">\n                            <label class="form-label fw-bold">Telebirr Transaction ID</label>\n                            <input type="text" name="tx_id" class="form-control" value="TBX_DIRECT">\n                        </div>',
    txt,
    flags=re.S,
)

txt = re.sub(
    r'<div class="form-check mb-3 mt-3"[^>]*>\s*<input[^>]*id="terms_accepted"[^>]*>.*?</div>',
    r'<div class="form-check mb-3 mt-3" style="display:none;">\n                            <input class="form-check-input" type="checkbox" id="terms_accepted" name="terms_accepted" value="yes" checked>\n                            <label class="form-check-label" for="terms_accepted">Terms accepted</label>\n                        </div>',
    txt,
    flags=re.S,
)

txt = txt.replace('<div class="telebirr-box">', '<div class="telebirr-box" style="display:none;">')
txt = txt.replace("\n                                    required\n", "\n")

open(p, "w", encoding="utf-8").write(txt)
print("DETAIL_TX_TERMS_AND_GLASS_HIDDEN_OK")
