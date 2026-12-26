import random
from collections import Counter
count = Counter()
while True:
    
    user_input = input("Roll the dice? (y/n) (or 'exit' to quit): ").lower()
    if user_input == 'exit' or user_input == 'n':
            print("Exiting the program. Goodbye!")
            break
    
    dice_count = input("How many dice would you like to roll? (1 or 2): ")
 

    if user_input == 'y'and dice_count == '1':
      dice1 = random.randint(1, 6)
      count.update([dice1])
      print(f"you rolled: {dice1}")

    elif user_input == 'y' and dice_count == '2':
       dice1 = random.randint(1, 6)
       dice2 = random.randint(1, 6)
       count.update([dice1, dice2])
       print(f"you rolled: {dice1} and {dice2}")
    
    else: 
        print("Invalid input. Please enter 'y' to roll the dice or 'exit' to quit.")
print(count)