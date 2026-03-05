set1={'hello','python','sql','red','orange'}

"""
add()--->add the value into the set
update()-->add values from one set to another set and its modifies the original set itself.
remove()--->it will remove the specific element from the set if it avialable otherwise throws error.
discard()--->it will also remove the specific element from the set if it available otherwise nothing will do.
pop()--->to remove random element from the set
union()---> used to join multiple sets.
|---> to apply union operation between multiple  sets.


in union method we can join set with either list or table also and returns  set only finally.
but if we use |,we can join only setsbut not any other type object.

difference()--->shows different value from set1 by comparing with set2
""" 

set1={1,2,3,4,'hi'}
set2={4,5,6,2,'hi'}
set3={7,8,9,'hi'}

op=set1.intersection(set2,set3)
#op=set1&set2&set3
print(op)


#op=set1.union(set2,set3)
#op=set1|set2|set3
#list1=('op','1p','qp')
#op=set1.union(set1,set2,set3,list1)
#op=set1|set2|set3|list
#print(op)


set1.remove('sql')
print(set1)


set1.discard('sql-lite')
set1.pop()
print(set1)
set1.add('biryani')
print(set)


set2=('pineapple','mango','grapes')

set1.update(set2)
print(set1)