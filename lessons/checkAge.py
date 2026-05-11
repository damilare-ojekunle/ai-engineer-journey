def main():
    x = int(input("What is your age ? "))
    if check_age(x):
        print ("Adult")
    else:
        print("Minor")

def check_age(n):
    return n >= 18

main()