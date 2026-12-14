class Adaptive:
    def __init__(self,window=128):
        if window<1:raise ValueError("window")
        self.window=window;self.degree=2;self.distance=1;self.previous=(0,0,0,0)
    def update(self,accesses,issued,useful,late,unused,pressure):
        if accesses%self.window:return
        old=self.previous;self.previous=(issued,useful,late,unused)
        n,u,l,w=[a-b for a,b in zip(self.previous,old)]
        if pressure>.75 or (w>=8 and u+l<w):self.degree=max(1,self.degree-1)
        elif n>=8 and u+l>=.6*n:self.degree=min(8,self.degree+1)
        if l>u and pressure<.5:self.distance=min(8,self.distance+1)
        elif w>u:self.distance=max(1,self.distance-1)
