a,b= map(int, input().split())
carry=0
ans=0
f=1
while a>0 or b>0:
    d1= a%10
    d2= b%10
    d= (d1+d2+carry)%10
    carry= (d1+d2+carry)//10
    ans= d*f+ans
    a//=10
    b//=10
    f*=10
if carry>0:
    ans= carry*f+ans
print(ans)
