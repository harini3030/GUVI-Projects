'''lst=[1,2,3,4,5]
for i in lst:
    print(i*2)
'''
'''
lst=[1,2,3]
s=0
for i in lst:
    s=s+i
print(s)
'''
'''
lst=[1,2,3,4,5]
s=1
for i in lst:
    s=s*i
print(s)
'''
'''
for i in range(2,21,2):
    print(i)
'''
'''
for i in range(19,0,-2):
    print(i)
'''
'''
i=0
while i<5:
    print("Hi")
    i=i+1
'''
'''
i=19
while i>0:
    print(i)
    i=i-2
'''
'''
lst=[3,5,4,2,7]
for i in lst:
    if i%2==0:
        continue
    else:
        print(i)
'''
'''
s="An avacado becomes an apple"
for i in s:
    print(i)
'''
'''
s="An avacado becomes an apple"
c=0
for i in s:
    if i=='A' or i=='a':
        c+=1
print(c) 
'''
'''
lst=[3,4,2,1,5,3]
lst.append(20)
print(lst)
lst.extend([4,5,3])
print(lst)
lst.insert(0,1000)
print(lst)
lst.remove(1000)
print(lst)
lst.pop()
print(lst)
lst.pop(0)
print(lst)
lst.clear()
print(lst)
'''
'''
tup=(4,5,2,1,7,1)
print(tup)
print(tup.count(1))
print(tup.index(7))
'''
'''
s1={1,2,3}
s2={2,3,4}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.symmetric_difference(s2))
print(s1.difference(s2))
print(s2.difference(s1))
s1.add(4)
print(s1)
s1.remove(4)
print(s1)
'''

d1={'a':'apple','b':'ball'}
d1['b']='banana'
print(d1)
print(d1.keys())
print(d1.values())
print(d1.items())
d1.update({'a':'ace'})
print(d1)
d1.update({'c':'cat'})
print(d1)
d1.popitem()
print(d1)


