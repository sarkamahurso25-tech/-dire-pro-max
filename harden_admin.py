import re

p = r"DIRE_PRO_MAX\app.py"
txt = open(p, encoding="utf-8").read()

guard_marker = "# --- ADMIN LOGIN SECURITY GUARD ---"
if guard_marker not in txt:
    target = '@app.route("/admin/login", methods=["GET", "POST"])\ndef admin_login():'
    assert target in txt, "admin_login route not found"

    security_block = """# --- ADMIN LOGIN SECURITY GUARD ---
_ADMIN_LOGIN_ATTEMPTS = {}
_MAX_ADMIN_FAILS = 5
_ADMIN_LOCK_SECONDS = 180

def _admin_client_key():
    fwd = (request.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
    return fwd or (request.remote_addr or "local")

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if current_user.is_authenticated and current_user.role == "admin":
        return redirect(url_for("admin_dashboard"))

    client_key = _admin_client_key()
    now_ts = datetime.utcnow().timestamp()
    state = _ADMIN_LOGIN_ATTEMPTS.get(client_key, {"fails": 0, "lock_until": 0.0})

    if request.method == "POST":
        if state["lock_until"] > now_ts:
            rem = int(state["lock_until"] - now_ts) + 1
            flash(f"Yaaliin baay'ateera. Sekondii {rem} booda irra deebi'i.", "danger")
            return render_template("admin_login.html"), 429

        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(phone=phone).first()

        if (
            user
            and user.role == "admin"
            and user.check_password(password)
        ):
            _ADMIN_LOGIN_ATTEMPTS.pop(client_key, None)
            login_user(user)
            return redirect(url_for("admin_dashboard"))

        state["fails"] = state.get("fails", 0) + 1
        if state["fails"] >= _MAX_ADMIN_FAILS:
            state["lock_until"] = now_ts + _ADMIN_LOCK_SECONDS
            state["fails"] = 0
            _ADMIN_LOGIN_ATTEMPTS[client_key] = state
            flash("Yaaliin dogoggoraa 5 guuteera. Daqiiqaa 3f cufameera.", "danger")
            return render_template("admin_login.html"), 429

        _ADMIN_LOGIN_ATTEMPTS[client_key] = state
        flash("Phone ykn password sirrii miti.", "danger")

    return render_template("admin_login.html")
"""

    pattern = re.compile(
        r'@app\.route\("/admin/login", methods=\["GET", "POST"\]\)\s*def admin_login\(\):.*?(?=\n@app\.route\("/admin",)',
        re.S,
    )
    assert pattern.search(txt), "admin_login body not matched"
    txt = pattern.sub(security_block.strip(), txt, count=1)
    compile(txt, p, "exec")
    open(p, "w", encoding="utf-8").write(txt)
    print("ADMIN_SECURITY_HARDENED_OK")
else:
    print("ADMIN_SECURITY_ALREADY_PRESENT")
