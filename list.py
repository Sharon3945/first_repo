songs = ["Song 1", "Song 2", "Song 3"]
print(songs[0])
print(songs[1])
print(songs[2])
#[]thet are used to create a list
#counting starts from 0
#the last item in the list can be accessed using -1
print(songs[-1])




artists = ["Mary ", "Peter", "Sareh", "John"]

print("My artists:", artists)
print("First:", artists[0])
print("Last:", artists[-1])
print("Total:", len(artists))


#len is used to determine the number of items in a list
artists.append("David")
#.append is used to add an item to the end of a list
artists.remove("Peter")
#.remove is used to remove an item from a list

print("Updated list:", artists)



# Create a shopping list
shopping = ["bread", "milk", "eggs"]

# Show the whole list
print("My shopping list:", shopping)

# Check how many items
print("Total items:", len(shopping))

# Access the first and last items
print("First item:", shopping[0])
print("Last item:", shopping[-1])

# Add a new item to the end
shopping.append("sugar")
print("After adding sugar:", shopping)

# Add another item
shopping.append("rice")
print("After adding rice:", shopping)

# Remove an item by name
shopping.remove("milk")
print("After removing milk:", shopping)

# Change the first item by index
shopping[2] = "brown bread"
print("After changing first item:", shopping)

# Check the total again
print("Updated total items:", len(shopping))


# create alist of colours , use append to add more colours, remove to remove a colour and change a colour using index