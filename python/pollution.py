from cache import Cache
class Pollution:
    def __init__(self,sets=64,ways=4):
        self.shadow=Cache(sets,ways);self.extra=0;self.saved=0
    def observe(self,line,actual_hit):
        hit,_=self.shadow.access(line)
        if not hit:self.shadow.fill(line)
        self.extra+=int(hit and not actual_hit);self.saved+=int(actual_hit and not hit)
