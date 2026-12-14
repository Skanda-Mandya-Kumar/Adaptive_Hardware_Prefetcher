from collections import OrderedDict
class Cache:
    def __init__(self,sets=64,ways=4):
        if min(sets,ways)<1:raise ValueError("geometry")
        self.sets=[OrderedDict() for _ in range(sets)];self.ways=ways
    def contains(self,line):return line in self.sets[line%len(self.sets)]
    def access(self,line):
        s=self.sets[line%len(self.sets)]
        if line not in s:return False,False
        pref=s[line];s[line]=False;s.move_to_end(line);return True,pref
    def fill(self,line,pref=False):
        s=self.sets[line%len(self.sets)]
        if line in s:return None
        evicted=s.popitem(last=False) if len(s)==self.ways else None
        s[line]=pref
        if pref:s.move_to_end(line,last=False)
        return evicted
