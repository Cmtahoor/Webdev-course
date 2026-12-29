class Playlist :
    def __init__(self, name, genre):
        self.name = name 
        self.genre = genre

        self.songs = []

    def add_song(self, song): 
        if song == "": 
            print("Song name cannot be empty.")
        self.songs.append(song) 
        print("added")  

    def remove_song(self,song):
        if song in self.songs:
            self.songs.remove(song)
            print("removed")
        else:
            print(f"'{song}' is not in the playlist.")     

    def display(self): 
         print (len(self.songs))
         number = 1
         for song in self.songs: 
             print(song,number)
             number = number +1

    def __del__(self):
     print("object is useless")

my_playlist =   Playlist("Road Trip Mix", "Pop")

while True:
    choice = input("Choice: ").strip()
    if choice == "1": 
       m = input("Song name: ").strip()
       my_playlist.add_song(m)
    elif choice == "2": 
        m = input("Song name: ").strip()
        my_playlist.remove_song(m)
    elif choice == "3":
        my_playlist.display() 
    elif choice == "4":
          del my_playlist
    else:
      print("Please type 1, 2, 3 or 4.")

   