p = r"DIRE_PRO_MAX\app.py"
txt = open(p, encoding="utf-8").read()
target = 'raise ValueError("Cloudinary configuration is missing on server.")'
idx = txt.find(target)
assert idx != -1, "target not found"
block_start = txt.rfind("cloud_name = os.getenv", 0, idx)
block_end = txt.find('image_filename = result["secure_url"]', idx)
assert block_start != -1 and block_end != -1, "bounds not found"
block_end += len('image_filename = result["secure_url"]')
ind = " " * (block_start - txt.rfind("\n", 0, block_start) - 1)
new_code = f"""{ind}cloud_name = os.getenv("CLOUDINARY_CLOUD_NAME")
{ind}api_key = os.getenv("CLOUDINARY_API_KEY")
{ind}api_secret = os.getenv("CLOUDINARY_API_SECRET")
{ind}if all((cloud_name, api_key, api_secret)):
{ind}    cloudinary.config(cloud_name=cloud_name, api_key=api_key, api_secret=api_secret, secure=True)
{ind}    result = cloudinary_upload(uploaded, folder="dire-pro-max/products", resource_type="image")
{ind}    image_filename = result["secure_url"]
{ind}else:
{ind}    local_dir = os.path.join(app.config["UPLOAD_FOLDER"], "products")
{ind}    os.makedirs(local_dir, exist_ok=True)
{ind}    safe_name = secrets.token_hex(8) + "_" + secure_filename(uploaded.filename or "product.jpg")
{ind}    uploaded.save(os.path.join(local_dir, safe_name))
{ind}    image_filename = "/static/uploads/products/" + safe_name"""
new_txt = txt[:block_start] + new_code + txt[block_end:]
compile(new_txt, p, "exec")
open(p, "w", encoding="utf-8").write(new_txt)
print("FIXED_CLOUDINARY_OK")
