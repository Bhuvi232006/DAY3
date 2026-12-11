num = int(input("enter a number"))
temp = num
r = 0
while temp > 0:
    d = temp % 10
    r = r * 10 + d
    temp = temp // 10
if num == r:
    print("pallindrome")
else:
    print("not a pallindrome")
    

