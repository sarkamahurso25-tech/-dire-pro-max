import os, sys, inspect
sys.path.insert(0, os.path.abspath("DIRE_PRO_MAX"))
sys.path.insert(0, os.getcwd())

os.environ["DATABASE_URL"] = "sqlite:///dire_test.db"
import app as m

print("=== 1. DB ENGINE URL ===")
with m.app.app_context():
    print("ENGINE:", m.db.engine.url)
    for u in m.User.query.all():
        print("USER:", u.id, repr(u.phone), repr(u.role), "HASH_PREFIX:", (u.password_hash or "")[:20])

print("\n=== 2. ADMIN LOGIN ROUTE CODE ===")
for rule in m.app.url_map.iter_rules():
    if "login" in rule.rule:
        fn = m.app.view_functions[rule.endpoint]
        print("RULE:", rule.rule, "ENDPOINT:", rule.endpoint)
        print(inspect.getsource(fn))
