from LinkedList import *

def main():
    """ Test function to demonstrate LinkedList functionality."""
    print("Part b: LinkedList")

    # Create linked list 10 -> 20 -> 30
    head = Node(10)
    head.next = Node(20)
    head.next.next = Node(30)
    print("Initial linked list:", head)

    

    # Insert 15 at head and 40 at tail
    head = INSERT_AT_HEAD(head, 15)
    print("After inserting 15 at head:", head)

    head = Insert_AT_TAIL(head, 40)
    print("After inserting 40 at tail:", head)

    # Delete 20
    head = DELETE_VALUE(head, 20)
    print("After deleting 20:", head)

    # Print final list
    print("Final linked list:", head)


if __name__ == '__main__':
    main()