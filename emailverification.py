#email verification
email=input("Enter your email\n")
if "@" in email and email.endswith(".com"):
    print("valid email") 
else:
    print("Invalid email")