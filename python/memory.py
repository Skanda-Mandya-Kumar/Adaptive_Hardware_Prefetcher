class Memory:
    def __init__(self,latency=80,transfer=4,entries=16,reserve=4):
        if min(latency,transfer,entries)<1 or not 0<=reserve<entries:raise ValueError("memory")
        self.latency=latency;self.transfer=transfer;self.entries=entries;self.reserve=reserve;self.pending={};self.link_free=0
    def request(self,line,now,pref):
        if line in self.pending:return self.pending[line][0]
        if len(self.pending)>=self.entries-(self.reserve if pref else 0):return None
        start=max(now,self.link_free);self.link_free=start+self.transfer
        ready=self.link_free+self.latency;self.pending[line]=(ready,pref);return ready
    def complete(self,now):
        done=sorted((ready,line,pref) for line,(ready,pref) in self.pending.items() if ready<=now)
        for _,line,_ in done:del self.pending[line]
        return done
