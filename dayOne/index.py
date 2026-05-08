# def getName(name):
#      print(name) 

# getName("Dare")

# name = input("What is  your name ").strip().title()
# name = name.strip()

# print(name)
# print(f"hello, {name}")

# x = float(input("What's X: "))
# y = float(input("What's Y: "))
# z = float(x) + float(y)

# print(round(x + y))
# print(f"{z:,}")

def main():
    name = input("What's your name? ")
    hello(name)

def hello(to="world"):
    print("Hello,",to)

main()