# Python dictionary
person = {
    "firstname" :"Tourist",
    "lastname" : "frost",
    "age" : 66,
    "favouritecolors" : ["black", "blue", "grey"],
    "ismarried" : False

    }
print(person) 
# methods in dictionaries
print(person.get("firstname"))
print(person.get("age"))

# deleting values from a dictionary
print(person.pop("firstname"))

# chande a value 
person["ismarried"]= True
print(person)
