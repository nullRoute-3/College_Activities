def get_grades():
  grades = []
  print("Enter grades (type -1 to finish):")
  while True:
    try:
      grade = int(input("Grade: ").strip())
    except ValueError:
      print("Please enter a valid number!")
      continue
    if grade == -1:
      break
    else:
      grades.append(grade)
  return grades

def calculate_average(grades):
  if not grades:
    return 0
  return sum(grades) / len(grades)

def find_highest(grades):
  if not grades:
    return 0
  highest = grades[0] 
  for i in range(1,len(grades)):
    if highest < grades[i]:
      highest = grades[i]    
  return highest

def find_lowest(grades):
  if not grades:
    return 0
  lowest = grades[0]
  for i in range(1,len(grades)):
    if lowest > grades[i]:
      lowest = grades[i]
  return lowest
  
def display_result():
  grades = get_grades()
  average = calculate_average(grades)
  highest = find_highest(grades)
  lowest = find_lowest(grades)
  print(f"Grades: {grades}")
  print(f"Average: {average}")
  print(f"Highest: {highest}")
  print(f"Lowest: {lowest}")
  print(f"Number of students: {len(grades)}")
  
display_result()

#expected result
#Enter grades (type -1 to finish):

#Grade: 85
#Grade: 90
#Grade: 78
#Grade: 95
#Grade: -1

#Grades: [85, 90, 78, 95]
#Average: 87.0
#Highest: 95
#Lowest: 78
#Number of students: 4