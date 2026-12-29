class Student:
    school_name ="xyz"
    def __init__(self,name,age,grade):
        self.name = name
        self.age = age
        self.grade = grade
    def Getage(self):
        print(self.age)
    def Getname(self):
        print(self.name)

Student1 = Student("Dan",15,10)
Student2 = Student("Paul",15,10) 
Student1.Getage()  
Student2.Getname()  
print(Student1.school_name)
print(Student2.school_name)


class Playlist:
    def __init__(self, name, genre):
        self.name = name
        self.genre = genre


rock = Playlist("Rock Mix", "Rock")
study = Playlist("Study Beats", "Lo-fi")
print(rock.name, "|", study.name)


class Playlist:
    def __init__(self):
        print("__init__ is running")
        self.name = "My Mix"


p = Playlist()
print(p.name)


class BadPlaylist:
    songs = []                        # class variable: ONE list for every playlist

    def __init__(self, name):
        self.name = name


class GoodPlaylist:
    def __init__(self, name):
        self.name = name
        self.songs = []               # default attribute: a new list for each object


a, b = BadPlaylist("A"), BadPlaylist("B")
a.songs.append("Levitating")
print("Bad:  B has", b.songs)
c, d = GoodPlaylist("C"), GoodPlaylist("D")
c.songs.append("Levitating")
print("Good: D has", d.songs)


class Playlist:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print(f"__del__ runs for {self.name}")


mix = Playlist("Road Trip Mix")
copy = mix                            # a second name for the same object
del mix
print("after del mix: the object is still alive, copy is", copy.name)
del copy
print("after del copy")


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
        print("1. Birth:", self.name)

    def add_song(self, song):
        self.songs.append(song)
        print("2. Life: added", song)

    def __del__(self):
        print("3. Death:", self.name)


mix = Playlist("Road Trip Mix")
mix.add_song("Levitating")
del mix
print("End of program")
