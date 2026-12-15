string=input("Please enter a string(word): ")

char=input("Please enetr a letter from the alphabet: ")

i=0
count=0

while i<len(string):
    if string[i]==char:
        count=count+1
    i=i+1
print("Your string",string,"has",count,"lots of",char)