from abc import abc, abstractmethod

from main0 import dog  
class animal(abc):
    def __init__(self, name, habitat):
        self.name= name
        self.habitat = habitat

    @abstractmethod
    def speak(self):
        pass

    class dog(animal):
     def __init__(self,name,habitat,breed)
        super().__init__(name,habitat)
        self.breed=breed


    def speak(self):
       print(f"{self.name} says Woof!")

d=dog*("bunny","forest","labrador")
d.speak()