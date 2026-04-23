def isprime(n):
    if n>1:
        for i in range(2,n//2+1):
            if n%i==0:
                return False
        else:
            return True
    else:
        return False



        
def primenumbers(ll,ul):
    for i in range(ll,ul+1):
        if isprime(i):
            
            print(i)

primenumbers(10,20)
    
