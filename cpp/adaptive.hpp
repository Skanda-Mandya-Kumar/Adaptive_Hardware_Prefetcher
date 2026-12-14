#pragma once
#include <algorithm>
struct Adaptive{int degree=2,distance=1;long issued=0,useful=0,late=0,unused=0;void update(long accesses,long n,long u,long l,long w,double pressure){if(accesses%128)return;auto dn=n-issued,du=u-useful,dl=l-late,dw=w-unused;issued=n;useful=u;late=l;unused=w;if(pressure>.75||(dw>=8&&du+dl<dw))degree=std::max(1,degree-1);else if(dn>=8&&du+dl>=.6*dn)degree=std::min(8,degree+1);if(dl>du&&pressure<.5)distance=std::min(8,distance+1);else if(dw>du)distance=std::max(1,distance-1);}};
