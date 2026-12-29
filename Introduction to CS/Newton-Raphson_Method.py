def get_number():
  while True:
    try:
      num = int(input("Enter a number: "))
      return num
    except ValueError:
      print("Enter a valid number!")

def calculate_square(num):
  epsilon = 0.0001
  guess = num/2
  while abs((guess**2) - num) >= epsilon:
    function = (guess**2) - num
    derivative = guess*2
    new_guess = guess - (function/derivative)
    guess = new_guess
  return guess

def display_result():
  number = get_number()
  squared = calculate_square(number)
  print(f"The sqrt of {number} is {round(squared,3)}")
display_result()