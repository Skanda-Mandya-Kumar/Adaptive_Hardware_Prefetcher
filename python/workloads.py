import random
def generate(kind,n=1000,spacing=8,seed=42):
    r=random.Random(seed)
    for i in range(n):
        if kind=="sequential":line=i
        elif kind=="reverse":line=n-i
        elif kind=="stride":line=i*4
        elif kind=="mixed":line=i if i<n//2 else r.randrange(n*4)
        elif kind=="random":line=r.randrange(n*4)
        elif kind=="streams":line=(i%4)*4096+i//4
        else:raise ValueError("workload")
        yield i*spacing,0x100+(i%4)*4 if kind=="streams" else 0x100,line*64
