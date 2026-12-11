import os, sys
from werkzeug.security import generate_password_hash

sys.path.insert(0, os.path.abspath("DIRE_PRO_MAX"))
import app as m

with m.app.app_context():
    m.db.create_all()
    admin_phone = "+251912345678"
    admin_pass = os.environ.get("ADMIN_INIT_PASS", "Admin@2026#Dire")
    u = m.User.query.filter_by(phone=admin_phone).first()
    if not u:
        u = m.User(full_name="Dire Pro Max Admin", phone=admin_phone, role="admin")
        m.db.session.add(u)
    u.role = "admin"
    u.password_hash = generate_password_hash(admin_pass)
    m.db.session.commit()
    print("ADMIN_READY:", u.phone, "ROLE:", u.role, "PASS:", admin_pass)
