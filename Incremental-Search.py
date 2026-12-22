x = 25
epsilon = 0.001
num_guess = 0
guess = 0.0

while abs(guess**2 - x) >= epsilon:
  num_guess += 1
  guess += epsilon

print(guess)
print(num_guess)