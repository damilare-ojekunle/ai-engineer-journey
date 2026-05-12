def main():
    x = get_input()
    print(f"x is {x}")

def get_input():
    while True:
        try:
            x = int(input("What is the value of x? "))
        except ValueError:
            print("X is not an integer")
        else:
            break
    return x
        

    
main()