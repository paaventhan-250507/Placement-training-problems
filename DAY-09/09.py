row_si,col_si = map(int,input().split())
li=[]
for row in range(0,row_si):
  row_li=list(map(int,input().split()))
  li.append(row_li)
prod=1 
for row in range(0,row_si):
  for col in range(0, col_si):
    if row==0 or row==row_si-1 or col==0 or col==col_si-1:
      prod= prod*li[row][col]
print(prod)
