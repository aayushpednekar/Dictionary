import csv
with open("//Users//aayush//Desktop//Dictionary//data.csv",newline='') as file:
    data = csv.reader(file,delimiter=',')
    for row in data:
        print(''.join(row))