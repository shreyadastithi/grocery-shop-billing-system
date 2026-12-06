prices = {
    "rice": 75,
    "oil": 185,
    "sugar": 120,
    "milk": 95,
    "egg": 12,
    "flour": 65,
    "salt": 40,
    "lentil": 130,
    "potato": 45,
    "onion": 80,
    "tea": 250,
    "coffee": 450,
    "biscuit": 50,
    "soap": 70,
    "shampoo": 180
}

order = {}

print("Available Products and Unit Prices")
for product_name in prices:
    print(product_name, ":", prices[product_name])

total_entries = int(input("\nHow many order entries? "))

for entry_number in range(1, total_entries + 1):
    product_name = input("Enter product " + str(entry_number) + ": ").lower()
    quantity = int(input("Enter quantity: "))

    if product_name not in prices:
        print(product_name, "is not available.")
        continue

    if quantity <= 0:
        print("Invalid quantity.")
        continue

    order[product_name] = order.get(product_name, 0) + quantity

print("\nFinal order:")
print(order)

bill = {}
subtotal = 0

for product_name in order:
    quantity = order[product_name]
    unit_price = prices[product_name]
    item_total = quantity * unit_price

    bill[product_name] = {
        "quantity": quantity,
        "unit_price": unit_price,
        "total": item_total
    }

    subtotal = subtotal + item_total

if subtotal >= 1000:
    discount = subtotal * 0.05
else:
    discount = 0

vat = 0.02 * (subtotal - discount)
final_amount = subtotal - discount + vat

print("\n================ GROCERY SHOP BILL ================")
print("Item          Quantity     Unit Price     Total")
print("----------------------------------------------------")

for product_name in bill:
    quantity = bill[product_name]["quantity"]
    unit_price = bill[product_name]["unit_price"]
    item_total = bill[product_name]["total"]

    print(product_name, " " * (14 - len(product_name)), quantity, " " * 10, format(unit_price, ".2f"), " " * 10, format(item_total, ".2f"))

print("----------------------------------------------------")
print("Subtotal: Tk", format(subtotal, ".2f"))
print("Discount (5%): Tk", format(discount, ".2f"))
print("VAT (2%): Tk", format(vat, ".2f"))
print("----------------------------------------------------")
print("Final amount: Tk", format(final_amount, ".2f"))
print("====================================================")