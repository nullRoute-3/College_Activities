x = 27
guess = x / 2
epsilon = 0.001
iterations = 0
while abs((guess**2 - x)) >= epsilon:
  function = (guess**2) - x
  dirivative = guess*2
  new_guess = guess - function / dirivative
  guess = new_guess
  iterations += 1
print(guess)
print(iterations)