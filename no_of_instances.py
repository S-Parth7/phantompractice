class A():
    count = 0
    def __init__(self):
        A.count +=1
    def declare(self):
        print('I\'m an A!')
    @classmethod
    def counter(cls):
        print('A has', cls.count, 'total objects')
    
easy_A = A()
crazy_A = A()
dazy_A = A()

A.counter()