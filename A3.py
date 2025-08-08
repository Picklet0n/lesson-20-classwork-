def hotel_cost(nights):
    return 140*nights
def plane_cost(city):
    if city == "San Francisco":
        return 233
    elif city == "Los Angeles":
        return 312
    elif city == "Boston":
        return 523
    elif city == "Toronto":
        return 421
def rentalcar(days):
    if days == 3:
        return 134
    if days == 5:
        return 345
    if days >= 7:
        return 544
def trip_cost(city, days, spending_money):
    return(rentalcar(days) + hotel_cost(days) + plane_cost(city)+ spending_money)

print("Rental car cost is: " , rentalcar(7))
print("Plane ride cost is: " , plane_cost("Boston"))
print("Hotel cost is: ", hotel_cost(7))
print("The total cost of the trip is: " , trip_cost("Boston", 7,927))
print("Trip cost is: " ,trip_cost("Toronto", 5,1000))