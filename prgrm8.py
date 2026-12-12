class myclass:
    def addtwono(self,a,b):
        c=a+b
        return c
x=int(input("Enter a digit:"))
y=int(input("Enter a digit:"))
my=myclass()
z=my.addtwono(x,y)
print(z)
