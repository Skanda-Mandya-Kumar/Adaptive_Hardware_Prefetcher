import argparse,csv,sys
from workloads import generate
from simulator import simulate
def main():
    p=argparse.ArgumentParser();p.add_argument("--count",type=int,default=1000);args=p.parse_args()
    rows=[]
    for kind in ("sequential","reverse","stride","mixed","random","streams"):
        trace=list(generate(kind,args.count));base=simulate(trace,"none")
        for mode in ("none","next","stride","adaptive"):
            s=simulate(trace,mode);rows.append(dict(workload=kind,mode=mode,**s,accuracy=s["useful"]/max(1,s["issued"]),coverage=(base["misses"]-s["misses"])/max(1,base["misses"]),traffic_overhead=(s["issued"]+s["demand_requests"]-base["demand_requests"])/max(1,base["demand_requests"])))
    w=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=="__main__":main()
