"""Exact checks for quantitative error bounds. All arithmetic is integral or rational."""
from fractions import Fraction as Q
from math import factorial
from replay import grundy

def shapes():
    # Markable leg lengths. Each has one extra pendant edge.
    for legs,m in [((1,3,7),11),((1,4,6),11),((1,2,3,4),10),((0,1,3,6),10)]:
        edges=[]
        root_choices=[]
        i=1
        for k in legs:
            edges.append((0,i))
            edges.extend((j,j+1) for j in range(i,i+k))
            root_choices.append(i+k-1 if k else 0)
            i+=k+1
        assert i==15 and len(set(legs))==len(legs)
        assert len(set(root_choices))==len(legs)
        assert grundy(i,edges)==(m,0)
        print('legs',legs,'(m,g)',(m,0),'special roots',root_choices)

def analytic():
    # Enclose e and check polynomial inequalities in the argument.
    e0=sum(Q(1,factorial(k)) for k in range(14))
    e1=e0+Q(2,factorial(14))
    assert e0>Q(2718,1000) and e1<Q(2718282,1000000)
    # log 3 > 1+23/240 via the first five terms of 2 atanh(1/2).
    assert sum(Q(2,2*k+1)*Q(1,2)**(2*k+1) for k in range(5))>1+Q(23,240)
    assert (1-2*Q(1,9)*Q(23,20))**2 < 1-Q(4,9)
    x=Q(37,100)
    assert (x*x/(1-x))**2*9 < 1-4*x*x
    assert (1-2*Q(17,100))**2 < 1-4*x*x
    assert (1+8/e0**15)/e0<x
    assert (1+12/e0**15)/e0<Q(368,1000)
    assert sum(Q(k**(k-1),factorial(k))*Q(368,1000)**k for k in range(1,15))<Q(4,5)
    # Maximum of ((1+8u)^14-1)/u is at the right endpoint.
    u=1/e0**15
    assert (1+8*u)**14<1+120*u
    assert (1+8*u)**4 < (1+12*u)**3
    assert Q(3,4)*e1*(Q(5,2)+Q(17,200))<6
    # Compute r[15] independently, by unordered multisets of smaller trees.
    series=[1]+[0]*14
    for j in range(1,15):
        count=series[j-1]
        new=[0]*15
        for i in range(15):
            coeff=1
            for k in range((14-i)//j+1):
                new[i+k*j]+=series[i]*coeff
                coeff=coeff*(count+k)//(k+1)
        series=new
    assert series[14]==87811
    print('r15',series[14],'analytic inequalities passed')

def lower_power(x,n):
    # Return a lower bound on (1+x)^n by binomial truncation.
    term=total=Q(1)
    for k in range(1,181):
        term*=x*(n-k+1)/k
        total+=term
    return total

def errors():
    x=Q(8,3**15)
    for n,goal in [(100000000,Q(4,10000)),(120000000,Q(1,10**8))]:
        p=lower_power(x,n)
        assert 36*n**5 < (goal*p)**2
        assert 1+x> (1+Q(1,n))**3
        print('unlabelled',n,'absolute error below',goal)
    y=Q(12)/Q(2718282,1000000)**15
    n=10000000
    assert (Q(136,100)**2)*n**3 < (Q(6,10**6)*lower_power(y,n))**2
    assert 1+y>(1+Q(1,n))**2
    print('labelled',n,'absolute error below 6/1000000')

def fixed_power(a,n,k):
    # Enclose (a/n)^k by directed rounding after each multiplication.
    mult=1<<4096
    def multiply(x,y):
        return (x[0]*y[0]//mult,(x[1]*y[1]+mult-1)//mult)
    step=(a*mult//n,(a*mult+n-1)//n)
    result=(mult,mult)
    while k:
        if k%2:result=multiply(result,step)
        step=multiply(step,step)
        k//=2
    return Q(result[0],mult),Q(result[1],mult)

def bonferroni(n,goal,K=80):
    assert K%2==0 and n>15*K
    total=coef=Q(1)
    for k in range(1,K+1):
        coef*=Q(12*n,k)
        for j in range(15*k-15,15*k):
            coef*=Q(n-j,n)
        lo,hi=fixed_power(n-15*k,n,n-1-14*k)
        total+=coef*(hi if k%2==0 else -lo)
    assert 0<=total<2*goal
    print('labelled',n,'absolute error below',goal,'by inclusion-exclusion')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    shapes()
    analytic()
    errors()
    bonferroni(1000000,Q(13,1000))
    bonferroni(2000000,Q(33,100000))
    bonferroni(5000000,Q(6,10**9))
