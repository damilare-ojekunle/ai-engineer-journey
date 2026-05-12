import json

data = [
    ["Name", "Age", "City"],
    ["Alice", "30", "New York"],
    ["Bob", "25", "Los Angeles"]
]
# with open("output.csv","w",newline="") as file:
#     csv_writer = csv.writer(file)
#     csv_writer.writerows(data)

# with open("output.csv","r") as file:
#     csv_reader = csv.reader(file)
#     for row in csv_reader:
#         print(row)

data = {
    "name":"Alice",
    "age":34,
    "city":"Lagos"
}

# with open("data.json","w") as file:
#     json.dump(data,file)
with open ("data.json","r") as file:
    data = json.load(file)
    print(data)

