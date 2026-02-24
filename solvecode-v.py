print("Online Grocery")

items = ["Milk", "Bread", "Eggs"]
price = [40, 30, 60]

item = input("Enter item: ")
qty = int(input("Enter qty: "))

index = items.index(item)
total = price[index] * qty

if total > 200:
    discount = total * 0.05
else:
    discount = 0

final_total = total - discount

print("Item:", item)
print("Total:", total)
print("Discount:", discount)
print("Final Amount:", final_total)

for i in range(3):
    print("Ordered")

print("End")