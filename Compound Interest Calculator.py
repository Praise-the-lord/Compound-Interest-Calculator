principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter your principle: "))
    if principle < 0:
        print("Principle can't be less than zero .")
    else:
        break


while True:
    rate = float(input("Enter your Interest Rate (%): "))
    if rate < 0:
        print("Interest Rate can't be less than zero.")
    else:
        break


while True:
    time = int(input("Enter your time in year/s: "))
    if time < 0:
        print("Time can't be less than zero.")
    else:
        break


#print(f"{principle} Your Principle")
#print(f"{rate}%")
#print(f"{time}")

total = principle * pow(( 1 + rate / 100 ), time)

print(f'Balance after {time} year/s: {total:.2f}')