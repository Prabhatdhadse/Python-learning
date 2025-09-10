distance = 6

if distance <= 3:
    choose_mode_of_transportation = "walk"
elif distance <= 15:
    choose_mode_of_transportation = "Bike"
else :
    choose_mode_of_transportation = "Car"

print("AI recommended you",choose_mode_of_transportation)