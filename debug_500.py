import os, sys, traceback
sys.path.insert(0, os.path.abspath("DIRE_PRO_MAX"))
import app as m

with m.app.app_context():
    c = m.app.test_client()
    for path in ["/", "/auctions", "/miniapp", "/admin/login", "/admin"]:
        try:
            r = c.get(path, follow_redirects=False)
            print(f"GET {path} -> {r.status_code} | Loc: {r.headers.get('Location')}")
        except Exception:
            print(f"GET {path} -> EXCEPTION:")
            traceback.print_exc()

    try:
        r_post = c.post("/admin/login", data={"phone": "+251912345678", "password": os.environ.get("ADMIN_INIT_PASS", "Admin@2026#Dire")}, follow_redirects=True)
        print(f"POST /admin/login -> {r_post.status_code}")
        if r_post.status_code >= 500:
            print(r_post.get_data(as_text=True)[:1500])
    except Exception:
        print("POST /admin/login -> EXCEPTION:")
        traceback.print_exc()
