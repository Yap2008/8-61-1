origin = " Hello Git! "
strip = origin.strip()
lower = origin.lower()
replace = origin.replace(' ', '_')
print(f"origin  = {origin}, id ={id(origin)}")
print(f"strip   = {strip},   id ={id(strip)}")
print(f"lower   = {lower}, id ={id(lower)}")
print(f"replace = {replace}, id ={id(replace)}")
