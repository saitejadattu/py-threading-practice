class ThisIsCustomError(Exception):
    pass

class Chai:
    def __init__(self, num):
        self._num = num

    @property
    def num(self):
        return self._num + 2
    
    @num.setter
    def num(self, num):
        if 1 < num < 6:
            self._num = num
        else:
            raise ThisIsCustomError("custom value error")

Jum = Chai(5)
Jum.num = 7
print(Jum.num)