# 1. Shopping bill calculator
# Accept product names, quantities, and unit prices until the user enters done.
# - Apply a 10% discount when the subtotal reaches 5,000.
# - Add 13% tax after the discount.
# - Print an itemized receipt with subtotal, discount, tax, and final amount.
# - Reject negative prices and non-positive quantities.


items = []

while True:
    product = input("Enter product name (or 'done' to finish): ")

    if product.lower() == 'done':
        break

    quantity = int(input("Enter quantity: "))
    price = float(input("Enter unit price: "))

    if quantity <= 0:
        print('Quantity must be greater than 0')
        continue

    if price <= 0:
        print('Quantity must be greater than 0')
        continue

    total = price * quantity

    items.append({
        'product': product,
        'quantity': quantity,
        'price': price,
        'total': total
    })

    subtotal = sum(item['total'] for item in items)
    discount = 0

    if subtotal >= 5000:
        discount = subtotal * 0.10

    taxable_amount = subtotal - discount
    tax = taxable_amount * 0.13

    final_amount = taxable_amount + tax

    # Print receipt
    print("\n========== SHOPPING RECEIPT ==========")

    for item in items:
        print(
            f"{item['product']} | "
            f"Qty: {item['quantity']} | "
            f"Price: Rs. {item['price']:.2f} | "
            f"Total: Rs. {item['total']:.2f}"
        )

    print("--------------------------------------")
    print(f"Subtotal:       Rs. {subtotal:.2f}")
    print(f"Discount:       Rs. {discount:.2f}")
    print(f"Tax (13%):      Rs. {tax:.2f}")
    print("--------------------------------------")
    print(f"Final Amount:   Rs. {final_amount:.2f}")
    print("======================================")
