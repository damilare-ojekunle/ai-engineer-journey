
# writing a file 
# with open("example.txt", "w") as file:
#     file.write("This is an example of how to write to a file")
# appending to a file
# with open("example.txt","a") as file:
#     file.write("\n Lorem is appendeed")
# reading from
with open("example.txt","r") as file:
    content = file.read()
    print(content)