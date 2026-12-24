#lists
my_list = [10, 20, 30, 40]
print(my_list[0])
print(my_list[-1])
print(my_list[0:3])

my_list.append(50)                  #these are some of the methods used in lists
my_list.remove(50)
my_list.pop(1)
my_list.insert(1, 20)
my_list.index(30)
print(my_list)


#tuples
my_tuple = (15, 25, 35, 45)
print(my_tuple[2])
print(my_tuple[0:2])
print(my_tuple[:-1])

my_tuple.count(25)                  #these are the only methods for tuples
my_tuple.index(45)


#sets
my_set = {1, 2, 3, 4}

my_set.add(5)
# my_set.remove(6)           #raises a KeyError since 6 isn't present in the given set
my_set.discard(6)         #doesn't raise any error even if 6 isn't present
my_set.pop()              #removes a random element from the set


#dictionaries
my_dict = {"name": "Darshan",
           "age": 18,
           "target": "AI Engineer",
           "grade": 9.6}
print(my_dict["name"])
my_dict["course"] = "AIML"
print(my_dict)

my_dict.get("name")
my_dict.keys()                  #list of all keys in the dictionary
my_dict.values()                #list of all values in the dictionary
my_dict.items()                 #list fo all key-value pairs in the dictionary
del my_dict["target"]           #deletes a specific key-value pair from the given dictionary
my_dict.popitem()               #removes the last key-value pair


#functions
def my_func():                                          #function definition
    print("This is my first Function towards git")      #statements inside the function
my_func()                                               #calling function

def school(name, grade):                        #name and grade are parameters
    print(f"My name is {name} and I am studying in {grade}th grade.")  # print statements
    print("I am learning Python with the help of AI")
school("Darshan", 12)                           #passed arguments while calling