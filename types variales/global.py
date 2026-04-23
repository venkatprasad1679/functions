a=10
s='hai'
def display():
    x=50
    print(x)
    global a
    print(a)
    a-=5    #modify in side function
    print('after modification of ',a)
    print(s)
display()
print('in main space',a)

    
