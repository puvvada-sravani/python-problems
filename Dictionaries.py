patient={"name":"Ram","age":20,"disesase":"corona"}
print(patient)
print(type(patient))
#Accessing values
print(patient["name"])
print(patient["disesase"])
#Adding
patient["address"]="ongole"
print(patient)
#Remove values
patient.pop("age")
print(patient)
patient.pop("address")
print(patient)
#Updating
patient["moble"]=9899
print(patient)
#Remove all elements
patient.clear()
print(patient)
