'''
function has 2 parts
1.defination
2.call
'''
# non return type function
# def function_name(a):
#     print(a)

# z=function_name('hello world!')
# print(z)//non return type function
    

# return type function
# def return_type_function(a):
#     return a*5
# output_from_function=return_type_function(10)
# print(output_from_function)

# 2 inputs 2 outputs

# def two_inputs_two_outputs(a,b):
#     return a*5,b*6

# output_1,output_2=two_inputs_two_outputs(1,2)
# print(output_1,output_2)

# output_3=two_inputs_two_outputs(1,2)
# print(output_3)


'''
WAP to have a function named multipication_table that takes 2 arguments multipication_number and multipication_upto display 
multipication table for the multipication number from 1 to till multipication_upto
'''

# def multipication_table(multipication_number,multipication_upto):
#     print(multipication_number,multipication_upto)

#     for number in range(multipication_upto+1):
#         print(f' {multipication_number}x{number} ={multipication_number*number}')

# multipication_table(5,10)


'''
write a function named even_checker which represent 1 argument checks if its even if even return true else return false'''

# def even_checker(a):

#     if(a%2==0):
#      return True
#     else:
#        return False
    
# num=int(input('enter number:'))
# output_of_function=even_checker(num)
# print(output_of_function)

''' how to set default values in function'''

# def complex_function(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8):
#     print(a,b,c,d,e,f,g,h)

# complex_function(a=1,h=10)


# def multipication_table(multipication_number,multipication_upto):
#      print(multipication_number,multipication_upto)

#      for number in range(multipication_upto+1):
#          print(f' {multipication_number}x{number} ={multipication_number*number}')

# multipication_table(2,10)

''' Args and Kwargs'''

# def get_average(*args):
#     args=list(args)
#     return sum(args)/len(args)

# average_number=get_average(1,2,3,4,5)
# print(average_number)


# args

# def get_average(*args):
#     args=list(args)
#     print(f'original args: {args}')
#     args=args[0]
#     print(f'final args:{args}')
#     return sum(args)/len(args)

# all_numbers=input('enter all numbers seperated by comma:')
# print(f'original string:{all_numbers}')
# all_numbers=all_numbers.split(',')
# print(f'converting to list:{all_numbers}')
# all_numbers=[int(i)for i in all_numbers]
# print(f'converting to int list:{all_numbers}')
# average_number=get_average(all_numbers)
# print(f'average calculated as {average_number}')


''' kwargs'''

def complex_function_2(**kwargs):
    print(kwargs)

complex_function_2(student_name='s', student_maks=[10,20,30], attendence=50)
