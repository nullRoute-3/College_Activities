x = float(input("Find na sqrt of: "))
epsilon = 0.001
increment = 0.01
num_guess = 0
guess = 0.0

while abs(guess**2 - x) >= increment:
  num_guess += 1
  guess += epsilon

print(f"The √ of {x} is {round(guess,2)}")
print(f"Number of guess: {str(num_guess)}")