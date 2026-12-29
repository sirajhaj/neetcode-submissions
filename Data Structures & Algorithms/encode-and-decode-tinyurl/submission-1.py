class Solution:
    def __init__(self):
        self.encoded = {}
        self.ids = {}
        self.lastId = 0
    def encode(self, longUrl: str) -> str:
        if longUrl in self.encoded :
            return str(self.encoded[longUrl])
        self.lastId += 1
        self.ids[self.lastId] = longUrl
        self.encoded[longUrl] = self.lastId
        return str(self.encoded[longUrl])
        
    def decode(self, shortUrl: str) -> str:
        givenId = int(shortUrl)
        return self.ids[givenId]

        
