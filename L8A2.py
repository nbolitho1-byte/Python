string=input("Please enter a word for us to reverse it: ")

string2=('')
for i in string:
    string2=i+string2
print("Your original string is", string)
print("The reversed string is", string2)