import random
name1=input("Enter your name:")
name2=input("Enter your friend name:")
friends=random.randint(0,100)
print("\n🤝 friendship calculator")
print(name1,"+",name2)
print("Friendshi percentage: ",friends)
if friends>=100:
   print("Best friends forever🫂")
elif friends>=60:
   print("Good friends🧑‍🤝‍🧑")
elif friends>=30:
   print("Friendship move on")
else:
   print("Friendship starts👥")

