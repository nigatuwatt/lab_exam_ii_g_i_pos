from store import register_item, get_all_items, get_item_by_code
from sales import calculate_sub_total, calculate_grand_total, calculate_tax, calculate_payable_total

def get_store_menu():
    print("=== Store Menu ===")
    while True:
        print("1. Register Item")
        print("2. View All Items")
        print("3. Search Item by Code")
        print("4. Back to Main")
        choice = input("Select an option: ")

        if choice == '1':
            print("-" * 30)
            print("Register New Item.")
            print("-" * 30)
            code = input("Enter item code: ")
            name = input("Enter item name: ")
            price = input("Enter item price: ")
            item = f"{code},{name},{price}"
            if register_item(item):
                print("Item registered successfully.")
            else:
                print("Failed to register item.")
            print("-" * 30)
        elif choice == '2':
            items = get_all_items()
            print("=== Items in Store ===")
            print(f"Code\tName\tPrice")
            print("-" * 30)
            if items:
                for item in items:
                    print(f"{item['code']}\t{item['name']}\t{item['price']}")
            else:
                print("No items found.")
            print("-" * 30)

        elif choice == '3':
            code = input("Enter item code to search: ")
            item = get_item_by_code(code)
            print("-" * 30)
            if item:
                print(f"Code: {item['code']}\nName: {item['name']}\nPrice: {item['price']}")
            else:
                print("Item not found.")
            print("-" * 30)
        elif choice == '4':
            break

        else:
            print("Invalid option. Please try again.")

def get_sales_menu():
    print("=== Sales Menu ===")
    while True:
        print("1. Sell Item")
        print("2. Back to Main")
        choice = input("Select an option: ")

        if choice == '1':
            sell_item()
        elif choice == '2':
            break
        else:
            print("Invalid option. Please try again.")

def sell_item():
    order_list=[]
    sub_totals=[]
    tax_rate = 0.15

    while True:
        print("------ Sell an item ------")
        code = input("Enter item code: ")
        quantiy = int(input("Enter quantity: "))
        item = get_item_by_code(code)
        print("-" * 30)

        if item:
            sub_total = calculate_sub_total(item['price'], quantiy)
            order = {'item': item['name'],'price': item['price'], 'quantity': quantiy, 'sub_total': sub_total}
            order_list.append(order)
            print(f"Sub Total: {quantiy} x {item['price']} = {sub_total}")
            sub_totals.append(sub_total)
        else:
            print("Item not found.")

        print("-" * 30)
        print("====== Sales Summary ======")
        grand_total = calculate_grand_total(*sub_totals)
        tax = calculate_tax(grand_total, tax_rate)
        payable_total = calculate_payable_total(grand_total, tax)
        print("-" * 30)
        print(f"Item\tPrice\tQty\tSub Total")
        print("-" * 30)
        for order in order_list:
            print(f"{order['item']}\t{order['price']}\t{order['quantity']}\t{order['sub_total']}")
        print("-" * 30)
        print(f"Grand Total: {grand_total}")
        print(f"Tax: {tax}")
        print(f"Payable Total: {payable_total}")
        print(f"#Items: {len(order_list)}  ")
        print("=" * 30)

        choice = input("Do you want to buy more? (y/n): ").lower()
        if choice == 'n':
            break
        else:
            print("Invalid option. Please try again.")

def main_menu():
    while True:
        print("=== Main Menu ===")
        print("1. Store")
        print("2. Sales")
        print("3. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            get_store_menu()
        elif choice == '2':
            get_sales_menu()
        elif choice == '3':
            print("Exiting the application.")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main_menu()