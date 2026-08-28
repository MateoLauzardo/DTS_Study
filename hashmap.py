# A nativerly implemented as a dictionary, key value pairs. 
# Core operations: insertion, retrieval, deletion, existence check.
# Hashmaps are used for fast data retrieval based on unique keys, making them ideal for scenarios where quick lookups are essential.

#SECTION EXAMPLE USAGE:
hashmap = {}


# insert 
hashmap["Alice"] = "A"
hashmap["Bob"] = "B"
hashmap["Charlie"] = "C"


# retrieve
print(f"Alice's grade: {hashmap['Alice']}")  # Output: Alice's grade: A


# update value
hashmap['Alice'] = 'A+'
print(f"Alice's updated grade: {hashmap['Alice']}")  # Output: Alice's updated grade: A+


# check if key exists
if "Bob" in hashmap:
    print("Bob's grade exists in the hashmap.")  # Output: Bob's grade exists in the hashmap.o
    

# delete 
del hashmap["Charlie"]


# iterate through hashmap
for key, value in hashmap.items():
    print(f"{key}: {value}")  # Output: Alice: A+, Bob: B
    
    
# ----------------------------------

#!SECTION CODING QUESTION (Two Sum)
def two_sum(nums: list[int], target: int) -> list[int]:
    
    hashmap = {}
     
         
    for key, value in enumerate(nums):
        comp = target - value 
        
        if comp in hashmap:
            return [hashmap[comp], key]
        
        else:
            hashmap[value] = key
            
            
print(two_sum([2, 7, 11, 15], 9))  # Output: [0, 1]
        
    
    
    
