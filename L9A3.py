num=int(input("Please enter a number: "))

sum=0

temp=num

while temp>0:
    digit=temp % 10
    sum=sum+digit**3
    temp=temp//10

if num==sum:
    print("Your number is a Armstrong number")
else:
    print("Your number is not a Armstrong number, sorry to dissapoint")