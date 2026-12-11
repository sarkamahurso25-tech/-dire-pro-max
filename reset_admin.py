import os, sys
sys.path.insert(0, os.path.abspath("DIRE_PRO_MAX"))
sys.path.insert(0, os.getcwd())

import app as m
from werkzeug.security import generate_password_hash

with m.app.app_context():
    print("DB_URI:", m.app.config.get("SQLALCHEMY_DATABASE_URI"))
    u = m.User.query.filter_by(phone="0915035844").first()
    h = generate_password_hash("123456")
    if u:
        u.password_hash = h
        u.role = "admin"
        if hasattr(u, "full_name") and not u.full_name:
            u.full_name = "Dire Admin"
    else:
        u = m.User(full_name="Dire Admin", phone="0915035844", password_hash=h, role="admin")
        m.db.session.add(u)
    m.db.session.commit()

client = m.app.test_client()
resp = client.post("/admin/login", data={"phone": "0915035844", "password": "123456"}, follow_redirects=False)
print("LOGIN_TEST_STATUS:", resp.status_code, "LOCATION:", resp.headers.get("Location"))
