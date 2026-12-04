with open("source.txt","r") as source:
  with open("target.txt","w") as target: 
  for number, line in enumerate(soure,start=1):
  if number%2!=0:
    target.write(line)
with open("target.txt","r") a file:
 print(file.read())