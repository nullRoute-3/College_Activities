#Ask the user for a number.
#Set the initial lower and upper bounds.
#Calculate the midpoint (guess).
#Check whether the midpoint squared is close enough to the target number.
#Adjust the lower or upper bound depending on the result.
#Stop when the error is within epsilon = 0.001

#Expected result...
#Enter a number: 27
#Number: 27
#Square root: 5.196


def getNumber():
  while True:
    try:
      num = float(input("Enter a number: "))
      return num
    except ValueError:
      print("Enter a valid number")

def calculateSqrt(x):
  
  if x < 0:
    return "No real root (Negative Input)"
    
  if x == 0:
    return 0
    
  epsilon = 0.001
  low = 0
  high = max(1.0,x)
  guess = (low + high) / 2
  
  while abs(guess**2 - x) >= epsilon:
    if guess**2 > x:
      high = guess
    else:
      low = guess
    guess = (low + high) / 2
  return round(guess,3)

def displayResult(x,result):
  
  print(f"Number: {x} \nSquare root: {result}")

num = getNumber()
result = calculateSqrt(num)
displayResult(num,result)