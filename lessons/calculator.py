def main():
    x = int(input("What's x? "))
    y = int(input("What's Y? "))
    z =  add_numbers(x,y)
    print(f"The sum of {x} {y} is {z}")
    print(greet("Tolu4"))

def square(x):
    return x * x

def greet(name):
    return f"Hello, {name}!"

def add_numbers(x,y):
    return x + y

main()