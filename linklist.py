# A link list is a recursive data structure that consists of a sequence of elements, where each element points to the next one in the sequence. 
# Core operations: add, remove, contains, size
# It is used to manage ordered data and for efficient insertions and deletions. 
# NOTE: ^^ sounds similar to queue but this allows for more flexibility in terms of adding and removing elements from any position in the list, not just the front or bac in GOOD time notation

#NOTE: Links - https://www.techinterviewhandbook.org/algorithms/linked-list/


#SECTION - EXAMPLE USAGE: (new way)
class Node:
    def __init__(self, value, next=None):
        self.value = value 
        self.next = next 
        
    

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0
        
    
    def add(self, value):
        new_node = Node(value) # create a new node with the given value
        
        if self.head is None: # if the list is empty, set the new node as the head
            self.head = new_node
        else:
            current = self.head
            while current.next: # traverse to the end of the list
                current = current.next
            current.next = new_node # link the new node to the end of the list

        self.size += 1
        
        
    def display(self):
        current = self.head
        
        while current is not None:
            print(current.value, end=" -> ")
            current = current.next

        print()
            
            
linked_list = LinkedList()


linked_list.add(1)
linked_list.add(2)
linked_list.add(3)

linked_list.display()
        
# ---------------

#SECTION - EXAMPLE USAGE: (old way)

class node:
    def __init__(self, value, next = None):

        self.value = value 
        self.next = next

node1 = node(1)
node2 = node(4)
node3 = node(3)
node4 = node(2)
node5 = node(5)
node6 = node(2)


node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = node6
node6.next = None



# ----------------------------------

#!SECTION CODING QUESTION (detect cycle in a linked list)

class ListNode:
    # instead of having to to call a function a unique name we can just call the class name and the values passed in 
    # automatically go into __init__ function
    def __init__(self, value):
        self.val = value
        self.next = None
        
    
    
class Solution:
    # pointing at the class
    def has_cycle(self, head: ListNode) -> bool:
        fast = head 
        slow = head
        
        while fast and fast.next:
            fast = fast.next.next 
            slow = slow.next 
            
            if fast == slow:
                return True
            
        return False 
    



head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)

answer = Solution()
#NOTE - we instert head which already knows its .next value and .next.next which is why we are able to call fast.next right away cuz it knows too.
print(answer.has_cycle(head))  # Output: False

head.next.next.next = head  # connect 3 back to 1, creating a cycle
print(answer.has_cycle(head))  # Output: True
    







#!SECTION CODING QUESTION (Merge Two Sorted Lists)
class ListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    # __repr__ is what Python calls when it needs to turn the object into text
    # (print, f-strings, the REPL). Without it you get the default
    # "<__main__.ListNode object at 0x...>" -- the memory address.
    def __repr__(self):
        parts = []
        current = self
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts)


class Solution:
    def merge_two_sorted_lists(self, list1: ListNode, list2: ListNode) -> ListNode:
        
        # a new list / our answer 
        dummy = ListNode(0)
        current = dummy
        
        while list1 and list2:
            if list1.value < list2.value:
                current.next = list1 
                list1 = list1.next 
            else:
                current.next = list2 
                list2 = list2.next
            
            # this is always going to hapen after every loop
            current = current.next
            
        
        # if there are any remaining nodes in either list
        if list1:
            current.next = list1 
            
        if list2:
            current.next = list2
            
        
        return dummy.next # return the merged list, skipping the dummy node
        
        
    
print("Merge Two Sorted Lists Example:")
list1 = ListNode(1, ListNode(2, ListNode(4)))
list2 = ListNode(1, ListNode(3, ListNode(4)))
solution = Solution()
merged_list = solution.merge_two_sorted_lists(list1, list2)
print(f"Merged List: {merged_list}")  # Output: 1 -> 1 -> 2 -> 3 -> 4 -> 4











