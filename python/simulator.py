from cache import Cache
from memory import Memory
from predictor import Stride,next_line
from adaptive import Adaptive
def simulate(trace,mode="adaptive",sets=64,ways=4,latency=80,transfer=4,entries=16):
    if mode not in ("none","next","stride","adaptive"):raise ValueError("mode")
    c=Cache(sets,ways);m=Memory(latency,transfer,entries,min(4,entries-1));p=Stride();a=Adaptive()
    s=dict(accesses=0,hits=0,misses=0,issued=0,useful=0,late=0,unused=0,demand_requests=0,stall_cycles=0,filtered=0,throttled=0)
    now=0;claimed=set()
    def advance(t):
        nonlocal now
        now=t
        for _,line,pref in m.complete(t):
            ev=c.fill(line,pref and line not in claimed);claimed.discard(line)
            if ev and ev[1]:s["unused"]+=1
    for cycle,pc,address in trace:
        if min(cycle,pc,address)<0:raise ValueError("trace")
        advance(max(now,cycle));line=address//64;s["accesses"]+=1
        hit,pref=c.access(line)
        if hit:s["hits"]+=1;s["useful"]+=int(pref)
        else:
            s["misses"]+=1;start=now
            if line in m.pending:
                if m.pending[line][1] and line not in claimed:s["late"]+=1;claimed.add(line)
                ready=m.pending[line][0]
            else:
                ready=m.request(line,now,False)
                while ready is None:
                    advance(min(v[0] for v in m.pending.values()));ready=m.request(line,now,False)
                s["demand_requests"]+=1
            advance(ready);c.access(line);s["stall_cycles"]+=now-start
        degree=a.degree if mode=="adaptive" else 2
        candidates=p.observe(pc,line,degree,a.distance if mode=="adaptive" else 1)
        if mode=="next":candidates=next_line(line,degree)
        if mode=="none":candidates=[]
        for x in candidates:
            if x//64!=line//64 or c.contains(x) or x in m.pending:s["filtered"]+=1;continue
            if m.request(x,now,True) is None:s["throttled"]+=1
            else:s["issued"]+=1
        if mode=="adaptive":a.update(s["accesses"],s["issued"],s["useful"],s["late"],s["unused"],len(m.pending)/m.entries)
    s["cycles"]=now;s["degree"]=a.degree;s["distance"]=a.distance
    return s
