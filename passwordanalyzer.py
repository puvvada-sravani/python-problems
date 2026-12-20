password=input("create your secret pasword: ").strip()
print("\n PASSWORD ANALYZER")
print("Uppercase:",password.upper())
print("Lowercase:",password.lower())
print("Number ofa: ",password.count("a"))
print("Password length:",len(password))
if password.startswith("admin"):
    print("Warning:Don't start with admin")
if password.endswith("123"):
    print("Warning:Avoid predictable endings")
if "@" in password:
    print("Special character detected")
#password strength checker
print("🗝️\n password strength")
if len(password)>=8 and "@" in password:
    print("Strong password")
elif len(password)>=6:
    print("Medium password")
else:
    print("Weak password⚠️")