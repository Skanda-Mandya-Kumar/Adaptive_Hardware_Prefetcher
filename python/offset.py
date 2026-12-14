from collections import deque
class BestOffset:
    def __init__(self,offsets=(1,2,4,8,-1,-2),window=64):
        self.offsets=offsets;self.window=window;self.recent=deque(maxlen=128);self.scores={x:0 for x in offsets};self.n=0;self.best=1
    def observe(self,line):
        for x in self.offsets:self.scores[x]+=int(line-x in self.recent)
        self.recent.append(line);self.n+=1
        if self.n%self.window==0:
            self.best=max(self.offsets,key=self.scores.get) if max(self.scores.values()) else 0
            self.scores=dict.fromkeys(self.offsets,0)
        return [line+self.best] if self.best and line+self.best>=0 else []
