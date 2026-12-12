n = int(input())
a = list(map(int, input().split()))
largest = None
second = None
for i in a:
    if largest is None or i > largest:
        second = largest
        largest = i
    elif i != largest and (second is None or i > second):
        second = i
if second is None:
    print("NONE")
else:
    print(second)
