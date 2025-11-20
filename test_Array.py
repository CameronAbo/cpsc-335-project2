import Array

def main():
    """ Test function to demonstrate Array functionality."""
    print("Part A: Array")

    arr = Array()
    arr.append(3)
    arr.append(6)
    arr.append(9) 
    print(arr)

    arr.append(12)
    print("After appending 12:", arr)

    arr.insert_at(1, 4)
    print("After inserting 4 at index 1:", arr)
    arr.delete_at(2)
    print("After deleting element at index 2:", arr)
    print("Length of array:", arr.__length__())

if __name__ == '__main__':
    main()