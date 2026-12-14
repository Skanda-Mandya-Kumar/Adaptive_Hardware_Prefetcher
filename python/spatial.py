from collections import OrderedDict
class Spatial:
    def __init__(self,entries=64,region=16):
        if min(entries,region)<1:raise ValueError("geometry")
        self.entries=entries;self.region=region;self.patterns=OrderedDict();self.active=None
    def observe(self,pc,line):
        region,offset=divmod(line,self.region)
        if self.active and self.active[0]!=region:
            _,key,mask=self.active;self.patterns[key]=mask;self.patterns.move_to_end(key)
            if len(self.patterns)>self.entries:self.patterns.popitem(last=False)
            self.active=None
        if self.active is None:self.active=(region,(pc,offset),0)
        r,key,mask=self.active;self.active=(r,key,mask|(1<<offset))
        return [r*self.region+i for i in range(self.region) if i!=offset and self.patterns.get(key,0)&(1<<i)]
