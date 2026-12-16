num=int(input("Please enter a number: "))
#Temp so that the reverse doesn't affect the num
temp=num
reverse=0
while temp>0:
    digit=temp%10
    reverse=reverse*10+digit
    temp //=10
print("The reverse of your amazing number",num,"is",reverse)
