def isprime(n):
    if n>1:
        for i in range(2,n//2+1):
            if n%i==0:
                return False
        else:
            return True
    else:
        return False
        
def reverse(n):
    rev=0
    while n>0:
        rem=n%10
        rev=rev*10+rem
        n//=10
    return rev


def paliprime(ll,ul):
    for i in range(ll,ul+1):
        rev=reverse(i)
        if isprime(i) and i==rev:
            print(i)

paliprime(10,20)
                
