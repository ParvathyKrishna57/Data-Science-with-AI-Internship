class myclass:
    def __init__(self,p,q):
        self.m=p
        self.n=q
        
    def addtwono(self):
        c=self.m+self.n
        return c
x=int(input("Enter a digit:"))
y=int(input("Enter a digit:"))

my=myclass(x,y)
z=my.addtwono()
print("Sum is :" ,z)
