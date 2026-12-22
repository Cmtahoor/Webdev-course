names = ["Aiden", "Paula", "Ricky", "Sonia", "Dan"]
print(names[1:4])

def kickout_student(names,name):
    if name in names:
     names.remove(name)
     print(names)
    else:
       print("name belongs to ghost")

kickout_student(names,"Ricky")

names.append("maria")

kickedout = input("who do you want to exile from class?")
kickout_student(names,kickedout)

names.sort()
print(names)

teacher = {"name":"Mr smith","subject":"python","experince":6}

teacher["experince"]= 6

teacher["room"] = "lab2"

teacher.pop("experince")
print(teacher)

roll_numbers =[1,2,3,4,5,6]

directory =dict(zip(roll_numbers,names))
print(directory)

roll = input("Roll look up")
roll = int(roll)
print(f"Roll{roll}")

def find_by_roll(directory,roll):
   for i in directory:
      if(i==roll):
       print(directory[i])
      else:
         print("value not found")


find_by_roll(directory,roll)