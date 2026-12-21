n1 = 10
n2 = n1
print(f"n1 = {n1}, id = {id(n1)}")
print(f"n2 = {n2}, id = {id(n2)}")
n1 = n1 +5
print(f"n1 = {n1}, id = {id(n1)}")
print(f"n2 = {n2}, id = {id(n2)}")

s1="Hello World!"
s2=s1
print(f"s1 = {s1}, id = {id(s1)}")
print(f"s2 = {s2}, id = {id(s2)}")
s1= s1 + " Hello Git!"
print(f"s1 = {s1}, id = {id(s1)}")
print(f"s2 = {s2}, id = {id(s2)}")
