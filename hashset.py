# A hashset is a data structure that stores unique elements. Meaning only one instance of each element can exist 
# Core operations: add, remove, contains, size 
# hashsets are used for managuing unique data and for fast lookups.

#SECTION - EXAMPLE USAGE:

hashset = set() # create a hashset

hashset.add(1) # adding
hashset.add(2) # adding
hashset.add(3) # adding


if 1 in hashset: # checking if an element exists
    print("1 exists in the hashset")  # Output: 1 exists in the hashset
else:
    hashset.add(1) # adding if it does not exist


hashset.remove(2) # removing -> you remove based on the value, not the index


if 2 in hashset: # checking if an element exists
    print("2 exists in the hashset")


#NOTE - returns a boolean value 
hashset_contains = 3 in hashset # checking if an element exists

if hashset_contains:
    print("3 exists in the hashset")  # Output: 3 exists in the hashset
    
else:
    print("3 does not exist in the hashset")
    

if len(hashset) == 0: # checking if the hashset is empty
    print("Hashset is empty")




# ----------------------------------

#!SECTION CODING QUESTION (Contains Duplicate)

def contains_duplicate(nums):
    
    hashset = set()
    
    for num in nums:
        if num in hashset:
            return True 
        else:
            hashset.add(num)
    return False


print(contains_duplicate([1, 2, 3, 4, 5]))  # Output: False
print(contains_duplicate([1, 2, 3, 4, 5, 1]))  # Output: True