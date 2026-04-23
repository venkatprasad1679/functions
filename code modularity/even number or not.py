def iseven(n):
    
        if n%2==0:
            return True
        else:
            return False

def evenum(ll,ul):
    for i in range(ll,ul+1):
        if iseven(i):
            print(i)
evenum(10,20)
            
