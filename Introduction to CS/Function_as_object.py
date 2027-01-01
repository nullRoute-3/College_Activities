def process_grades(grades,decending = False):
  grades = grades.copy()
  passing_grades = [grade for grade in grades if grade >= 75]
  grades_percentage = [grade*1.0 for grade in passing_grades]
  if decending:
    grades_percentage.sort()
    grades_percentage.reverse()
  return grades_percentage

grades = [90, 65, 85, 70, 100, 75]

print(process_grades(grades))

[90.0, 85.0, 100.0, 75.0]

print(process_grades(grades, True))

[100.0, 90.0, 85.0, 75.0]