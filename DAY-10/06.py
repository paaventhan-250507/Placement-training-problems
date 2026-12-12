string=input()
dic={}
for i in string :
  if i!=' ':
   dic[i]=dic.setdefault(i,0)+1
  
for i in dic :
  print(i,dic[i])
