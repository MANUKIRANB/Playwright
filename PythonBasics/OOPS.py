class Calculator:
    num = 100
    def __init__(self,a,b):
        self.firstnumber = a
        self.lastnumber = b
    def getData(self):
        print("I am now calling this method")

    def add(self):
        return self.firstnumber+self.lastnumber+self.num
    def sub(self):
        return self.firstnumber-self.lastnumber
    def mul(self):
        return self.firstnumber*self.lastnumber
    def div(self):
        return self.firstnumber/self.lastnumber
obj=Calculator(4,2)
obj.getData()
print(obj.add())

