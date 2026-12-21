# Platform: ChatGPT
# Vendor: OpenAI
# Model: GPT-6 (exact deployment ID unavailable)
# Mode: Codex Work Mode
"""EX-07 final, 2026-12-20. Python 3.12, standard library, deterministic (no seeds).
Run python3 *FINAL_code_1.py path/to/extracted/source [recount.txt [grid_directory]]
The optional second input is the complete output of code_2.cpp.
The optional third argument writes additional cell counts for both onsets and the maximum.
No floating point in the proof. Scale 10^-42 or EX07_DIGITS=46 for 10^-46.
"""
import sys, json, hashlib
from math import isqrt
from pathlib import Path
from functools import cache, lru_cache

def check(ok, *msg):
    if not ok: raise ArithmeticError(msg)

import os
precision=int(os.environ.get('EX07_DIGITS','42'))
check(precision in (42,46))
D=10**precision
def ceildiv(a,b): return -((-a)//b)
def fmt(v,n=10,up=True):
    step=D//10**n
    i=ceildiv(v,step) if up else v//step
    return ('-' if i<0 else '')+str(abs(i)//10**n)+'.'+str(abs(i)%10**n).zfill(n)

class R:
    __slots__=('l','h')
    def __init__(self,l,h=None):
        if h is None: self.l=self.h=l*D
        else: self.l,self.h=l,h
        check(type(self.l) is int and type(self.h) is int and self.l<=self.h)
    def __repr__(self): return '['+fmt(self.l,14,False)+','+fmt(self.h,14)+']'
    def __add__(a,b):
        if isinstance(b,int): return R(a.l+b*D,a.h+b*D)
        return R(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a): return R(-a.h,-a.l)
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if isinstance(b,int): return R(a.l*b,a.h*b) if b>=0 else R(a.h*b,a.l*b)
        p=(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h)
        return R(min(p)//D,ceildiv(max(p),D))
    __rmul__=__mul__
    def __truediv__(a,b):
        if isinstance(b,int):
            check(b>0)
            return R(a.l//b,ceildiv(a.h,b))
        check(b.l>0,b)
        return R(a.l*D//(b.h if a.l>=0 else b.l),ceildiv(a.h*D,b.l if a.h>=0 else b.h))
    def __rtruediv__(a,b): return R(b)/a
    def __pow__(a,n):
        check(n>=0)
        v=R(1)
        for _ in range(n): v=v*a
        return v
    def norm(a): return max(-a.l,a.h)
def hull(a,b): return R(min(a.l,b.l),max(a.h,b.h))
def intersect(a,b):
    check(max(a.l,b.l)<=min(a.h,b.h),a,b)
    return R(max(a.l,b.l),min(a.h,b.h))
def root(x):
    check(x.l>=0)
    return R(isqrt(x.l*D),isqrt(x.h*D)+1)

# 2 atanh(a/b) for 0<=3a<=b. Tail < one lattice unit.
def logcore(a,b):
    check(0<=3*a<=b and b>0)
    y=a*D//b
    z=ceildiv(a*D,b)
    u,v=y*y//D,ceildiv(z*z,D)
    lo=hi=0
    for j in range(1,100,2):
        lo+=y//j
        hi+=ceildiv(z,j)
        y,z=y*u//D,ceildiv(z*v,D)
    return R(2*lo,2*hi+1)
check(18*D<8*101*3**101)
L2=logcore(1,3)
@lru_cache(30000)
def logpt(x):
    check(x>0)
    a,b=x,D
    e=a.bit_length()-b.bit_length()
    if e>=0: b<<=e
    else: a<<=-e
    if a<b: a*=2; e-=1
    return logcore(a-b,a+b)+e*L2
def ln(x):
    if isinstance(x,int): return logpt(x*D)
    if x.l==x.h: return logpt(x.l)
    return R(logpt(x.l).l,logpt(x.h).h)
L=ln(10)
@lru_cache(30000)
def primitive(lo,hi):
    # Ei(t) without the additive constant. Positive tail bounded geometrically.
    t=R(lo,hi)
    check(0<t.l<=t.h<60*D)
    a=R(1); s=ln(t)
    for j in range(1,241):
        a=a*t/j
        s=s+a/j
    return s+R(0,(2*a*t/241/241).h)
def prim(t): return primitive(t.l,t.h)
def integral(x): return prim(ln(x))-prim(L2)
digits=range(1,10)
C=R(6)/100
def load_table(folder,recount):
    global pi
    p=Path(folder)/'code/data/exact_counts.json'
    data=p.read_bytes()
    sha=hashlib.sha256(data).hexdigest()
    print('data SHA256',sha)
    check(sha=='86d4a1f92fa50a8ef47482297a8170348f884c8861c2881bd11e5cdd459946e3')
    pi={int(k):v for k,v in json.loads(data)['pi'].items() if int(k)<=10**14}
    keys={m*10**k for k in range(14) for m in digits}|{10**14}
    check(keys==set(pi))
    if recount:
        rows=[tuple(map(int,line.split())) for line in Path(recount).read_text().splitlines()]
        check(rows==sorted(pi.items()))
        print('independently recounted',len(rows),'boundaries to',max(keys))
    else: print('using deposited integer inputs without independent recount')
    pi.update({int(k):v for k,v in json.loads(data)['pi'].items()})
    names=('hyman2026closed_v1_42_1.tex','hyman2026closed_SI_v1_42_1.tex')
    if not any((Path(folder)/n).exists() for n in names):
        print('Data-only input. No manuscript hash check.')
        return
    for name in names:
        digest=hashlib.sha256((Path(folder)/name).read_bytes()).hexdigest()
        check(digest==('b3c48c3713ef98a2f160bb138d0bae430832d81289595a473434deaab6b74b0b' if '_SI_' in name else
                       'f0557aa2db846888c1bb44ba14e1648db0b90c7e482b2142230fde9eedc1d8e6'))
        print(name,digest)

@cache
def counts(K,m):
    # Includes the four one-digit primes. Subsequent phase endpoints are composite.
    H=10**K
    v={d:int(d in (2,3,5,7))+sum(pi[(d+1)*10**k]-pi[d*10**k] for k in range(1,K))
       +((pi[(d+1)*H]-pi[d*H]) if d<m else 0) for d in digits}
    check(sum(v.values())==pi[m*H])
    return v
def modelcounts(K,m):
    H=10**K
    return {d:sum((integral((d+1)*10**k)-integral(d*10**k) for k in range(1,K)),R(0))
            +(integral(d+1)-integral(d) if d>=2 else 0)
            +(integral((d+1)*H)-integral(d*H) if d<m else 0) for d in digits}
@cache
def coeff(K,m,d):
    w=int(d==m); f=int(d<m)
    A=R(1)/9+f-w*m
    J=R(10)*L/81-((d+1)*ln(d+1)-d*ln(d))*(R(1)/9+f)+w*m*ln(m)
    return w,A+J/(K*L),A/(K*L)
def P(K,m,d,s):
    w,b,c=coeff(K,m,d)
    return w+(b+c*ln(s))/s
def check_shape(K):
    for m in digits:
        for d in digits:
            w,b,c=coeff(K,m,d)
            deriv=c-b-c*hull(ln(m),ln(m+1))
            check(deriv.l>0 if w else deriv.h<0)
            if m<9: intersect(P(K,m,d,m+1),P(K,m+1,d,m+1))
            else: intersect(P(K,m,d,10),P(K,1,d,1))

def moment(s,j):
    t=ln(s); a=R(1)
    for i in range(1,j+1): a=t**i-i*a
    return s*a
M={d:[moment(d+1,j)-moment(d,j) for j in range(4)] for d in digits}
def verify_remainders(K,band,base):
    """Reconstruct e_d from integrals, before cancellation in the quotient."""
    tests=0
    for k in ([15,16,20,25] if band and K==15 else [K]):
        H=10**k; lam=k*L
        for m in digits:
            im=modelcounts(k,m)
            for half in (0,1):
                s=R(2*m+half)/2
                for d in digits:
                    exact=im[d]
                    if m==d and half: exact+=integral(H*s)-integral(m*H)
                    part=M[d] if d<m else [moment(s,j)-moment(m,j) for j in range(4)] if d==m else [R(0)]*4
                    v,y,z=base[d]
                    e=(lam*exact/H-R(1)/9-part[0])*lam**3-(v-part[1])*lam**2-(y+part[2])*lam
                    witness=z-part[3]*hull(1-R(1)/K,R(1))
                    check(witness.l<=e.l and e.h<=witness.h,'cubic',K,k,m,half,d,e,witness)
                    tests+=1
    print('direct remainder checks',K,tests)

def model(K,target,band=False,omit=False,legacy_probe=False):
    # Finite cubic Taylor remainder as in ESM, with explicit summed quadratic tail.
    H=10**K; lam=K*L; u=1/lam
    if band: u=hull(R(0),u)
    S0,S1,S2=R(1)/9,R(10)/81,R(110)/729
    # bound sum_{j>=0} 10^-j [1+(K+j)/K+((K+j)/K)^2]
    tail=(3*(1+S0)+3*S1/K+S2/(K*K))*lam**3/H
    missing=lam**4/H/L2
    base={}
    for d in digits:
        _,v,y,z=M[d]
        low=high=R(0)
        for i in range(1,K):
            t=i*L
            q=(t**3-3*t*t*v+3*t*y-z)/10**i
            check(q.l>0)
            low+=q
            high+=q*K/(K-i)
        if band:
            # For i>=K the extra terms are bounded by 10^-i (iL)^3 (i+1).
            # Consecutive majorants have ratio <=1/5.
            check(K>=14 and 5*(K+1)**3*(K+2)<=10*K**3*(K+1))
            high+=R(5)/4*lam**3*(K+1)/H
        if omit: low=high=R(0)
        base[d]=(L*S1-S0*v,L**2*S2-2*L*S1*v+S0*y,R((low-tail).l,(high+missing).h))
    if legacy_probe:
        check(omit and K==25 and band)
    else:
        verify_remainders(K,band,base)
    worst=leaves=0
    for m in digits:
        im=modelcounts(K,m); it=integral(m*H)
        intersect(sum(im.values()),it)
        stack=[(m,m+1,1)]
        prev=m*D
        while stack:
            a,b,h=stack.pop()
            s=R(a)/h; t=R(b)/h; A=hull(s,t)
            part=[hull(moment(s,j),moment(t,j))-moment(m,j) for j in range(4)]
            al={}; be={}; ga={}; e={}
            for d in digits:
                c0,c1,c2,c3=M[d] if d<m else part if d==m else [R(0)]*4
                v,y,z=base[d]
                al[d]=S0+c0; be[d]=v-c1; ga[d]=y+c2
                e[d]=z-c3*hull(1-R(1)/K,R(1))
            B=sum(be.values()); G=sum(ga.values()); E=sum(e.values())
            den=L**2*(A+u*B+u**2*G+u**3*E)
            mx=0
            for d in digits:
                F=al[d]/A
                V=be[d]-F*B
                X=ga[d]-F*G-V*B/A
                eb=e[d]*(1-F)-F*sum(e[j] for j in digits if j!=d)
                val=(X+u*(eb-V*G/A)-u**2*V*E/A)/den
                mx=max(mx,val.norm())
                if a==m*h:
                    intersect(val,K*K*(im[d]/it-P(K,m,d,m)))
            if mx<=target.l:
                check(s.l==prev and s.l==s.h and t.l==t.h)
                prev=t.h
                worst=max(worst,mx); leaves+=1
            else:
                check(h<2**20,K,m,a,h,fmt(mx))
                stack.extend([(a+b,2*b,2*h),(2*a,a+b,2*h)])
        check(prev==(m+1)*D)
    print('Taylor model' ,K,'and up' if band else 'only',fmt(worst),leaves,'leaves')
    return R(0,worst)

def err(x,route):
    # Enclose E = pi-I. 1<li(2)<2. The Johnston route uses pi>3.14.
    check(x.l>=2657*D and x.h<=10**19*D)
    t=ln(x); y=root(x)
    if route=='J':
        e=y*t*100/(8*314)
        return R(D-e.h,2*D+e.h)
    check(route=='B')
    e=y/t*(R(195)/100+R(39)/10/t+R(195)/10/t**2)
    return R(D-e.h,2*D)
def arithmetic(K,route,sub=1):
    H=10**K
    worst=0
    for m in digits:
        im=modelcounts(K,m); it=integral(m*H)
        for i in range(m*sub,(m+1)*sub):
            x=hull(R(i*H)/sub,R((i+1)*H)/sub)
            E=err(x,route)
            I=hull(integral(R(i*H)/sub),integral(R((i+1)*H)/sub))
            T=intersect(I+E,hull(R(pi[m*H]),R(pi[(m+1)*H])))
            for d in digits:
                w=int(d==m)
                h=counts(K,m)[d]-w*pi[m*H]
                g=im[d]-w*it
                v=K*K*((h-g)-g/I*E)/T
                worst=max(worst,v.norm())
    print('arithmetic',K,route,sub,fmt(worst))
    return R(0,worst)

def box(K,m,a,b,route):
    # a,b integer cutoffs. t=ln eta. q=lambda I(N)/N decreases.
    H=10**K
    lam=K*L
    ia,ib=integral(a),integral(b)
    qa,qb=lam*ia/a,lam*ib/b
    check(qa.l>(lam/ln(a)).h)
    q=hull(qa,qb)
    x=hull(R(a),R(b)); s=x/H
    ta=ln(R(a)/H); tb=ln(R(b)/H)
    t=hull(ta,tb)
    e=err(x,route)
    den=intersect(hull(ia,ib)+e,hull(R(pi[m*H]),R(pi[(m+1)*H])))*lam/H
    dt=R(0,(tb-ta).h)
    qp=lam/ln(x)-q
    out={}
    for d in digits:
        w,B,c=coeff(K,m,d)
        h=counts(K,m)[d]-w*pi[m*H]
        z=B+c*t
        prod=(B+c*ta)*qa+dt*(c*q+z*qp)
        out[d]=K*K*((h*lam)/H-prod-z/s*e*lam/H)/den
    return out

def certify(K,route,target,first=None):
    H=10**K; worst=leaves=0
    for m in digits:
        prev=max(first or H,m*H)
        stack=[(prev,(m+1)*H)]
        while stack:
            a,b=stack.pop()
            check(a==prev and a<b)
            vs=box(K,m,a,b,route)
            mx=max(v.norm() for v in vs.values())
            if mx<=target.l:
                prev=b
                worst=max(worst,mx); leaves+=1
            else:
                check(b-a>1,K,m,a,b,vs)
                mid=(a+b)//2
                stack.extend([(mid,b),(a,mid)])
        check(prev==(m+1)*H)
    print('direct' ,K,route,first or H,fmt(worst),leaves,'leaves')
    return worst

def sieve(n):
    flags=bytearray(b'\1')*(n+1)
    flags[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            flags[p*p::p]=bytes((n-p*p)//p+1)
    return flags
def short(K,start,stop,target,flags):
    H=10**K
    check(H<=start<stop<=2*H and stop<len(flags))
    # On [a,b) the count ranges from pi(a) to pi(b-1).
    # Track the only count arguments used by the accepted and bisected cells.
    stride=4096
    totals=[pi[H]]
    for a in range(H+1,stop-stride+1,stride):
        totals.append(totals[-1]+flags.count(1,a,a+stride))
    queries={}
    @cache
    def T(n):
        j=(n-H)//stride
        queries[n]=totals[j]+flags.count(1,H+j*stride+1,n+1)
        return queries[n]
    stack=[(start,stop,tuple(digits))]
    prev=start
    leaves=worst=0
    while stack:
        a,b,ds=stack.pop()
        check(a==prev and a<b)
        y,z=T(a),T(b-1)
        pending=[]
        for d in ds:
            w,B,c=coeff(K,1,d)
            h=counts(K,1)[d]-w*pi[H]
            pp=hull(P(K,1,d,R(a)/H),P(K,1,d,R(b)/H))
            v=(w+R(h)/hull(R(y),R(z))-pp)*K*K
            if v.norm()>target.l: pending.append(d)
            else: worst=max(worst,v.norm())
        if not pending:
            prev=b
            leaves+=1
        else:
            check(b-a>1,K,pending[0],a,b,y,z)
            mid=(a+b)//2
            stack.extend([(mid,b,pending),(a,mid,pending)])
    check(prev==stop)
    print('sieve',K,start,stop,'pi(start),pi(stop-1)',T(start),T(stop-1),
          'bounds',fmt(worst),'leaves',leaves,'distinct new pi',T.cache_info().currsize-int(start==H))
    check(T(start)==flags.count(1,0,start+1) and T(stop-1)==flags.count(1,0,stop))
    if len(sys.argv)>3:
        out=Path(sys.argv[3])
        out.mkdir(exist_ok=True,parents=True)
        with (out/f"pi_{K}_{start}_{stop}.csv").open('w') as f:
            print('x,pi',file=f)
            for n,v in sorted(queries.items()):
                if n!=H: print(n,v,sep=',',file=f)
    return worst

def rawP(K,m,d,s):
    # Literal two-scale formula, using the manuscript's E_d and U_d.
    A=(d+1)*ln(d+1)-d*ln(d)
    cd=(R(10)/9-A/L)/9
    U=R(1)/9+int(d<m)+(s-m)*int(d==m)
    E=R(1)/9+cd*L+(1-A)*int(d<m)+(s-m-s*ln(s)+m*ln(m))*int(d==m)
    F=U/s
    return F+F/L*(E/U-(1-ln(s)))/K

def audit():
    for K in range(7,14):
        check_shape(K)
        for m in digits:
            for j in (0,1,2):
                s=R(2*m+j)/2
                check(sum(counts(K,m).values())==pi[m*10**K])
                for d in digits:
                    intersect(P(K,m,d,s),rawP(K,m,d,s))
                    if not j:
                        v=K*K*(R(counts(K,m)[d])/pi[m*10**K]-P(K,m,d,s))
                        intersect(v,box(K,m,m*10**K,m*10**K,'B')[d])
    print('shape and branch checks',7*9*9,'literal comparisons',7*9*9*3)
    for K in range(6,19):
        items=[(K*K*(R(counts(K,m)[d])/pi[m*10**K]-P(K,m,d,m)),d,m)
               for d in (1,9) for m in digits]
        val,d,m=max(items,key=lambda z:z[0].norm())
        check(all(x is val or x.norm()<min(abs(val.l),abs(val.h)) for x,_,_ in items))
        check(d==m==1 and val.l>0)
        print('integer maximum (digits 1,9)',K,'digit',d,'phase',m,'signed',val)

def continuation():
    # From 10^14 to Johnston's limit; conditional on Schoenfeld thereafter.
    check((2+(3+root(R(10)))/(root(R(10))-1)).h<5*D)
    check((10000/L2+2).h<15002*D)
    for k,limit,band in [(14,526,False),(15,558,True),(25,560,True)]:
        H=10**k; t=k*L
        check(integral(H).l>(H/t+H/t**2).h)
        check(root(R(H)).l>(t**3/24).h)
        check(10*k**4>(k+1)**4 and 10*k**8>(k+1)**8)
        mdl=model(k,R(limit)/10000,band)
        ar=k*k*t**2/root(R(H))*(R(1)/4+15002/(root(R(H))*t))
        print('continuation',k,'arithmetic',fmt(ar.h),'sum',fmt((mdl+ar).h))
        check((mdl+ar).h<(R(57 if k==25 else 58)/1000).l)

def rational_sign(x,A,T,target):
    """Independent, exact fractions. Test sign after multiplication by 81*s*ln(10)."""
    from fractions import Fraction as F
    def logpair(y):
        r=(y-1)/(y+1)
        check(0<r<=F(1,3))
        a=sum(2*r**j/j for j in range(1,81,2))
        return (a,a+2*r**81/(81*(1-r*r)))
    s=F(x.l,D*10**7)
    check(x.l==x.h and target.l==target.h)
    coeffL=81*s*(49*(F(A,T)-1+8/(9*s))-F(target.l,D))-70
    # ln 10 = ln(5/4) + 3 ln 2
    terms=[(coeffL,logpair(F(5,4))),(3*coeffL+126,logpair(F(2))),(504,logpair(s))]
    low=sum(min(v*l,v*h) for v,(l,h) in terms)
    high=sum(max(v*l,v*h) for v,(l,h) in terms)
    check(low>0 or high<0)
    return 1 if low>0 else -1

def find_last(flags,target):
    # Search only the promising part of phase 1, right to left.
    # Purely for discovery; the global certificate below is separate.
    H=10**7
    end=12000000
    stack=[(H,end)]
    while stack:
        a,b=stack.pop()
        y=pi[H]+flags.count(1,H+1,a+1)
        z=y+flags.count(1,a+1,b)
        v=49*(1+R(counts(7,1)[1]-pi[H])/hull(R(y),R(z))-
              hull(P(7,1,1,R(a)/H),P(7,1,1,R(b)/H)))
        if v.norm()<=target.l: continue
        if a+1==b: return a
        mid=(a+b)//2
        stack.extend([(a,mid),(mid,b)])
    raise ArithmeticError('no crossing cell')

def gap(flags,n,target):
    H=10**7
    p=n
    while not flags[p]: p-=1
    q=n+1
    while not flags[q]: q+=1
    T=flags.count(1,0,n+1)
    A=counts(7,1)[1]+T-pi[H]
    def diff(x,offset=0):
        return 49*(R(A+offset)/(T+offset)-P(7,1,1,x/H))-target
    print('gap',p,q,'digit1,total',A,T,'target',target)
    print('scaled at n,n+1',n,diff(R(n))+target,diff(R(n+1))+target)
    check(p<=n and n+1<q and diff(R(n)).l>0 and diff(R(n+1)).h<0)
    check((diff(R(n+1))+target).l>0)
    for d in range(2,10):
        pp=hull(P(7,1,d,R(n)/H),P(7,1,d,R(n+1)/H))
        check((49*(R(counts(7,1)[d])/T-pp)).norm()<target.l)
    # Isolate down to adjacent multiples of 10^-20.
    scale=10**20
    lo=n*scale; hi=lo+scale
    while hi-lo>1:
        mid=(lo+hi)//2
        f=diff(R(mid)/scale)
        if f.l>0: lo=mid
        else: check(f.h<0); hi=mid
    a,b=R(lo)/scale,R(hi)/scale
    check(diff(a).l>0 and diff(b).h<0)
    check(rational_sign(a,A,T,target)==1 and rational_sign(b,A,T,target)==-1)
    print('fraction signs + and - verified')
    print('root',fmt(a.l,20,False),fmt(b.h,20),'residuals times 10^26',diff(a)*10**26,diff(b)*10**26)
    # Plant an omitted digit-1 prime, in both counts, without moving the gap.
    check(diff(a,-1).h<0)
    print('planted missing prime rejected at left bracket',diff(a,-1))

def controls(flags):
    H=10**7
    for x in (10152678,10152679):
        T=flags.count(1,0,x+1); A=counts(7,1)[1]+T-pi[H]
        actual=49*(R(A)/T-rawP(7,1,1,R(x)/H))
        print('witness',x,flags[x],A,T,actual)
        check(actual.l>C.h)
    H=10**8
    v=64*(R(counts(8,1)[1])/pi[H]-P(8,1,1,1))
    bad=R(57)/1000
    check(v.l>bad.h)
    try: short(8,H,H+1,bad,flags)
    except ArithmeticError as ex:
        check(ex.args[0][:4]==(8,1,H,H+1))
        print('planted 0.057 rejected at',H,v)
    else: raise ArithmeticError('fault missed')
    # E7.1 at the exact phase start is a singleton; use a genuine interior point.
    for K in range(8,12):
        H=10**K; x=H+H//1000
        i=integral(x)
        T=(i.l+D+(root(R(x))*ln(x)*100/(8*315)).l)//D
        check(pi[H]<T<pi[2*H] and T-pi[H]<=x-H)
        check((T-integral(x)-2).l>0 and (T-integral(x)-1).h<(root(R(x))*ln(x)*100/(8*315)).l)
        v=K*K*(1+R(counts(K,1)[1]-pi[H])/T-P(K,1,1,R(x)/H))
        check(v.l>C.h)
        print('loose Johnston box',K,x,T,v)
    H=10**8; x=H+H//1000
    T=(integral(x).l+D)//D
    check((root(R(x))/ln(x)).l>2*D)
    v=64*(1+R(counts(8,1)[1]-pi[H])/T-P(8,1,1,R(x)/H))
    check(v.l>C.h and pi[H]<T<pi[2*H])
    check(T-pi[H]<=x-H and (T-integral(x)).h<=D and (T-integral(x)).l>=0)
    print('loose Buthe box' ,x,T,v)

def best(flags):
    # Independent cross-check of the maximum located by code_3.py.
    H=10**8; n=100006241
    T=flags.count(1,0,n+1)
    A=counts(8,1)[1]+T-pi[H]
    check(flags[n] and (A,T)==(686408,5761815))
    v=64*(R(A)/T-P(8,1,1,R(n)/H))
    check(v.l>5742284268966998893*D//10**20 and v.h<5742284268966998894*D//10**20)
    print('winner',n,A,T,fmt(v.l,20,False),fmt(v.h,20))
    cap=R(574226)/10**7
    short(8,H,n,cap,flags)
    short(8,n+1,104000000,cap,flags)
    # On [n,n+1) no further count jumps. Digit 1 has decreasing positive D_1.
    for d in digits:
        y=counts(8,1)[d]+(T-pi[H] if d==1 else 0)
        pp=hull(P(8,1,d,R(n)/H),P(8,1,d,R(n+1)/H))
        vv=64*(R(y)/T-pp)
        check(vv.l>0 if d==1 else vv.norm()<cap.l)
    certify(8,'B',cap,104000000)
    for k in range(9,14): certify(k,'B',R(57)/1000)

def omitted_cubic():
    # The full-box comparison alone can MISS this fault. Its result is discarded.
    print('fault demonstration only, omitted cubic, old overlap test follows')
    model(25,R(560)/10000,band=True,omit=True,legacy_probe=True)
    print('old overlap test missed the fault, discarding the preceding value')
    for k in (12,13,14,15,25):
        try: model(k,R(1),band=k>=15,omit=True)
        except ArithmeticError as exc:
            args=exc.args[0]
            check(args and args[0]=='cubic' and args[1]==k)
            print('omitted cubic rejected by direct integral',args)
        else: raise ArithmeticError('missed missing cubic')

def run():
    print("Büthe limit",10**19,"Johnston limit as quoted",1101*10**23)
    print(sys.version,'scale',D)
    load_table(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None)
    # pi/4 = atan(1/2)+atan(1/3), consecutive alternating sums
    angle=R(0)
    for p in [2,3]:
        a=sum((-1)**j*R(1)/((2*j+1)*p**(2*j+1)) for j in range(8))
        angle+=hull(a,a+R(1)/(17*p**17))
    check((4*angle).l>(R(314)/100).h and (4*angle).h<(R(315)/100).l)
    tight=R(58)/1000
    for K in (12,13):
        mdl=model(K,R(535)/10000)
        ar=arithmetic(K,'J',8)
        check((mdl+ar).h<tight.l)
        check((mdl+ar).h<=(574459768 if K==12 else 550959386)*D//10**10)
        print('model plus arithmetic' ,K,fmt((mdl+ar).h))
        certify(K,'J',tight)
    for K in range(9,14): certify(K,'B',tight)
    continuation()
    audit()
    flags=sieve(104000000)
    for a in sorted(n for n in pi if n<=10**8):
        check(flags.count(1,0,a+1)==pi[a])
    print('sieve through',len(flags)-1,'pi(10^8)',pi[10**8])
    for target,stop7,stop8 in [(C,11000000,102000000),(tight,12000000,104000000)]:
        n=find_last(flags,target)
        check(10**7<=n<stop7-1)
        print('first integer',n+1)
        check(sum(1 for i in range(2,n+1) if flags[i] and str(i).startswith("1"))
              ==counts(7,1)[1]+flags.count(1,10**7+1,n+1))
        gap(flags,n,target)
        short(7,n+1,stop7,target,flags)
        certify(7,'B',target,stop7)
        short(8,10**8,stop8,target,flags)
        certify(8,'B',target,stop8)
    controls(flags)
    best(flags)
    omitted_cubic()
    print('PASS')
if __name__=='__main__': run()
