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

