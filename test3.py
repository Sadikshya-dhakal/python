students= {}
n_students=int(input('enter number of students:'))
name=[]

for i in range(n_students):
     
     name.append(input(f'enter name of{i+1} student:'))
     academic_percentage=float(input(f'enter academic_percentege of{i+1} student:'))
     aggregate_percentage=float(input(f'enter aggregrate_percentage of {i+1}:'))
     students[f'student{i+1}']=[academic_percentage,aggregate_percentage]
     
     

for student, percentages in students.items():
    academic_percentage = percentages[0]
    attendance_percentage = percentages[1]
    aggregate_percentage = (academic_percentage + attendance_percentage) / 2
    students[student] = aggregate_percentage
    students[student]=academic_percentage

  
for student, aggregate_percentage in students.items():
    print(f"{name} - Aggregate Percentage: {aggregate_percentage}%")

for student, academic_percentage in students.items():
    print(f'{name} - Academic_percentage:{academic_percentage}%')