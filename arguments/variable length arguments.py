#values passed
def add(* args):
    print(args)

add(1,2,3,4,5)


#using for loop

def add(* args):
    print(args)
    sum=0
    for i in args:
        sum+=i
    print(sum)

add(10,20,30)


# numbers sum
def add(* args):
    print(sum(args))

add(1,2,3,4,5)
