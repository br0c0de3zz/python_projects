import requests as r
name = input("what is the artist you want to look for: ")
url = f"https://itunes.apple.com/search?term={name}&entity=album"
jawab = r.get(url)
data = jawab.json()
count=data["resultCount"]
print(f"the search returned {count} result")
for i in data["results"]:
    artist = i["artistName"]
    album = i["collectionName"]
    tracks = i["trackCount"]
    print(f"artist: {artist} - album : {album} - track count: {tracks}")