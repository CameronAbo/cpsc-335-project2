
from Stack import Stack


def main():
    """ Test Function to demonstrate Stack functionality."""
    print("Part C: Stack")

    stack = Stack()
    print("Initial stack:", stack)
    stack.push(10)
    print("Stack after pushing 10:", stack)
    stack.push(20)
    print("Stack after pushing 20:", stack)
    stack.push(30)
    print("Stack after pushing 30:", stack)

    # peek at top elem
    top_value = stack.peek()
    print("Top value (peek):", top_value)

    # pop twice and print remaining elems
    popped_value = stack.pop()
    print("Popped value:", popped_value)
    popped_value = stack.pop()
    print("Popped value:", popped_value)
    print("Stack after popping:", stack)



if __name__ == '__main__':
    main()