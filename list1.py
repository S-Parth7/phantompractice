# years_list=[2001,2002,2003,2004,2005]
# things= ['mozzarella', 'cinderella', 'salmonella']
# things[1]= things[1].capitalize()
# things[0]= things[0].upper()

# del things[2]
# print(things)

# surprise= ['Groucho', 'Chico', 'Harpo']
# surprise[2]= surprise[2].lower()[::-1].capitalize()
# print(surprise)

# e2f= {'dog': 'chien', 'cat': 'chat', 'walrus': 'morse'}
# print(e2f['walrus'])
# f2e= {}
# for e, f in e2f.items():
#    f2e[f]= e 
# print(f2e)
# print(f2e['chien'])

# eng= set(e2f.keys())
# print(eng)

# life= {'animals': {'cats': {'Henri', 'Grumpy', 'Lucy'}, 'octopi': {}, 'emus': {} }, 'plants': {}, 'other': {} }
# print(life.keys())
# print(life['animals'].keys())
# print(life['animals']['cats'])


# name = 'Parth', 'Dhruv', 'Bittu'
# nick = 'Phantom', 'Skywalker', 'Badmass'
# tags= dict(zip(name, nick))
# print(tags.items())

# current=0
# while current<=len(name)-1:
#     print(name[current], 'aka', nick[current])
#     current+=1

# list_num= list(range(1,6))
# print(list_num)
# ln=[number for number in range(1,11)]
# print(ln)

# l= [number for number in range(1,6) if number%2 !=0]
# print(l)

# row= range(1,4)
# col= range(1,3)
# cells= [(r,c)for r in row for c in col]
# for cell in cells:
#     print(cell)

# word= 'badmassi'
# letter_count= {letter : word.count(letter) for letter in set(word)}
# print(letter_count)

# def gali_de():
#     return'chutiya'
    
# print(gali_de())

# def factorial(n):
#     if n==0:
#         return 1
#     else:
#         a=1
#         for i in range(1,n+1):
#            a=a*i
#         return a
# print(factorial(5))

# def prices(tshirt, pants, shorts):
#     return {'Tshirt': tshirt, 'Pants' : pants, 'Shorts': shorts, 'Total': tshirt+pants+shorts}
# a = int(input(print("Enter price of tshirt: ")))
# b = int(input(print('Enter the price of pants: ')))
# c = int(input(print('Enter the price od shorts: ')))
# print(prices(a,b,c))

# def adding(a,b):
#     return a+b
# print(adding(3,4))


# class Badmashi:
#     def __init__(self, a):
#         self.a = a
#     def __call__(self):
#         print(f"Callable was called! {self.a}")
#         return 0

# while True:
#     lol = input("> ")
#     var = Badmashi(a=lol)
#     print(id(var), var())

# def listform(arg):
#     result=[]
#     result.append(arg)
#     return result
# print(listform('abc'))

# def positions(a,b,c,*args):
#     print(a)
#     print(b)
#     print(c)
#     print('remaining arguments tuple: ', args)
# positions(3,2,1,'boom', 'pow')


# def key_args(**kwargs):
#     print('keyword arguments: ', kwargs)
# key_args(a='a1', b='b1', c='c1')

# def echo(anything):
#     'Repeat the input'
#     print(anything, ' ', anything)
#     return 0
# print(echo('something'))

# def perform_something(func, a1, a2):
#     func(a1, a2)
# def add_args(a,b):
#     print(a+b)
# perform_something(add_args, 5, 6)

# def adding(*args):
#     print(sum(args))
# def use_positions(func, *args):
#     func(*args)
# use_positions(adding, 1,2,3,4,5,6)

# def outer(quote):
#     def inner(saying):
#         return print('Jay Shree', saying)
#     return inner(quote)
# outer('Ram!!')

# def shout(words, func):
#     for word in words:
#         print(func(word))
# say=['lol', 'hey', 'no','yes']
# shout(say, lambda word: word.upper() + '!')

# a= [3,2,1,0]
# for i in a:
#     print(i)

# list_a= list(range(0,11,2))
# print(list_a)

# titles = ['Creatur of Habbit', 'Crewel Fate']
# plots = ['A nun turns to a monster', 'A haunted yarn shop']
# d = dict(zip(titles, plots))
# print(d)

# import sys
# print('Program arguments: ', sys.argv)

# position = 'forward'
# def check_namespace():
#     global position
#     print(position)
#     position= 'midfielder'
#     print(position)
# check_namespace()
# print(position)
# print(globals())

# l= [1,2,3,5]
# a= int(input('enter position: '))
# try:
#     print(l[a])
# except:
#     print('Need position between 0 and ', len(l)-1, ' but got ', a)

# def get_odd(first, last):
#     num= first
#     while num <= last:
#         if num % 2 == 1:     
#             yield num
#         num+=1
# ranger= get_odd(1,10)
# count=1
# for i in ranger:
#     print(i)
#     count +=1

import time

def test(func):
    def head_foot(*args, **kwargs):
        print('Start')
        t1= time.time_ns()
        func(*args, **kwargs)
        t2= time.time_ns()
        print('end')
        runtime = t2-t1
        print('runtime in nanoseconds: ', runtime)
    return head_foot
@test
def sum(a,b):
    return print(a+b)
sum(3,4)

