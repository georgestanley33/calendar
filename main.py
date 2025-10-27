import calendar

year = int(input("Enter a year: "))
print()

for i in range(1,13):
    print(calendar.month(year,i))
    i+=1