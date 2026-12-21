x = int(input("Enter x: "))
n = int(input("Enter n: "))

power = 1

for i in range(1, n + 1):
    power = power * x

print("Power =", power)