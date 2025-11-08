#here we do the summ of all the number
number = int(input("Enter a number: "))
str_num= str(number)
sum=0
for ch in str_num:
    digit= int(ch)
    sum+= digit
print("The sum of digits in", number, "is", sum)

