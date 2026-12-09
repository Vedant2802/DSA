from collections import link

class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
        # None means nothing after the node , pointer pointing to no other next node

# How do we read the linked list

#  start from the head and write a loop

# current = head

# while current is not None:
#     print(current.value)
#     current = current.next

# insert


# curr = head
# new_node = Node(15)
# new_node.next = curr.next
# curr.next = new_node

# Insert a new node

new_node = Node()

if head == null:
    head = new_node
else:
    new_node.next = head.next
    head.next = new_node

# Insert at beginning

new_node = Node()

if head == null:
    head = new_node
else:
    new_node.next = head
    head = new_node


# DLL lists


