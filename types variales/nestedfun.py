def outer():
    print('outer  function started')
    def inner():
        print('inner function started')
        print('inner function ended')
    inner()
    print('outer function ended')
outer()
        
