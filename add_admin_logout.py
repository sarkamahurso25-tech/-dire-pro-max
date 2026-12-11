p = r"DIRE_PRO_MAX\app.py"
txt = open(p, encoding="utf-8").read()

if "def admin_logout(" not in txt:
    anchor = '@app.route("/admin", methods=["GET", "POST"])'
    assert anchor in txt, "admin_dashboard anchor not found"
    logout_route = """@app.route("/admin/logout")
@login_required
def admin_logout():
    logout_user()
    flash("Ba'uun milkaa'eera.", "info")
    return redirect(url_for("admin_login"))


"""
    txt = txt.replace(anchor, logout_route + anchor, 1)

compile(txt, p, "exec")
open(p, "w", encoding="utf-8").write(txt)
print("ADDED_ADMIN_LOGOUT_OK")
