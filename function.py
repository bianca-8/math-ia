x = []

print("Function")
while True:
        line = input()
        if line.strip() == "":
            break
        x.append(line.strip())

for i in range(len(x)):
    print("(" + str(x[i]) + "-0.0351)^2")
print("\n")