start_day = int(input("enter starting day"))
days = int(input("enter number of days in month: "))

print("Sun Mon Tue Wed Thu Fri Sat")

# Print spaces before day 1
for i in range(start_day):
    print("    ", end="")

# Print dates
for date in range(1, days + 1):
    print(f"{date:3}", end=" ")

    if (start_day + date) % 7 == 0:
        print()