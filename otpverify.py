import random
name=input("enter your name: ")
otp=random.randint(1000,9999)
print("hello",name)
print("your otp is",otp)
verify=int(input("enter otp:"))
if verify==otp:
   print("otp verified ✅")
else:
   print("otp is not verified❌")
