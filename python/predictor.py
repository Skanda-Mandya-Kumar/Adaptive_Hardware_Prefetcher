class Stride:
    def __init__(self,entries=64):
        if entries<1:raise ValueError("entries")
        self.table=[None]*entries
    def observe(self,pc,line,degree=2,distance=1):
        i=(pc>>2)%len(self.table);old=self.table[i]
        if old is None or old[0]!=pc:self.table[i]=(pc,line,0,0);return []
        _,last,stride,conf=old;delta=line-last
        conf=min(3,conf+1) if delta==stride and delta else 0
        self.table[i]=(pc,line,delta,conf)
        return [line+delta*j for j in range(distance,distance+degree) if line+delta*j>=0] if conf>=1 else []
def next_line(line,degree=1,distance=1):return list(range(line+distance,line+distance+degree))
