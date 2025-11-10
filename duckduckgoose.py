class kahawat():
    def __init__(self, name, quote):
        self.name = name
        self.quote = quote
    def who(self):
        return self.name
    def saywhat(self):
        return self.quote

class ask(kahawat):
    def saywhat(self):
        return self.quote + '?'

class ailaan(kahawat):
    def saywhat(self):
        return self.quote.upper() + '!'

ceo = kahawat('Dhruv', "Goa is on")
evs = ask('Bittu', "Are you sure Goa is on")
director = ailaan('Kittu', "No Goa only 'Do premi?'")

print(ceo.who(),  'says:', ceo.saywhat())
print(evs.who(),  'says:', evs.saywhat())
print(director.who(), 'says:', director.saywhat())
