import datetime
members = {
    "Rafi": {"meals": 0, "deposit": 0},
    "Nilay": {"meals": 0, "deposit": 0},
    "Sakib": {"meals": 0, "deposit": 0},
}

bazar_list = []

def ask_name():
    name = input("Member name: ").strip()
    if name not in members:
        print("No one in the mess has this name")
        return None
    return name


def ask_positive_number(prompt, as_int=False):
    while True:
        text = input(prompt).strip()
        try:
            value = int(text) if as_int else float(text)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if value <= 0:
            print("The number must be greater than 0.")
            continue
        return value


def add_meal():
    name = ask_name()
    if name is None:
        return
    count = ask_positive_number("How many meals to add? ", as_int=True)
    members[name]["meals"] += count
    print(f"Meals added for {name}. Total meals: {members[name]['meals']}")


def add_deposit():
    name = ask_name()
    if name is None:
        return
    amount = ask_positive_number("How much did they deposit? ")
    members[name]["deposit"] += amount
    print(f"Deposit added for {name}. Total deposit: {members[name]['deposit']} Taka")


def add_bazar():
    name = ask_name()
    if name is None:
        return
    amount = ask_positive_number("How much was spent on bazar? ")
    date_str = datetime.date.today().strftime("%d %b")
    bazar_list.append((date_str, name, amount))  
    print(f"Bazar added: {date_str}, {name}, {amount} Taka")


def meal_rate():
    total_meals = sum(info["meals"] for info in members.values())
    if total_meals == 0:
        return None
    total_bazar = sum(amount for _, _, amount in bazar_list)
    return total_bazar / total_meals


def report():
    today = datetime.date.today().strftime("%d %B %Y")
    print("\n" + "=" * 40)
    print(f"Monthly Report | Date: {today}")
    print("=" * 40)

    rate = meal_rate()
    if rate is None:
        print("No meals have been added yet")
        return

    total_bazar = sum(amount for _, _, amount in bazar_list)
    total_meals = sum(info["meals"] for info in members.values())
    print(f"Total bazar: {total_bazar:.2f} Taka")
    print(f"Total meals: {total_meals}")
    print(f"Meal rate: {rate:.2f} Taka\n")

    for name, info in members.items():
        cost = info["meals"] * rate
        balance = info["deposit"] - cost
        print(f"{name}: meals {info['meals']}, deposit {info['deposit']:.2f}, cost {cost:.2f}")
        if balance > 0:
            print(f"   -> Gets back {balance:.2f} Taka")
        elif balance < 0:
            print(f"   -> Needs to pay {-balance:.2f} Taka")
        else:
            print("   -> Settled: nothing to get or pay")
    print("=" * 40)


def main():
    while True:
        print("\n--- Mess Meal Manager ---")
        print("1. Add meal")
        print("2. Add deposit")
        print("3. Add bazar expense")
        print("4. Monthly report")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_meal()
        elif choice == "2":
            add_deposit()
        elif choice == "3":
            add_bazar()
        elif choice == "4":
            report()
        elif choice == "5":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid option! Enter a number from 1 to 5.")


main()