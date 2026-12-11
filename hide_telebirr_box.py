p = r"DIRE_PRO_MAX\templates\detail.html"
txt = open(p, encoding="utf-8").read()
old = '<div class="telebirr-box">'
new = '<div class="telebirr-box" style="display:none;">'
assert old in txt, "telebirr-box not found"
txt = txt.replace(old, new, 1)
txt = txt.replace("\n                                    required\n", "\n")
open(p, "w", encoding="utf-8").write(txt)
print("HIDDEN_TELEBIRR_BOX_OK")
