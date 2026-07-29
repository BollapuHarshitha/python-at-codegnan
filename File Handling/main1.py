import csv

try:
    with open('users.csv', 'w', newline="") as file:
        writer = csv.writer(file)
        writer.writerows([['id','Name','Age'],['1', "Ravi",20],['2', "Raju", 21]])
except Exception as e:
    print(f" something wrong: {e}")
