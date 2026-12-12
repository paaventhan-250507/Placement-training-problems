s=input()
start=0
end=len(s)-1
while start<=end and s[start]==' ':
    start+=1
while end>=start and s[end]==' ':
    end-=1
print(s[start:end+1])
