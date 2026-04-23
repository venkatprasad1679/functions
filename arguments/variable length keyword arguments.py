def add(** kwargs):
    print(kwargs)
    sum=0
    for i in kwargs:
        sum+=kwargs[i]
    print(sum)

add(x=10,y=20,z=30)
add(a=5,b=20)



#using string

def display(** kwargs):
    print(kwargs)

display(name='prasad',age=20)
