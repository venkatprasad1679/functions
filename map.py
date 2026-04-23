#map function

#normal function with map

def add(n):
    return n+100
l=[10,30,44,55,30]
print(tuple(map(add,l)))


# lambda function with map

print(tuple(map(lambda n:n+100,l)))
print(tuple(map(lambda n:n*100,l)))
print(tuple(map(lambda n:n-10,l)))



#collection data types with mapping(coverting one datatype to another data type)

#converting string into integers

s='1 34 40 60 17 20'
print(list(map(int,s.split())))

#list into tuple
s=[1, 34, 4, 6, 7, 2]
p=tuple(map(lambda n:n*2,s))
print(p)  

# from input with map
s=input()
print(tuple(map(int,s.split())))
