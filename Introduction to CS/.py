def get_grades():
  grades = []
  print("Enter grades and type (done) if you finish entering grades:")
  while True:
    grade = input("Type here:")
    if grade.strip().lower() == "done":
      break
    try:
      value = float(grade.strip())
    except ValueError:
      print("Invalid grade! Enter a number or done")
      continue
    grades.append(value)
  print(grades)
get_grades()