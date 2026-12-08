import string,random
class Cipher:
    def __init__(self, key=None):
        if key==None:
            chars=string.ascii_letters
            key=''.join(random.choices(chars, k=random.randint(0,100)))
        self.key=key.lower()
        self.okey=list(self.key)
        for i in range(0,len(self.okey)): 
            self.okey[i]=(ord(self.okey[i])-97)
        

    def encode(self, text):
        self.text=list(text)
        while len(self.okey)<len(self.text):
            self.okey+=self.okey[:]
        for i in range(0,len(self.text)):
            letter=self.text[i]
            if ord(letter)+self.okey[i]>122:
                self.okey[i]-=26
            self.text[i]=chr(ord(letter)+self.okey[i])
            

        return ''.join(self.text)
        pass

    def decode(self, text):
        self.text=list(text)
        while len(self.okey)<len(self.text):
            self.okey+=self.okey[:]
        for i in range(0,len(self.text)):
            letter=self.text[i] 
            if ord(letter)-self.okey[i]<97:
                self.okey[i]-=26
            self.text[i]=chr(ord(letter)-self.okey[i])
            

        return ''.join(self.text)
        pass
