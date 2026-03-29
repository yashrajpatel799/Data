import random

swap = 0
no_swap = 0

for _ in range(10):
    car = random.randint(0, 2)
    choice = int(input("Choose a door (0, 1, 2): "))
    
    # Host opens a goat door that's not the player's choice
    goat_doors = [i for i in range(3) if i != choice and i != car]
    opened = random.choice(goat_doors)

    # Ask player to swap
    ch = input("Do you want to swap? (y/n): ").lower()
    if ch == "y":
        
        # Swap to the other unopened door
        new_choice = next(i for i in range(3) if i != choice and i != opened)
        if new_choice == car:
            print("You won by swapping! 🚗")
            swap += 1
        else:
            print("You lost by swapping. 🐐")
    else:
        if choice == car:
            print("You won by staying! 🚗")
            no_swap += 1
        else:
            print("You lost by staying. 🐐")

print("\nResults after 10 games:")
print("Swapped and won:", swap)
print("Stayed and won:", no_swap)
