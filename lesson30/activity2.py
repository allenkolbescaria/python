from abc import ABC, abstractmetod
class Animal(ABC):
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("i can walk and run ")
class Snake(Animal):
    def move(self):
        print("i can crawl ")
R=Human()
R.move()
k=Snake()
k.move()