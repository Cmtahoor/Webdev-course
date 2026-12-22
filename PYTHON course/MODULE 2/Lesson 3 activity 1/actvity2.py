class Parrot:
     species = "bird"
     def __init__(self, name, age):
          self.name = name
          if age < 0:
               self.age=0
          else:
           self.age = age

parrot_name = input("Name of the first parrot? ") 
blu = Parrot(parrot_name, 10)
ghost = Parrot("Ghost", -3)
print(blu.name,blu.age)
print(ghost.name,ghost.age)