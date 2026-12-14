#include "simulator.hpp"
#include <iostream>
int main(){std::vector<Access> trace;for(int i=0;i<1000;i++)trace.push_back({i*8,256,i*64});std::cout<<"mode,cycles,misses,issued,useful,late,unused,stall_cycles\n";for(auto mode:{"none","next","stride","adaptive"}){auto s=simulate(trace,mode);std::cout<<mode<<","<<s.cycles<<","<<s.misses<<","<<s.issued<<","<<s.useful<<","<<s.late<<","<<s.unused<<","<<s.stall_cycles<<"\n";}}
