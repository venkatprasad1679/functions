#Finding the max number using Reduce fuction

l=[1,3,5,16,7,4,10]
import functools
print(functools.reduce(lambda x,y:x if x>y else y,l))


# Finding the min number using Reduce fuction

t=[1,2,4,6,45,32,20]
import functools
print(functools.reduce(lambda x,y:x if x<y else y,t))


#Summ of numbers in list using Reduce

l=[1,3,5,16,7,4,10]
import functools
print(functools.reduce(lambda x,y:x+y,l))



#Flatten the give list using Reduce

l=[[12,33,34],[36,55,4],[40],[53]]
import functools
print(functools.reduce(lambda x,y:x+y,l))


#reverse string using Reduce

s='prasad is a good boy'
import functools
print(functools.reduce(lambda x,y:y+x,s))
