x = int(input("Find the sqrt of: "))
epsilon = 0.01
low = 0
high = x
guess = (low + high) / 2

while abs(guess**2 - x) >= epsilon:
  if guess**2 > x:
    high = guess
  elif guess**2 < x:
    low = guess
  else:
    break
  guess = (low + high) / 2
print(str(round(guess,2)))