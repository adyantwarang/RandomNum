import random
Playing = True
Number = str(random.randint(0, 9))

print("I will generate a number from 0 to 9 and you have to guess the number "
"one digit at a time")
while Playing: 
    guess = input("Give me your best guess: ")

    if guess == Number: 
      print("You have won the game!!!")
      print("The number was", Number)
      break

    else: 
       print("You have lost, play again\n")