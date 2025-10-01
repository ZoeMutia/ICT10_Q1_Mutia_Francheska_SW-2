from pyscript import display
# restaurant order system (python data types)

# string
restaurant_name = "Délices de Versailles"
owner_name = "Zoe Mutia"

# integer
year_since = 2025

# float
tax_rate = 0.08

# boolean
has_delivery = True
is_dine_in = True
is_takeaway = False

# list
product_name = ["Crème brûlée", "Éclair", "Macaron (per piece)"]
beverages = ["Hot Chocolate", "Champagne (glass)", "Thé Français"]

# tuple
business_hours = ("5:00 AM", "10:00 PM")

# dictionary
menu = {
    "Crème brûlée": 8.50,
    "Éclair": 7.00,
    "Macaron (per piece)": 3.00,
    "Hot Chocolate": 6.50,
    "Champagne (glass)": 22.00,
    "Thé Français": 5.50
}

# set
common_allergens = {"gluten", "dairy"}

# display restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display("Menu Pricelist", target="heading1")

# display food
display(product_name[0], target="prod1")
display(f"€{menu['Crème brûlée']:.2f}", target="price1")

display(product_name[1], target="prod2")
display(f"€{menu['Éclair']:.2f}", target="price2")

display(product_name[2], target="prod3")
display(f"€{menu['Macaron (per piece)']:.2f}", target="price3")

# display drinks
display(beverages[0], target="prod4")
display(f"€{menu['Hot Chocolate']:.2f}", target="price4")

display(beverages[1], target="prod5")
display(f"€{menu['Champagne (glass)']:.2f}", target="price5")

# display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")

# display order type
if is_dine_in:
    display("Dine-in Available", target="orderType")
elif has_delivery:
    display("Delivery Available", target="orderType")
elif is_takeaway:
    display("Takeaway Only", target="orderType")

