n = int(input())
commands = input().split()
battery = 30
for i in commands:
    if i == 'C':
        battery += 10
        if battery > 100:
            battery = 100
    elif i == 'U':
        battery -= 15
        if battery < 0:
            battery = 0
    elif i == 'S':
        break
    if battery == 100:
        break
print("Final Battery:", str(battery) + "%")
