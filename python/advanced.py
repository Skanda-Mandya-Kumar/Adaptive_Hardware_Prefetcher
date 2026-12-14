from collections import OrderedDict,deque
class Markov:
    def __init__(self,entries=128):
        self.table=OrderedDict();self.entries=entries;self.last=None
    def observe(self,line):
        if self.last is not None:
            self.table[self.last]=line;self.table.move_to_end(self.last)
            if len(self.table)>self.entries:self.table.popitem(last=False)
        self.last=line
        return [self.table[line]] if line in self.table else []
class Delta:
    def __init__(self,entries=128):
        self.last=None;self.history=deque(maxlen=2);self.table=OrderedDict();self.entries=entries
    def observe(self,line):
        if self.last is None:self.last=line;return []
        d=line-self.last;self.last=line
        if len(self.history)==2:
            k=tuple(self.history);self.table[k]=d;self.table.move_to_end(k)
            if len(self.table)>self.entries:self.table.popitem(last=False)
        self.history.append(d);pred=self.table.get(tuple(self.history))
        return [line+pred] if pred is not None and line+pred>=0 else []
