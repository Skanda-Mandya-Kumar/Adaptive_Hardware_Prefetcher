#pragma once
#include "cache.hpp"
#include <map>
#include <tuple>
#include <algorithm>
struct Memory{using Cycle=std::int64_t;Cycle latency,transfer,link_free=0;unsigned entries,reserve;std::map<Line,std::pair<Cycle,bool>> pending;
Memory(Cycle l=80,Cycle t=4,unsigned e=16,unsigned r=4):latency(l),transfer(t),entries(e),reserve(r){if(l<1||t<1||!e||r>=e)throw std::invalid_argument("memory");}
std::optional<Cycle> request(Line l,Cycle now,bool p){if(pending.count(l))return pending.at(l).first;if(pending.size()>=entries-(p?reserve:0))return {};link_free=std::max(now,link_free)+transfer;auto ready=link_free+latency;pending[l]={ready,p};return ready;}
auto complete(Cycle now){std::vector<std::tuple<Cycle,Line,bool>> done;for(auto [l,v]:pending)if(v.first<=now)done.emplace_back(v.first,l,v.second);std::sort(done.begin(),done.end());for(auto [t,l,p]:done)pending.erase(l);return done;}
};
