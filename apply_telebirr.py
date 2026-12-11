# 1. Update default Telebirr number in DIRE_PRO_MAX\app.py
app_path = r"DIRE_PRO_MAX\app.py"
app_txt = open(app_path, encoding="utf-8").read()
old_def = 'defaults = ["+251912997717", "+251914995880"]'
new_def = 'defaults = ["+251912345678"]'
assert old_def in app_txt, "defaults list not found"
app_txt = app_txt.replace(old_def, new_def, 1)
compile(app_txt, app_path, "exec")
open(app_path, "w", encoding="utf-8").write(app_txt)
print("APP_PY_UPDATED")

# 2. Hide .telebirr-box in detail.html while keeping first radio checked
tpl_path = r"DIRE_PRO_MAX\templates\detail.html"
tpl_txt = open(tpl_path, encoding="utf-8").read()
old_box = '<div class="telebirr-box">'
new_box = '<div class="telebirr-box" style="display:none;">'
if old_box in tpl_txt:
    tpl_txt = tpl_txt.replace(old_box, new_box, 1)
tpl_txt = tpl_txt.replace("\n                                    required\n", "\n")
open(tpl_path, "w", encoding="utf-8").write(tpl_txt)
print("DETAIL_HTML_UPDATED")
