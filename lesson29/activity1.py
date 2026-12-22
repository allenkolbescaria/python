class myclass:
    _privatevar=27
    def __privmeth(self):
        print("i am inside my class ")
    def hello(self):
        print("private variable value ",myclass._privatevar)
foo=myclass()
foo.hello()
foo.__privmeth
