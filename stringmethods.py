#1.lower()
name="SRAVANI"
print(name.lower())
#2.upper()
movie="masooda"
print(movie.upper())
#3.title()
cafe="latte label cafe"
print(cafe.title())
#4.strip()
word="chill"
rep=word.replace("ch","b")
print(rep)
#5.strip()
hotel="     palli chutney tiffins     "
print(hotel.strip())
#6.split()
tiffins="idly,dosa,vada,pongal"
print(tiffins.split())
print(type(tiffins))
print(type(tiffins.split()))
#7.join()
biryanis=["egg biryani","chicken biryani","paneer biryani"]
print(type(biryanis))
items=" ".join(biryanis)
print(items)
print(type(items))
#8.find()
village="marlapadu"
new=village.find("r")
print(new)
print(type(new))