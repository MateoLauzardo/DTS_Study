# A queue is a datastructure that operates on a first in first out basis. 
# Core operations: enqueue(add to q at the back), dequeue(remove from the front of q), peek(reads the front element without removing it), is_empty, size
# Queues are used for managing data that needs to be processed in chronological order / Order Processing. 

#SECTION - EXAMPLE USAGE:

from collections import deque # you can use deque to add and remove from both FRONT AND END. Double ended que, normal ones dont allow this 

deq = deque() # create a queue [1,2,3]

deq.append(1)  # enqueue # add to the back
deq.append(2)  # enqueue # add to the back
deq.append(3)  # enqueue # add to the back

deq.appendleft(0)  # add to the front of the que

# removes first element from que
deq.popleft()
deq.popleft()  

# peeking at front of que 
front = deq[0]
print("Front of queue:", front)  # Output: Front of queue: 3

# checks if que is empty 
length = len(deq)
if length == 0:
    print("Queue is empty")
else:
    print(length)
    print("Queue is not empty")
    
deq.append(4)



# ----------------------------------

#NOTE - this is a normal queue so we can NOT add the front
queue = [] 

queue.append(1)  # enqueue
queue.append(2)  # enqueue
queue.append(3)  # enqueue

# Pop the left element
queue.pop(0)  # dequeue
queue.pop(0)  # dequeue

front = queue[0]  # peek
print("Front of queue:", front)  # Output: Front of queue: 3

# check if queue is empty
length = len(queue)

if length == 0:
    print("Queue is empty")
else:
    print(length)
    print("Queue is not empty")
    


# ----------------------------------

#!SECTION CODING QUESTION ( Interleave the First Half of the Queue with the Second Half)

from collections import deque

def interleave_queue(queue):
    
    # make a new que 
    que1 = deque()
    que2 = deque()
    
    # split the que into 2 halves
    mid = len(queue) // 2 
    
    # starts from begging and ends at que
    for x in range(mid):
        que1.append(queue[x])
    
    # starts from mid and ends at que
    for x in range(mid, len(queue)):
        que2.append(queue[x])
    
    
    # interleave the 2 halves
    interleaved = deque()
    while que1 or que2:
        # add from que1 and que2 to interleaved back to back
        if que1:
            interleaved.append(que1.popleft())
        if que2:
            interleaved.append(que2.popleft())
    

    return list(interleaved)


print(interleave_queue([1, 2, 3, 4, 5, 6]))  # Output: [1, 4, 2, 5, 3, 6]