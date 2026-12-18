"""Uniform truncated Node-Kayles recurrence on arbitrary rooted graphs."""
from functools import lru_cache

def mex(values):
    s=set(values)
    j=0
    while j in s:
        j+=1
    return j

def paths(N):
    assert N>=176
    p=[0]
    for n in range(1,N+1):
        p.append(mex(p[max(0,i-2)]^p[max(0,n-i-1)] for i in range(1,n+1)))
    assert max(p)<16 and p[52:-34]==p[86:]
    return p

def graph(n,edges):
    closed=[1<<i for i in range(n)]
    for i,j in edges:
        closed[i] |= 1<<j
        closed[j] |= 1<<i
    return closed

def evaluator(closed):
    @lru_cache(None)
    def sg(mask):
        return mex(sg(mask & ~C) for i,C in enumerate(closed) if mask>>i&1)
    return sg

def certify(n,edges,H=520,grid=False):
    # Distinguished root 0. Keep even detached core components in the mask.
    closed=graph(n,edges)
    sg=evaluator(closed)
    root=(1<<n)-1
    masks={root}
    todo=[root]
    while todo:
        X=todo.pop()
        for i,C in enumerate(closed):
            if X>>i&1 and not C&1:
                Y=X&~C
                if Y not in masks:
                    masks.add(Y)
                    todo.append(Y)
    p=paths(H)
    seq={}
    cutoff=32
    top=0
    for X in sorted(masks):
        a=[min(cutoff,sg(X))]
        for h in range(1,H+1):
            options={sg(X-1)^p[max(0,h-2)]}
            for i,C in enumerate(closed):
                if X>>i&1:
                    Y=X&~C
                    if C&1:
                        options.add(sg(Y)^p[h-int(i==0)])
                    else:
                        options.add(seq[Y][h])
            for r in range(h-1):
                if a[r]<cutoff:
                    options.add(a[r]^p[max(0,h-3-r)])
            a.append(min(cutoff,mex(options)))
        seq[X]=a
        top=max(top,max(a))
    start=1+max([-1]+[j for a in seq.values() for j in range(H-33) if a[j]!=a[j+34]])
    assert H>=start+121
    # Since all states at all tested indices are strictly below the cutoff,
    # the periodic clipped word also certifies the whole nimber for these examples.
    assert top<cutoff
    a=seq[root]
    for k in range(1,35):
        if 34%k==0 and all(a[j]==a[j-k] for j in range(start+k,start+34)):
            break
    r=start
    while r>0 and a[r-1]==a[r-1+k]:
        r-=1
    for h in range(8):
        E=edges+[(0 if i==0 else n+i-1,n+i) for i in range(h)]
        f=evaluator(graph(n+h,E))
        assert f((1<<(n+h))-1)==a[h]
        f.cache_clear()
    if grid:
        assert n == 12 and H >= 520
        def replies(h):
            wins=[]
            for i,C in enumerate(closed):
                Y=root&~C
                if (sg(Y)^p[max(0,h-int(i==0))] if C&1 else seq[Y][h])==0:
                    wins.append(-i)
            if h>=1 and not (sg(root-1)^p[max(0,h-2)]):
                wins.append(1)
            wins.extend(j for j in range(2,h+1) if a[j-2]==p[max(0,h-j-1)])
            return set(wins)
        losses=[0,4,8,13,18,42,47,52,76,81,86,115,149,183,217,251]
        assert [h for h in range(H+1) if not a[h]]==losses
        table=[0,0,-10,9,34,-7,13,-1,-1,2,-4,-9,-1,-1,12,-2,0,
               -10,-10,-2,0,-1,-1,9,7,3,-1,-1,41,11,-4,-4,-6,199]
        assert start==373 and r==335 and k==34
        for h in range(H+1):
            wins=replies(h)
            assert bool(wins)==bool(a[h])
            if h<252:
                continue
            m=table[(h-252)%34]
            assert m in wins
            if m>0:
                assert h-m-1>=52
            b=252+(h-252)%34
            if b in (256,271,280):
                assert wins=={m}
            if b==285:
                assert wins==set(range(199,h-85,34))
        # For h>=421, increasing h by 34 preserves the grid and v1
        # options. Move the last 53 choices (suffix < 52) out by 34.
        # One fresh 34-window is added to the periodic middle.
        assert H>=421+33 and 421-53-2>=r
        counts, slopes = [], []
        for h in range(421,455):
            extra={j for j in range(h-52,h-52+34) if a[j-2]==p[h+34-j-1]}
            carried={j if j<=h-53 else j+34 for j in replies(h)}
            assert not carried & extra
            assert replies(h+34) == carried | extra
            counts.append(len(carried))
            slopes.append(len(extra))
            if h%34 in (256%34,271%34,280%34):
                assert not extra
            if h%34==285%34:
                assert extra=={h+34-86}
                assert all(j<=h-53 for j in replies(h))
        for h in range(421,H+1):
            m,i=divmod(h-421,34)
            assert len(replies(h))==counts[i]+m*slopes[i]
        print('3x4 grid openings from 252',table)
        print('3x4 opening counts from 421',counts)
        print('3x4 gains per 34 vertices',slopes)
    return len(masks), start, top, r, k, [j for j in range(r) if a[j]==0], ''.join('0123456789ABCDEFGHIJKLMNOPQRSTUV'[x] for x in a[r:r+k])

def run():
    petersen=[(i,(i+1)%5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]+[(i,i+5) for i in range(5)]
    for n,E in [(10,petersen)]+[(w*h,[(i,i+1) for i in range(w*h) if i%w<w-1]+
                                [(i,i+w) for i in range(w*(h-1))]) for w,h in [(3,3),(3,4)]]:
        print('handle',n,certify(n,E,grid=(n==12)))

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    run()
