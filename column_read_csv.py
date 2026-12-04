import csv
with open("file.csv",r) as file:
 reader= csv.reader(file)
 for column in reader :
  print(column) 