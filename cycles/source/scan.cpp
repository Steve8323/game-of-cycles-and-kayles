// Batched 3-leg solver. Specified inclusive length ranges, one thread.
// Uses Xu 4.3 and 6.1. A blocked end has two possible directions.
// A free-end cut leads to a blocked end, so arbitrary selected free
// lengths can share the complete table of their blocked children.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <cassert>
struct Arc {int back, heap;};
struct State {
    int h,d;
    std::vector<Arc> cuts;
};
struct Axis {
    int start,stop;
    std::vector<State> v;
    void lengths(int a,int b) {
        assert(1<=a && a<=b && b<=256);
        start=a;stop=b;
        for(int h=0;h<b;h++) for(int d=0;d<2;d++)v.push_back({h,d,{}});
        for(int h=a;h<=b;h++)v.push_back({h,2,{}});
    }
    void prepare(int stride) {
        for(int i=0;i<int(v.size());i++){
            State& s=v[i];
            for(int t=0;t<s.h;t++)for(int d=0;d<2;d++) {
                int k=s.h-t-1;
                if(!k && s.d!=2 && s.d!=d)continue;
                int g=(s.d==2?k:((k&1)^(d!=s.d)));
                s.cuts.push_back({(i-2*t-d)*stride,g});
            }
        }
    }
};
int single(const State& s,int d) {
    if((d==2)!=(s.d==2))return s.h;
    return (s.h&1)^(s.d!=d);
}
int main(int argc, char** argv) {
    if(argc!=7)return 2;
    Axis x,y,z;
    x.lengths(atoi(argv[1]),atoi(argv[2]));
    y.lengths(atoi(argv[3]),atoi(argv[4]));
    z.lengths(atoi(argv[5]),atoi(argv[6]));
    int size=x.v.size()*y.v.size()*z.v.size();
    if(size>36000000)return 3;
    x.prepare(y.v.size()*z.v.size());y.prepare(z.v.size());z.prepare(1);
    std::vector<uint16_t> G(size);
    int seen[2048]={}, I=0, best=-1, count=0;
    int hist[2048]={};
    for(const State& a:x.v)for(const State& b:y.v)for(const State& c:z.v){
        int g=0;
        if((!a.h)+(!b.h)+(!c.h)>=2) {
            if(a.h)g=single(a,b.d==c.d?1-b.d:2);
            if(b.h)g=single(b,a.d==c.d?1-a.d:2);
            if(c.h)g=single(c,a.d==b.d?1-a.d:2);
        } else {
            for(Arc d:a.cuts)seen[G[I-d.back]^d.heap]=I+1;
            for(Arc d:b.cuts)seen[G[I-d.back]^d.heap]=I+1;
            for(Arc d:c.cuts)seen[G[I-d.back]^d.heap]=I+1;
            while(seen[g]==I+1)g++;
        }
        G[I++]=g;
        if(a.d==2 && b.d==2 && c.d==2 && a.h<=b.h && b.h<=c.h) {
            if(g>best || (g>=25 && !hist[g])) {
                best=std::max(best,g);
                printf("%d %d %d -> %d\n",a.h,b.h,c.h,g);
                fflush(stdout);
            }
            hist[g]++; count++;
        }
    }
    printf("states %d spiders %d max %d multiplicity %d\n",I,count,best,best>=0?hist[best]:0);
}
