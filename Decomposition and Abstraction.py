#Ask the user for a number.
#Set the initial lower and upper bounds.
#Calculate the midpoint (guess).
#Check whether the midpoint squared is close enough to the target number.
#Adjust the lower or upper bound depending on the result.
#Stop when the error is within epsilon = 0.001

def getNumber():
  num = float(input("Find the sqrt of: "))
  while num % 1 != 0
  

def calculateSqrt(x):
  epsilon = 0.001
  low = 0
  high = x
  guess = (low + high) / 2
  while abs((guess**2) - x) >= epsilon:
    if guess**2 > x:
      high = guess
    else:
      low = guess
    guess = (low + high) / 2
  return guess

result = calculateSqrt(getNumber())
print(result)
#Enter a number: 27

#Number: 27
#Square root: 5.196