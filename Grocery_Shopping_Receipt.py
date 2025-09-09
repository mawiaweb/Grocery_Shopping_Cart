grocery_cart = [
   {"item": "Milk", "price": 3.49, "quantity": 2},
   {"item": "Sugar", "price": 2.99, "quantity": 1},
   {"item": "Guava", "price": 2.50, "quantity": 2}, 
   {"item": "Strawberry", "price": 0.89, "quantity": 6}, 
   {"item": "Papaya", "price": 5.99, "quantity": 2}, 
   {"item": "Steak", "price": 4.25, "quantity": 1}
]

tax_rate = 0.08

subtotal = 0

for item in grocery_cart: 
   item_total = item["price"] * item["quantity"]
   subtotal += item_total


tax_amount = subtotal * tax_rate

total = subtotal + tax_amount

payment = 100.00 

change = payment - total 


# Display results 
print("Grocery Shoppin Receipt")

print("_" * 20)


for item in grocery_cart: 
   name = item["item"]
   qty = item["quantity"]
   price = item["price"]
   total_price = price * qty 
   print(f"{name} (x{qty}) - ${total_price:.2f}")
 
   
print("_" * 30)

print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax (8%): ${tax_amount:.2f}")
print(f"Total: ${total:.2f}")
print(f"Payment: ${payment:.2f}")
print(f"Change: ${change:.2f}")



