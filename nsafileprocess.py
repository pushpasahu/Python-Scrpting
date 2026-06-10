
import csv
import os
import sys

# if exist file in folder remove frist
updatedpath = r'C:\NSA\nsa_users.txt'
if os.path.exists(updatedpath):
    print("already UpdatedNSA.csv exists")
    sys.exit()

#open file which is -> separated
data = {}
with open('NSA_Name_correction.txt', 'r') as fh:
    for i in fh:
        incorrect , correct = i.strip().split('->')
        data[incorrect.strip()]=correct.strip()

path = r'C:\NSA\NSA.csv'
#print(data)
#open csv file

#creat  new nsa_users.txt file
rows=[]
with open(path,'r',newline="") as cfh:
    reader = csv.DictReader(cfh)
    for row in reader:
        
        if row["UserID"] in data.keys():
            print(f"row = {row['UserID']} ,data ={data[row['UserID']]}")
            row["UserID"] = data[row["UserID"]]
        rows.append(row)


with open(updatedpath,'w') as newnsa:
    for row in rows:
        newnsa.write(row["UserID"]+"\n")
