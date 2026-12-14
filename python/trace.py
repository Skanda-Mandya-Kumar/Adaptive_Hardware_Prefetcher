import csv
def load(path):
    with open(path,newline="") as f:
        last=-1
        for row in csv.DictReader(f):
            cycle=int(row["cycle"],0);pc=int(row["pc"],0);address=int(row["address"],0)
            if cycle<last or min(cycle,pc,address)<0:raise ValueError("invalid trace order")
            last=cycle;yield cycle,pc,address
