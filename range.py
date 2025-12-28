l = []
u = []

print("Lower range")
while True:
        line = input()
        if line.strip() == "":
            break
        l.append(float(line.strip()))

print("Upper range")
while True:
        line = input()
        if line.strip() == "":
            break
        u.append(float(line.strip()))

for i in range(len(l)):
    print("{" + str(l[i]) + "<x<" + str(u[i]) + "}")
print("\n")