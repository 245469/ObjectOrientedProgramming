# class definition
class Song:
   def __init__(self, title, artist, album, year):
      self.artist = artist
      self.title = title
      self.album = album
      self.year = year
   def __str__(self):
      return (f'Performer: {self.artist}\n'
              f'Title:     {self.title}\n'
              f'Album:     {self.album}\n'
              f'Year:      {self.year}')

# object creation
song1 = Song("Wasted Years", "Iron Maiden", "Somewhere in Time", 1986)
song2 = Song("The Trooper", "Iron Maiden", "Piece of Mind", 1983)

## object usage
print(song1)
print()
print(song2)