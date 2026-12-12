string=input()
ind=False
for i in range(0,len(string)-1):
  for j in range(i+1,len(string)):
    if string[i]==string[j]:
      print(string[i])
      ind=True
      break
  if ind:
    break
if ind==False:
  print("No Repeating Character")
      
