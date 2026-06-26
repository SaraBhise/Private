#class creation
class myClass:

    #private variabke
    __privateVar = 27;

#private method
    def __privMoth(self):
        print("I'm inside class myClass")

        #function to print value of private variable
    def hello(self):
        print("Private Variable value:",myClass.__privateVar)

#Object creation and metthod and method call
foo = myClass()
foo.hello()
foo._privMeth