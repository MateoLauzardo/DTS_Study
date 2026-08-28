# A data structure in computer programming that stores a collection of items or values under a single variable name
# Core operations: insertion, retrieval, deletion, existence check.
# Arrays are used for storing multiple values in a single variable, allowing for efficient access and manipulation of data. 

#SECTION EXAMPLE USAGE:
cars = ["Toyota", "Honda", "Ford", "Chevrolet"]

# access an element 
print(cars[0]) #output: Toyota

# modify an element
cars[0] = "Nissan"

# add an element to the end
cars.append("BMW")

# remove an element
cars.remove("Ford")

# iterate through the array
for car in cars:
    print(car)  # Output: Nissan, Honda, Chevrolet, BMW
    
    
    
    
    
# ----------------------------------

#!SECTION CODING QUESTION (Longest common prefix)

def longest_common_prefix(strs: list[str]) -> str:
    
    if not strs:
        return ""
    
    # grabs the whole word
    prefix = strs[0]
    
    for string in strs[1:]:
        # while the current string does not start with the prefix
        while not string.startswith(prefix):
            # shorten the prefix by removing the last character
            prefix = prefix[:-1]
            
            if not prefix:
                return ""
    
    return prefix




