
# part 1
"""

def main() -> None:
    input = ""
    roygbvj = "roygbv"

    total = 0
    ptr1 = 0
    ptr2 = 1

    with open("input.txt", "r") as f:
       input = f.read()

    roygbvj = roygbvj * len(input);
    curr_count = 1 
    #print(len(roygbvj))

    while ptr1 < len(input) and ptr2 < len(roygbvj):
        if input[ptr1] == roygbvj[ptr2]:
            total += curr_count
            curr_count = 0
            ptr1 += 1


        ptr2 += 1
        curr_count += 1


    print(total)
"""

# part 2
def main() -> None:
    input = ""
    roygbvj = "roygbv"
    output = ""

    total = 0
    ptr1 = 0
    ptr2 = 1
    curr_count = 1 

    with open("test.txt", "r") as f:
       input = f.read()

    roygbvj = roygbvj * len(input);

    c_set = set(input)

    """
    for each character in the set
        check for longest sequnce
            reset current length
            advance pointers if longest found
    """
    while ptr1 < len(input) and ptr2 < len(roygbvj):
        for c in c_set:
            longest = 0




    #print(len(roygbvj))

    print(total)


if __name__ == "__main__":
    main()
