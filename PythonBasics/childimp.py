from OOPS import Calculator


class ChildImp(Calculator):
     num2= 200

     def __init__(self):
        Calculator.__init__(self,2,8)

     def calc(self):
         return self.num2 + self.add()

obj = ChildImp()
print(obj.calc())
