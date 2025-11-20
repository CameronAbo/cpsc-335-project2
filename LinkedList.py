

class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node = None

    def __str__(self):
        result = []
        while self is not None:
            result.append(str(self.data))
            self = self.next
        return "[" + " -> ".join(result) + "]"

def LIST_TRAVERSE(head: Node):
    p = head
    while p is not None:
        print(p.data)
        p = p.next

def LIST_SEARCH(head: Node, x):
    p = head
    while p is not None and p.data != x:
        p = p.next
    return p

def INSERT_AT_HEAD(head: Node, x):
    new = Node(x)
    new.next = head
    return new

def Insert_AT_TAIL(head: Node, x):
    new = Node(x)
    if head is None:
        return new
    p = head
    while p.next is not None:
        p = p.next
    p.next = new
    return head

def INSERT_AFTER(p: Node, x):
    if p is None:
        print("Error: Given node is None.")
        return
    new = Node(x)
    new.next = p.next
    p.next = new

def DELETE_HEAD(head: Node):
    if head is None:
        print("Error: List is empty, cannot delete head.")
        return None
    return head.next

def DELETE_AFTER(p: Node):
    if p is None or p.next is None:
        print("Error: Given node is None or has no next node.")
        return
    p.next = p.next.next

def DELETE_VALUE(head: Node, x):
    if head is None:
        print("Error: List is empty, cannot delete value.")
        return head
    if head.data == x:
        return head.next
    p = head
    while p.next is not None and p.next.data != x:
        p = p.next
    if p.next is not None:
        p.next = p.next.next
    else:
        print("Value not found in the list.")
    return head

def REVERSE_LIST(head: Node):
    prev = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev