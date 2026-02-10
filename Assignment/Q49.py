# A shop keeps record of items sold in a list of dictionaries like:
# [{"item": "Pen", "qty": 5, "price": 10}, {"item": "Book", "qty": 3, "price": 50}]
# Write a program to calculate and display:
#  Total bill amount
# #  Item with highest sales value (qty × price)

i_sold = [{"item":"pen", "qty":5, "price":25},{"item":"book", "qty":10, "price":100}]
total_bill = 0
highest_sales_value = 0
for item in i_sold:
    bill_amount = item["qty"] * item["price"]
    total_bill += bill_amount
    if bill_amount > highest_sales_value:
        highest_sales_value = bill_amount
        highest_selling_item = item["item"]
print("Total Bill Amount:", total_bill)
print("Item with Highest Sales Value:", highest_selling_item)