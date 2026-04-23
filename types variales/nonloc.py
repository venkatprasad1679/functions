def outer():
    a=10
    print('outer  started',a)
    def inner():
        nonlocal a
        print('inner',a)  
        a-=5    #after modification 
        print('after modification',a)
    inner()
    print('outer ended',a)
outer()
