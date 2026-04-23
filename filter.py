#Filter function

#Filter performing with lambda function

l=[12,43,13,35,56,44,43]
print(tuple(filter(lambda n:n-44,l)))

print(tuple(filter(lambda n:n-12,l)))



# even numbers
l=[12,43,13,35,56,44,43]
print(tuple(filter(lambda n:n%2==0,l)))

#odd numbers
print(tuple(filter(lambda n:n%2!=0,l)))
