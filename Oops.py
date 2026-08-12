class temp():
    # class variable
    a=0
    def __init__(self):
        print("This is init")
    # @classmethod
    # def setatovalue(cls,valuea):
    #     cls.a=valuea
    def setatovalue(self,valuea):
        temp.a=valuea
    def just(self):
        # instance variable
        self.b=0
    def usingkwargs(self,**kwargs):
        print(kwargs['name'])
        print(kwargs['age'])
a=temp()
a.usingkwargs(name='raman',age=22)
a.setatovalue(2)
print(a.a)