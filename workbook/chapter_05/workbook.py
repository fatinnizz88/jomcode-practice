# example 1: A list of titles
titles = ["Hello", "Learning"]
titles.append("Launch") #to add a new item to the list
titles.insert(1, "Python") #to insert a new item at a specific index
# titles.remove("Learning") #to remove an item from the list
titles.sort() #to sort the list in ascending order
titles.extend(["World", "Programming"]) #to add multiple items to the list
print(titles)
print(titles[-1]) # -1 to show last item in the list
print(len(titles))

# example 2: A post dictionary
# post = {"id": "p1", "title": "Hello"} #a dictionary is a collection of key-value pairs
# post["title"] = "Updated" #assigning a new value to an existing key
# print("title:", post["title"])
# print("image path:", post.get("image_path"))
# print("title" in post) #a boolean expression to check if a key exists in the dictionary

# example 3: Tuples and unique authors
# dimensions = (640, 480) #tuples are immutable sequences, often used to represent fixed collections of items
# width, height = dimensions #unpacking a tuple into separate variables
# authors = {"Ada", "Lin", "Ada"} #sets are unordered collections of unique items, useful for storing distinct values
# print(width, height)
# print(sorted(authors)) #using sorted() to display the unique authors in a sorted order