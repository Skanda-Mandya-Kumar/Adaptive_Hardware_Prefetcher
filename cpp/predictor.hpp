#pragma once
#include "cache.hpp"
#include <algorithm>
struct Stride{struct Entry{Line pc=-1,last=0,stride=0;int confidence=0;};std::vector<Entry> table;explicit Stride(unsigned n=64):table(n){if(!n)throw std::invalid_argument("entries");}
std::vector<Line> observe(Line pc,Line line,int degree=2,int distance=1){auto &e=table[(pc>>2)%table.size()];if(e.pc!=pc){e={pc,line,0,0};return {};}auto d=line-e.last;int c=d&&d==e.stride?std::min(3,e.confidence+1):0;e={pc,line,d,c};std::vector<Line> out;if(c)for(int j=distance;j<distance+degree;j++)if(line+d*j>=0)out.push_back(line+d*j);return out;}
};
