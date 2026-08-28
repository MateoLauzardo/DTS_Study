# A linear DTS that follows last in first out 
# Core operations: push, pop, peek, is_empty, size
# Stacks are used for managing data that needs to be processed in reverse-chronological order / Undo/Redo Actions


#SECTION EXAMPLE USAGE:
stack = []


stack.append(1)  # push
stack.append(2)  # push
stack.append(3)  # push
print("stack after pushes:", stack)  # Output: stack after pushes: [1, 2, 3]


# peek at top of stack 
top_element = stack[-1]  # peek
print("top element:", top_element)  # Output: top element: 3


# pop elements from stack
popped_element = stack.pop() 
print("popped element:", popped_element)  # Output: popped element: 3
print("stack after pop:", stack)  # Output: stack after pop: [1, 2]


# check if stack is empty 
is_empty = len(stack) == 0  # is_empty
print("is stack empty?", is_empty)  # Output: is stack empty? False


# ----------------------------------

#!SECTION CODING QUESTION (Valid Parentheses)


def is_valid_parentheses(s: str) -> bool:

    stack = [] 

    for char in s:
        
        if char in "({[":
            stack.append(char)
        
        elif char in ")}]":
            
            if not stack:
                return False
            
            if char == ")" and stack[-1] != "(":
                return False
            if char == "}" and stack[-1] != "{":
                return False
            if char == "]" and stack[-1] != "[":
                return False

            stack.pop()

    return len(stack) == 0


# Test cases
print(is_valid_parentheses("()[]{}"))        # Output: True