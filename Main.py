class abc:
    def __init__(self,a):
        self.a=a
    def __it__(self,other):
        if (self.a<other.a):
            return "Object 1 is less than Object 2"
        else:
            return "Object 2 is less than Object 1"
obj1=abc(2)
obj2=abc(3) 
print(obj1.a,obj2.a) 