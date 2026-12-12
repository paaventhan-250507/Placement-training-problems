time=int(input())
for i in range(1,time+1):
  operation=input()
  if operation=="ENCODE":   
    string=input()
    for ch in string:
      print(ord(ch),end=" ")
  else:
    aciivalue=list(map(int,input().split()))
    for a in aciivalue:
      print(chr(a),end="")
  print()
