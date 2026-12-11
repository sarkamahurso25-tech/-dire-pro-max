import os, zipfile

zip_name = "DIRE_PRO_MAX_Render_Ready.zip"
exclude_names = {
    zip_name,
    "inspect_admin_req.py",
    "ensure_admin.py",
    "debug_500.py",
    "fix_login_hash.py",
    "add_admin_logout.py",
    "sync_admin_0915.py",
    "make_superapp_icon.py",
    "update_miniapp_superapp.py",
    "fix_tx_id.py",
    "prep_render.py",
    "make_deploy_zip.py",
}
exclude_dirs = {"__pycache__", ".git", ".venv", "venv"}

with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for f in files:
            if f in exclude_names or f.endswith(".pyc"):
                continue
            full_path = os.path.join(root, f)
            rel_path = os.path.relpath(full_path, ".")
            zf.write(full_path, rel_path)

print("ZIP_READY:", os.path.abspath(zip_name), "BYTES:", os.path.getsize(zip_name))
