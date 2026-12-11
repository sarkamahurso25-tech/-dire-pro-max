import os

# Ensure Procfile and requirements.txt exist cleanly for Render
procfile_path = "Procfile"
open(procfile_path, "w", encoding="utf-8").write("web: gunicorn --chdir DIRE_PRO_MAX app:app --workers 2 --threads 4 --timeout 120\n")

req_path = "requirements.txt"
needed = ["Flask", "Flask-Login", "Flask-SQLAlchemy", "Werkzeug", "gunicorn", "psycopg2-binary", "Pillow"]
existing = []
if os.path.exists(req_path):
    existing = [line.strip() for line in open(req_path, encoding="utf-8").read().splitlines() if line.strip()]

lower_existing = {x.split("==")[0].split(">=")[0].split("<")[0].strip().lower() for x in existing}
for pkg in needed:
    if pkg.lower() not in lower_existing:
        existing.append(pkg)

open(req_path, "w", encoding="utf-8").write("\n".join(existing) + "\n")
print("RENDER_FILES_READY:", os.path.exists(procfile_path), os.path.exists(req_path))
