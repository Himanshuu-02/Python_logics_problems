#here we check the number of vowel in the string
word= str(input ("Enter word according toyour choice:"))
count=0
for ch in word:   
    if ch.lower() in "aeiou":
        count+=1 
print(count)