times=int(input())
for i in range(1,times+1):
  string,step=input().split()
  step=int(step)
  print(string[::step])
