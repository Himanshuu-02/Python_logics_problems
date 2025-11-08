#Here we check the max value through the llist
number=[2,45,64,3,4,5,66,434]
max_num=number[0]
for num in number:
    if num> max_num:
        max_num=num
print(max_num)
print(max(number)  )      