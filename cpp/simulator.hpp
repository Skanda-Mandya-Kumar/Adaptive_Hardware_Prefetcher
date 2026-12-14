#pragma once
#include "cache.hpp"
#include "memory.hpp"
#include "predictor.hpp"
#include "adaptive.hpp"
#include <string>
#include <set>
struct Access{Line cycle,pc,address;};
struct Stats{long accesses=0,hits=0,misses=0,issued=0,useful=0,late=0,unused=0,demand_requests=0,stall_cycles=0,filtered=0,throttled=0;Line cycles=0;int degree=2,distance=1;};
inline Stats simulate(const std::vector<Access>&trace,const std::string&mode="adaptive"){if(mode!="none"&&mode!="next"&&mode!="stride"&&mode!="adaptive")throw std::invalid_argument("mode");Cache c;Memory m;Stride p;Adaptive a;Stats s;Line now=0;std::set<Line> claimed;
auto advance=[&](Line t){now=t;for(auto [ready,line,pref]:m.complete(t)){auto ev=c.fill(line,pref&&!claimed.count(line));claimed.erase(line);if(ev&&ev->second)s.unused++;}};
for(auto [cycle,pc,address]:trace){if(std::min({cycle,pc,address})<0)throw std::invalid_argument("trace");advance(std::max(now,cycle));Line line=address/64;s.accesses++;auto [hit,pref]=c.access(line);if(hit){s.hits++;s.useful+=pref;}else{s.misses++;Line start=now;std::optional<Line> ready;if(m.pending.count(line)){auto v=m.pending.at(line);ready=v.first;if(v.second&&claimed.insert(line).second)s.late++;}else{ready=m.request(line,now,false);while(!ready){Line t=m.pending.begin()->second.first;for(auto [x,v]:m.pending)t=std::min(t,v.first);advance(t);ready=m.request(line,now,false);}s.demand_requests++;}advance(*ready);c.access(line);s.stall_cycles+=now-start;}
int degree=mode=="adaptive"?a.degree:2;auto candidates=p.observe(pc,line,degree,mode=="adaptive"?a.distance:1);if(mode=="none")candidates.clear();if(mode=="next")candidates={line+1,line+2};for(auto x:candidates){if(x/64!=line/64||c.contains(x)||m.pending.count(x)){s.filtered++;continue;}if(m.request(x,now,true))s.issued++;else s.throttled++;}if(mode=="adaptive")a.update(s.accesses,s.issued,s.useful,s.late,s.unused,double(m.pending.size())/m.entries);}
s.cycles=now;s.degree=a.degree;s.distance=a.distance;return s;}
