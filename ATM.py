print("=== ATM Cash Dispenser ===\n")
t100 = t50 = t20 = t10 = t5 = t1 = 0
customer = 0
total = 0

serve = True
while serve:
    name = input("Enter customer name:  ")
    amount = int(input(f"Hello {name}! Enter withdrawal amount:  "))
    if amount <= 0:
        print("Invalid amount. Please enter a positive number. \n")
        continue

    print(f"\nDispensing {amount} units for {name}:")
    remanin = amount
    idx = 1
    while idx <= 6:
        if idx == 1: value = 100
        elif idx == 2: value = 50
        elif idx == 3: value = 20
        elif idx == 4: value = 10
        elif idx == 5: value = 5
        else: value = 1
        count = remanin // value
        if count > 0:
            print(f"    {count} x {value}-unit note(s) = {count * value}")
            remanin -= count * value
            if value == 100: t100 += count
            elif value == 50: t50 += count
            elif value == 20: t20 += count
            elif value == 10: t10 += count
            elif value == 5: t5 += count
            else: t1 += count
        idx += 1

    customer += 1
    total += amount
    print(f"Transaction complete, {name}!\n")
    again = input("Next customer? (yes/no): ").strip().lower()
    if again != "yes":
        serve = False

print("\n=== Daily Demonination Report ===")
for slot in range(1, 7):
    if slot == 1: value, total = 100, t100
    elif slot == 2: value, total = 50, t50
    elif slot == 3: value, total = 20, t20
    elif slot == 4: value, total = 10, t10
    elif slot == 5: value, total = 5, t5
    else: value, total = 1, t1
    if total > 0:
        print(f"    {value}-unit notes dispensed : {total} ", end="")
        for note in range(total):
            print("=", end="")
        print()

print(f"\n Customers served : {customer}")
print(f"Total dispensed : {total} units")
print("ATM session closed. Goodbye!")