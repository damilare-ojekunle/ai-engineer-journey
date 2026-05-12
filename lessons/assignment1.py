
def main():
    createText()
    readFile()



def createText():
    with open("example.txt","w") as file:
        for i in range(1,6):
            file.write(f"Line {i}\n")
def readFile():
    with open("example.txt","r") as file:
        print(file.read())
       



main()