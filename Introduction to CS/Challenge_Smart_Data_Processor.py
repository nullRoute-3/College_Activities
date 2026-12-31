
def make_processor(operation):#Returns function
  if operation == "square":
    def square(num):
      return num**2
    return square
  elif operation == "double":
    def double(num):
      return num + num
    return double
  elif operation == "negative":
    def negative(num):
      return -num
    return negative
  else:
    raise ValueError("Unsupported operation")
    
def process_numbers(numbers,processor,remove_duplicates = False):
  numbers = numbers.copy()
  result = [processor(num) for num in numbers]
  if remove_duplicates:
    result = list(dict.fromkeys(result))
  return result 
    
    
  

numbers = [2, 4, 2, 5, 4]

square = make_processor("square")
double = make_processor("double")
negative = make_processor("negative")

print(process_numbers(numbers, square))
# [4, 16, 4, 25, 16]

print(process_numbers(numbers, double))
# [4, 8, 4, 10, 8]

print(process_numbers(numbers, square, True))
# [4, 16, 25]

print(numbers)
# [2, 4, 2, 5, 4]