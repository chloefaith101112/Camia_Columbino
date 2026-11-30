
orders = []

for i in range(1,6):
    order = input(f"Enter Order {i}: ")
    orders.append(order)



print("")
print(f"Original Orders :"
      f" {orders}")
print("")

add = input("Enter additional order : ")
orders.append(add)
print(f"Updated Orders:"
      f" {orders}")
print("")

priority = input("Enter priority order : ")
orders.insert(0,priority)
print(f"Updated Orders:"
      f" {orders}")
print("")

search = input("Search for an order : ")
if search in orders:
    print(f"Number of Occurrences: {orders.count(search)}")
    print(f"First Index: {orders.index(search)}")
else:
    print("Order not found" )

print("")

cancel = input ("Enter order to cancel : ")
orders.remove(cancel)
print(f"Updated Orders:"
      f" {orders}")
print("")

pop = orders.pop()
print(f"Last Order Removed: {pop}")
print("")

orders.sort()
length = len(orders)

print("===== FINAL ORDER REPORT =====")
print(f"Orders : {orders}")
print(f"Total Remaining orders: {length}")







