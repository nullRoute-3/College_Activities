x = int(input("Find the sqrt of: "))
epsilon = 0.01
low = 0
high = x
guess = (low + high) / 2

while abs(guess**2 - x) >= epsilon:
  if guess**2 > x:
    high = guess
  else:
    low = guess
  guess = (low + high) / 2
print(str(round(guess,2)))
