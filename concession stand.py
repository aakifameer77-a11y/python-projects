# Concession stand program

menu = {"biryani": 1500.99,
        "butter chicker": 1200.50,
        "naan": 400.20,
        "parata": 200.30,
        "beef nihari": 1300.20,
        "fried rice": 1000.15,
        "kottu": 1150.80,}
cart = []
total = 0

print("-----------MENU----------")
for key, value in menu.items():
    print(f"{key:15}: Rs{value:.2f}")
print("-------------------------")  

while True:
    food = input("Select an item (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"Total is: Rs{total:.2f}")