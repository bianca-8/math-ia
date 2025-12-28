x = []
l = [] # lower range
u = [] # upper range

while True:
    a = input()
    if a == "":
        break
    x.append(a)

for i in range(len(x)):
    lower_start = x[i].find('(', 6)
    lower_end = x[i].find('<')
    upper_start = x[i].rfind('<', lower_end + 1)
    split = x[i].find(',')

    if lower_start != -1 and lower_end != -1:
        l.append(x[i][lower_start+1:lower_end])
    
    if upper_start != -1 and split != -1:
        u.append(x[i][upper_start+1:split])
    
    if split != -1:
        x[i] = x[i][split+2:len(x[i])-1]

for i in range(len(x)):
    print(x[i])
print("\n")

for i in range(len(x)):
    print("(" + x[i] + ")^2")
print("\n")

for i in range(len(l)):
    print(l[i])
print("\n")

for i in range(len(u)):
    print(u[i])
print("\n")