#here we reverse a string which is given by the user
word= input("Enter the word which you want to be reverse")
rev=""
for ch in word:
    rev=ch+rev
print(rev)