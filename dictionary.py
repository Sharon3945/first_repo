artist = {
    "name": "JOV VOCALS",
    "genre": "Afro-soul",
    "songs": 5
}
print(artist["name"])   # JOV VOCALS
print(artist["genre"])  # Afro-soul
print(artist["songs"])  # 5

#keys are usually strings and are used to access the values in a dictionary
#values can de text,numbers,lists,tuples or even other dictionaries or booleans
#uses a colon(:) to separate keys and values

student = {
    "name": "sharon",
    "age": 20,
    "is_learning_python": True
}

print(student["name"])  # sharon
print(student["age"])   # 20
print(student["is_learning_python"])  # True

#print(student["city"])  # This will raise a KeyError since "city" is not a key in the dictionary
print(student.get("city", "Unknown")) 
# This will print "Unknown" since "city" is not a key in the dictionary


student["age"] = 21  # Update the age
print(student["age"])  # 21

student["city"] = "Nairobi"  # Add a new key-value pair
print(student["city"])  # Nairobi

del student["is_learning_python"]  # Remove the key-value pair
print(student)  # {'name': 'sharon', 'age': 21, '



print(student.keys())      # all the labels
print(student.values())    # all the values
print(student.items())     # both keys and values together
print(len(student))        # how many key-value pairs