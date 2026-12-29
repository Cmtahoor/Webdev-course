from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self,name,habitat):
        self.name = name
        self.habitat = habitat

    def display(self):
        print(self.name,self.habitat) 
          
    @abstractmethod
    def speak(self):
        pass

class parrot(Animal):
    def __init__(self, name, habitat, phrase):
        Animal.__init__(self,name, habitat)
        self.phrase = phrase

    def speak(self):
        print(self.name,"spaeks",self.phrase)   

parrot1 = parrot("chakor","mountains","food")
parrot1.display()
parrot1.speak()

