# while loop
'''counter=0
while counter<=5:
    print(counter)
    counter+=1'''
# for loop
'''for counter in range(0,6,2):
    print(counter)'''

# infinite loop
'''while True:
    print('infinity')
    break// using ctrl+c'''

# keep rolling the dice until you get multiple of 6
'''import random
while True:
    dice=random.randint(1,6)
    if(dice%6==0):
        print(dice)
        break
    else:
         print("keep rolling")'''

'''even_number=[]
odd_number=[]
n=int(input("enter the range"))
for a in range(1,200):
 if(a%2==0):
    even_number.append(a)
else:
    odd_number.append(a)
print(even_number)
print(odd_number)'''

# even_number=[]
# n=int(input('enter the range'))
# for a in range(2,n,2):
#    if(a%2==0):
#     even_number.append(a)
#     print(even_number)

    # list_var=list('1 2 3 4 5 6 7 8 9 10')
    # for var in list_var:
    #   print(var)

# find missing number

# list_var=list('1234689')
# missing_element=[]
# counter=1
# for var in list_var:
#     if(counter!=int(var)):
#         missing_element.append(counter)
#         counter+=1
#     counter+=1
# print(missing_element)

# standard_list=[]
# for i in range(1,10):
#     standard_list.append(i)
#     given_list=list('12346789')
#     print(given_list)

# list comprihension
'''standard_list=[  i for i in range(1,10)]
missing_list=[]
given_list=[int(i) for i in list('1234589')]
for var in standard_list:
    if var not in given_list:
        missing_list.append(var)
    print(missing_list)'''
    



