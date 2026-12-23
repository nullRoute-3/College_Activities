x = float(input("Find na sqrt of: "))
epsilon = 0.001
increment = 0.01
num_guess = 0
guess = 0.0

while abs(guess**2 - x) >= epsilon:
  num_guess += 1
  guess += increment

print(f"The √ of {x} is {round(guess,2)}")
print(f"Number of guess: {str(num_guess)}")