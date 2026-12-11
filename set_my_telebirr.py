my_num = "+251912345678"  # Lakkoofsa bilbila kee asitti galchi

p = r"DIRE_PRO_MAX\app.py"
txt = open(p, encoding="utf-8").read()
old = 'defaults = ["+251912997717", "+251914995880"]'
new = f'defaults = ["{my_num}"]'
assert old in txt, "defaults not found"
txt = txt.replace(old, new, 1)
compile(txt, p, "exec")
open(p, "w", encoding="utf-8").write(txt)
print("UPDATED_DEFAULT_NUMBER:", my_num)
