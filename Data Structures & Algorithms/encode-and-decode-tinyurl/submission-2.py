class Solution:
    def __init__(self):
        self.ids = {}
        self.lastId = 0
    def encode(self, longUrl: str) -> str:
        self.ids[self.lastId] = longUrl
        short_urtl = "http://tinyurl.com/" + str(self.lastId) 
        self.lastId += 1
        return short_urtl
        
    def decode(self, shortUrl: str) -> str:
        givenId = int(shortUrl.split('/')[-1])
        return self.ids[givenId]

        
