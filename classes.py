class person():
    def __init__(self,name):
        self.name = name

# hunter = person('Phantom')
# print('Name of the hunter is: ', hunter.name)
# print
# (hunter)

class doctor(person):
    def __init__(self, name):
        self.name= 'Dr.' + name
    def speak(self):
        print('I have a God complex')

doc= doctor('Parth')
# print(doc.name)
# doc.speak()

class email(person):
    def __init__(self, name, emailid):
        super().__init__(name)
        self.emailid= emailid

dude= email('Dhruv', 'dhruv@singh.com')
# print(dude.name)
# print(dude.emailid)

class circle():
    def __init__(self, radius):
        self.radius = radius
    @property
    def area(self):
        return 3.14 * self.radius * self.radius 

c = circle(5)
print(c.area)
