# dictionary_value={
#     'apple':'red',
#     'mango':'yellow'
# }
# print(type(dictionary_value))
# print(dictionary_value['apple'])

# fruit_dictionary={}
# n_fruits=int(input('enter how many fruits to register:'))
# for i in range(n_fruits):
#     fruit_name=input(f'enter name of{i+1} fruits:')
#     fruit_color=input(f'enter name of {fruit_name}color:')
#     fruit_dictionary[fruit_name]=fruit_color
# print(fruit_dictionary)


# fruits=['apple','banana','mango','strawberry']
# colors=['red','yellow','yellow','red']

# for i, j in zip(fruits,colors):
#     print(i,j)

# dictionary_value=dict(zip(fruits,colors))
# print('\n')
# print(dictionary_value)

# WAP to create a dictionary which holds students and their aggregate percentage in key and value respectively
# test case1:
#  Enter the name of any students and his percentage will be shown
# test case2:
#  handle when two students have same name as well
# test case3:
# include 2 percentage 1 academic percentage and another attendence percentage 

# students={}
# n_students=int(input('enter number of students to be stored:'))
# for i in range(n_students):
#     student_name=input(f'enter{i+1} student name:')
#     students[student_name]=input(f"enter{student_name}'s percentage:")
#     print(students)

#     searched_student=input('enter student name to searched:')
# if searched_student in students.keys():
#      print(students[searched_student])
# else:
#      print('student not found')


# students=['ram','hari','ram','sita']
# dup={x for x in students if students.count(x)>1}
# print(dup)
# print(len(dup))
# y=list(students)


#test case2
'''n_students=int(input('enter number of students:'))
names=[]
scores=[]
for i in range(n_students):
     names.append(input(f'enter name of{i+1} student:'))
     scores.append(input(f'enter scores of {names[i]}:'))
     print(names)
     new_list=[]
     dup_list=[]
     for var in names:
         if var not in new_list:
             new_list.append(var)
         else:
             dup_list.append(var)

     print(dup_list)

     counter=1
     for idx in range(len(names)):
         if names[idx] in dup_list:
             names[idx]=names[idx]+str(counter)
             counter+=1

         print(names)
         student_information=dict(zip(names,scores))
         student_information'''




 






   
