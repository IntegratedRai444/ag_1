# Practical 9 - E-Commerce Billing System

# Predefined store items (20 items)
store_items = {
    "T-shirt"        : 599.0,"Jeans"          : 1299.0, "Sneakers"       : 2499.0,"Cap"            : 299.0,"Watch"          : 1999.0,"Hoodie"         : 1499.0,
    "Shorts"         : 799.0,"Socks"          : 199.0,"Sunglasses"     : 999.0,"Belt"           : 499.0,"Wallet"         : 899.0,"Backpack"       : 1799.0,"Formal Shoes"   : 2799.0,
    "Perfume"        : 1299.0,"Earphones"      : 699.0,"Laptop Sleeve"  : 999.0,"Phone Case"     : 399.0,"Gaming Mouse"   : 1599.0,"Keyboard"       : 1899.0,
    "Power Bank"     : 1499.0
}


# Function to let user select items
def add_items(cart):
    print("Available Items:\n")
    i = 1
    for item in store_items:
        price = store_items[item]
        print(f"{i}. {item:} - ₹{price:}")
        i = i + 1
    n = int(input("\nHow many items do you want to add to cart? "))

    for _ in range(n):
        choice = int(input("Enter item number to add: "))
        item_name  = list(store_items.keys())[choice - 1]
        item_price = store_items[item_name]
        cart.append((item_name, item_price))

    return cart

# Lambda functions (multi-line spaced formatting)
total = lambda cart: (
    0 if not cart else cart[0][1] + total(cart[1:])
)

gst = lambda amount: (
    amount * 0.18
)

service = lambda amount: (
    amount * 0.05
)

discount = lambda amount, d: (
    amount * (d / 100)
)

# Main program
cart = []
cart = add_items(cart)

print("\nYour Cart Items:")
for item, price in cart:
    print(f"{item:} - ₹{price:}")

subtotal     = total(cart)
disc         = float(input("\nEnter discount percentage: "))
disc_amt     = discount(subtotal, disc)
after_disc   = subtotal - disc_amt
gst_amt      = gst(after_disc)
service_amt  = service(after_disc)
final_total  = after_disc + gst_amt + service_amt

# Bill display
print("\n----------------- Your Bill -------------------")
print(f"Subtotal:            {subtotal:}")
print(f"Discount ({disc}%):  {disc_amt:}")
print(f"After Discount:      {after_disc:}")
print(f"GST (18%):           {gst_amt:}")
print(f"Service Charge (5%): {service_amt:}")
print("-----------------------------------------------")
print(f"Total Payable:       {final_total:}")
print("-----------------------------------------------")
