# Platform: ChatGPT
# Vendor: OpenAI
# Model: GPT-6 (exact deployment ID unavailable)
# Mode: Codex Work Mode
"""Independent finite audit. Run with Python 3.12+, no arguments or files.
Optional arguments: extracted source, then grid directory from code_1.py.
Both are read only after the standalone proof. Set EX07_DECIMAL=72 for replay.
Deterministic. The only external mathematical inputs are the quoted bounds.
"""
from decimal import (Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING,
                     ROUND_HALF_EVEN, setcontext)
from math import isqrt
from functools import lru_cache
from pathlib import Path
import json, sys
import os
PREC=int(os.environ.get('EX07_DECIMAL','54'))
if PREC not in (54,72): raise ValueError('precision')
near=Context(prec=PREC,rounding=ROUND_HALF_EVEN)
lo=Context(prec=PREC,rounding=ROUND_FLOOR)
hi=Context(prec=PREC,rounding=ROUND_CEILING)
setcontext(near)
def require(b,*detail):
    if not b: raise ArithmeticError(detail)

class I:
    """Outward significant-digit intervals. Integer and exact string inputs."""
    __slots__='l','h'
    def __init__(self,a,b=None):
        self.l=D(a); self.h=self.l if b is None else D(b)
        require(self.l.is_finite() and self.h.is_finite() and self.l<=self.h)
    def __add__(a,b):
        if not isinstance(b,I): b=I(b)
        return I(lo.add(a.l,b.l),hi.add(a.h,b.h))
    __radd__=__add__
    def __neg__(a): return I(a.h.copy_negate(),a.l.copy_negate())
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,I): b=I(b)
        if a.l>=0 and b.l>=0: return I(lo.multiply(a.l,b.l),hi.multiply(a.h,b.h))
        p=[(a.l,b.l),(a.l,b.h),(a.h,b.l),(a.h,b.h)]
        return I(min(lo.multiply(x,y) for x,y in p),max(hi.multiply(x,y) for x,y in p))
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,I): b=I(b)
        require(b.l>0)
        return a*I(lo.divide(1,b.h),hi.divide(1,b.l))
    def norm(a): return max(a.l.copy_abs(),a.h.copy_abs())
    def __repr__(a): return f'[{a.l},{a.h}]'

def span(a,b): return I(min(a.l,b.l),max(a.h,b.h))
def ln(x):
    if not isinstance(x,I): x=I(x)
    require(x.l>0)
    y=near.ln(x.l)
    z=y if x.l==x.h else near.ln(x.h)
    return I(near.next_minus(y),near.next_plus(z))
def sq(x):
    return I(near.next_minus(near.sqrt(x.l)),near.next_plus(near.sqrt(x.h)))
def upper(x,n=12): return str(hi.quantize(x,D(1).scaleb(-n)))
L=ln(10)
digits=range(1,10)
# Literal paper evaluation at point arguments. No call to the main verifier.
logs=[None]+[ln(i) for i in range(1,11)]
A=[None]+[(i+1)*logs[i+1]-i*logs[i] for i in digits]
c=[None]+[(I(10)/9-A[i]/L)/9 for i in digits]
def law(k,m,d,s,t):
    u=I(1)/9
    v=u+c[d]*L
    if d<m: u+=1; v+=1-A[d]
    if d==m: u+=s-m; v+=s-m-s*t+m*logs[m]
    f=u/s
    return f+f/L*(v/u-1+t)/k
@lru_cache(4096)
def point(k,x):
    s=I(x)/(10**k)
    return s,ln(s)
def diff(k,m,d,x,y,total):
    return (I(y)/total-law(k,m,d,*point(k,x)))*(k*k)

# Odd-only segmented enumeration [a,b), with even a,b. No pi input.
def bases():
    ps=[]
    for x in range(3,isqrt(10**9)+1,2):
        prime=True
        for p in ps:
            if p*p>x: break
            if x%p==0:
                prime=False
                break
        if prime: ps.append(x)
    return ps
primes=bases()
def segment(a,b):
    require(0<=a<b<=10**9 and a%2==b%2==0)
    bits=bytearray([1])*((b-a)//2)
    if a==0: bits[0]=0
    for p in primes:
        if p*p>=b: break
        j=max(p,(a+p-1)//p)
        if j%2==0: j+=1
        i=(j*p-a)//2
        if i<len(bits): bits[i::p]=bytes(1+(len(bits)-1-i)//p)
    return bits

# (last violating unit, lower bracket in units 10^-20, preceding prime,
# next prime, count for digit 1, total). All are claims to challenge.
claims={'0.060':(10152722,1015272202778837576761917850,10152679,10152803,89550,674109),
        '0.058':(10176256,1017625684831819646699189286,10176247,10176317,90985,675544)}
def local(bits,prefix,tot):
    # Every prime gap (truncated at endpoints) in the critical region.
    left,right=10150000,10180000
    seq=[10000001+2*i for i in range(75000,90000) if bits[i]]
    counts=prefix.copy()
    z=bits.count(1,0,75000)
    counts[1]+=z; tot+=z
    last={}; found={}
    for j,(a,b) in enumerate(zip([left]+seq,seq+[right])):
        if j: counts[1]+=1; tot+=1
        for d in digits:
            x=diff(7,1,d,a,counts[d],tot)
            y=diff(7,1,d,b,counts[d],tot)
            require(x.l>y.h if d==1 else x.h<y.l)
            for C,(n,r,p,q,Y,T) in claims.items():
                lim=D(C)
                if max(x.norm(),y.norm())<lim: continue
                require(x.l>lim or y.h < -lim or x.h < -lim or y.l>lim)
                if C in found:
                    raise ArithmeticError(('later or competing violation',C,a,b,d))
                last[C]=(a,b,d)
                if a<=n<b and d==1:
                    require((a,b,counts[d],tot)==(p,q,Y,T))
                    require(x.l>lim and 0<y.l and y.h<lim)
                    def res(r): return diff(7,1,1,D(r).scaleb(-20),Y,T)-I(C)
                    l,h=res(r),res(r+1)
                    require(l.l>0 and h.h<0)
                    # An outward shift by one unit cannot pass either paired sign test.
                    require(res(r-1).l>0 and res(r+2).h<0)
                    # Force a false count by using the value to the left of p.
                    require((diff(7,1,1,D(r).scaleb(-20),Y-1,T-1)-I(C)).h<0)
                    require(r//10**20==n and (r+1)//10**20==n)
                    found[C]=(l,h)
                    print('bracket',C,a,b,Y,T,'signs x 1e26',l*10**26,h*10**26)
    for C,(n,r,p,q,Y,T) in claims.items():
        require(last[C]==(p,q,1) and C in found)
    print('local',left,right,len(seq),'primes, last violating gaps',last)
    return counts,tot

def first_two():
    hist=[0]*10
    # Direct decimal first-digit classification below 10^7.
    for i,v in enumerate(segment(0,10**7)):
        if v: hist[int(str(2*i+1)[0])]+=1
    hist[2]+=1
    total=sum(hist)
    print('histogram at 10^7',hist[1:],total)
    records={10**7:total}
    for k in (7,8):
        # Challenge the best constant from 10^8 instead of stopping at .058.
        cutoff=D('.058' if k==7 else '.05742')
        exceptions=[]
        H=10**k
        leaves=0; worst=D(0); seen=0
        for m in digits:
            for base in range(m*H,(m+1)*H,10**6):
                end=base+10**6
                bits=segment(base,end)
                start=base
                if base==10**7:
                    new,nt=local(bits,hist,total)
                    start=10180000
                    incr=bits.count(1,0,(start-base)//2)
                    hist[1]+=incr; total+=incr
                    require(new==hist and nt==total)
                # T(n) inclusive for base <= n < end.
                offset=total-bits.count(1,0,(start-base)//2)
                subtotal=[offset]
                for j in range(0,len(bits),2000):
                    subtotal.append(subtotal[-1]+bits.count(1,j,j+2000))
                def T(n):
                    u=(n-base+1)//2
                    return subtotal[u//2000]+bits.count(1,(u//2000)*2000,u)
                stack=[(start,end,tuple(digits))]
                while stack:
                    a,b,ds=stack.pop()
                    ta,tb=T(a),T(b-1)
                    # Both curves move the same way. Each change <= radius.
                    rad=I(0,max((I(tb-ta)/ta).h,(I(b-a)/a).h))*(k*k)
                    pending=[]
                    for d in ds:
                        y=hist[d]+(ta-total if d==m else 0)
                        v=diff(k,m,d,a,y,ta)
                        attack=hi.add(v.norm(),rad.h)
                        if attack>=cutoff:
                            if k==8 and b==a+1:
                                # Check both sides while the count remains fixed.
                                r=diff(k,m,d,b,y,ta)
                                for val,arg,side in [(v,a,'at'),(r,b,'left')]:
                                    if val.norm()>=cutoff:
                                        exceptions.append((val,arg,side,d,y,ta))
                            else: pending.append(d)
                        else: worst=max(worst,attack)
                    if pending:
                        require(b-a>1,k,m,a,b,pending)
                        mid=a+(b-a)//3 if b-a>=3 else a+1
                        stack.extend([(a,mid,pending),(mid,b,pending)])
                    else: leaves+=1; seen+=b-a
                newtot=T(end-1)
                hist[m]+=newtot-total
                total=newtot
                require(sum(hist)==total)
            records[(m+1)*H]=total
        require(seen==9*H-(180000 if k==7 else 0))
        print('sieve',k,'width',seen,'terminal cells',leaves,'regular bound',upper(worst))
        if k==8:
            v,n,side,d,y,t=max(exceptions,key=lambda item:item[0].norm())
            runner=max([cutoff]+[e.norm() for e,*rest in exceptions if e is not v])
            print('candidate endpoints',len(exceptions),'winner',n,side,d,y,t,v,'runner upper',upper(runner,15))
            require(v.l>runner and v.h<D('.058') and side=='at' and d==1)
            require(v.l>D('.057') and 10**8<=n<2*10**8)
            require((n,y,t)==(100006241,686408,5761815))
            require(D('0.05742284268966998893')<v.l and v.h<D('0.05742284268966998894'))
            require(all(n%p for p in primes if p*p<=n))
            # Tightening 0.058 to 0.05742 fails at an interior prime.
            require(v.l>cutoff)

    print('histogram at 10^9',hist[1:],total)
    return hist,records

# Interpolate the product with I(Hs) linearly, bounding its second derivative.
# Horner form of sum z^j/(j j!), positive-coefficient evaluation.
terms=190
coef=[I(1)/j for j in range(1,terms+1)]
factor=coef
def J(z):
    require(z.l>0 and z.h<61)
    # H_j=1/j+z/(j+1)*H_{j+1}, result z*H_1
    a,b=coef[-1].l,coef[-1].h
    for j in range(terms-2,-1,-1):
        a=lo.add(coef[j].l,lo.multiply(lo.multiply(z.l,factor[j+1].l),a))
        b=hi.add(coef[j].h,hi.multiply(hi.multiply(z.h,factor[j+1].h),b))
    return ln(z)+z*I(a,b)+I(0,tail)
from math import factorial
tail=hi.divide(D(2*61**(terms+1)),D((terms+1)*factorial(terms+1)))
J2=J(logs[2])
@lru_cache(6000)
def integ(x): return J(ln(x))-J2
U=1101*10**23
def err(a,b):
    require(10**9<=a<=b<=U)
    # E=pi-I. Endpoint U used only for a one-sided continuous majorant.
    if b<=10**19:
        t=ln(a)
        m=sq(I(b))/t*(I('1.95')+I('3.9')/t+I('19.5')/(t*t))
        return I(lo.subtract(1,m.h),2)
    m=sq(I(b))*ln(b)/24
    return I(lo.subtract(1,m.h),hi.add(2,m.h))
def primeband(x):
    require(x<U)
    return integ(x)+err(x,x)

@lru_cache(4096)
def vector(k,m,x):
    H=10**k
    return [None]+[law(k,m,d,*point(k,x))-int(d==m) for d in digits]

def above(hist):
    # Prove 0<I(x)-x/log x<2x/log^2 x by differentiation from x=10^9.
    x=10**9; t=ln(x)
    gap=integ(x)-I(x)/t
    require(gap.l>0 and gap.h<(I(2*x)/(t*t)).l and t.l>4)
    Y=[I(v) for v in hist]; T=I(sum(hist))
    for k in range(9,27):
        H=10**k
        bound={12:'0.055',13:'0.054'}.get(k,'0.057')
        width=0; cells=0; worst=D(0)
        for m in digits:
            start=m*H; end=min(start+H,U)
            if start>=U: break
            h=[None]+[Y[d]-int(m==d)*T for d in digits]
            stack=[(start,end)]
            while stack:
                a,b=stack.pop()
                ia,ib=integ(a),integ(b)
                e=err(a,b)
                den=I(lo.add(ia.l,e.l),hi.add(ib.h,e.h))
                require(den.l>0)
                va,vb=vector(k,m,a),vector(k,m,b)
                # For I(Hs)*p(s), interpolation error <= 7*(b-a)^2/(8*a*lambda^2)
                lam=k*L
                r=I(7*(b-a)**2)/(8*a*lam*lam)
                allowance=I(r.h.copy_negate(),r.h)
                cell=D(0)
                for d in digits:
                    curve=span(ia*va[d],ib*vb[d])+allowance
                    v=(h[d]-curve-span(va[d],vb[d])*e)*(k*k)/den
                    cell=max(cell,v.norm())
                if cell<D(bound):
                    cells+=1; width+=b-a; worst=max(worst,cell)
                else:
                    require(b-a>max(1,H//10**7),k,m,a,b,cell)
                    mid=(a+b)//2
                    stack.extend([(a,mid),(mid,b)])
            if end<U:
                new=primeband(end)
                Y[m]+=new-T
                T=new
        require(width==min(10*H,U)-H)
        print('chord',k,cells,upper(worst))

def checks(folder,records):
    p=Path(folder)/'code/data'
    data={}
    for name in ['exact_counts','offgrid_counts']:
        data.update({int(x):y for x,y in json.loads((p/(name+'.json')).read_text())['pi'].items()})
    for x,t in records.items(): require(data[x]==t)
    for x,t in data.items():
        if x>=10**9:
            v=primeband(x)
            require(v.l<=t<=v.h,x,t,v)
    def prop(k,m,d,x):
        H=10**k
        # Direct sum over digit intervals up to x.
        y=int(d in (2,3,5,7))
        for i in range(1,k+1):
            a=d*10**i
            if a<x: y+=data[min(a+10**i,x)]-data[a]
        return diff(k,m,d,x,y,data[x])
    for k in range(6,19):
        for half in [0,1]:
            if half and k not in (6,9,12,18): continue
            v=[(prop(k,m,d,(2*m+half)*10**k//2),m,d)
               for m in range(1,10-half) for d in (1,9)]
            w,m,d=max(v,key=lambda z:z[0].norm())
            require((w.l>0 or w.h<0) and all(u is w or u.norm()<min(abs(w.l),abs(w.h)) for u,_,_ in v))
            if not half: require(m==d==1)
            print('grid',k,'half' if half else 'integer',m,d,upper(w.norm(),15))
    print('data checks passed')

def compare_grids(path):
    # With no dependency on exact_counts.json, enumerate the queried values again.
    import csv
    rows=[]
    for file in sorted(Path(path).glob('pi_*.csv')):
        with file.open() as f:
            rows.extend((int(r['x']),int(r['pi'])) for r in csv.DictReader(f))
    unique=dict(rows)
    require(len(rows)==9045 and len(rows)>0)
    total=1  # 2
    xs=sorted(unique); i=0
    for base in range(0,105000000,1000000):
        bits=segment(base,base+1000000)
        j=0
        while i<len(xs) and xs[i]<base+1000000:
            x=xs[i]
            stop=(x-base+1)//2
            total+=bits.count(1,j,stop)
            require(total==unique[x],x,total,unique[x])
            j=stop; i+=1
        total+=bits.count(1,j)
    require(i==len(xs) and all(unique[n]==v for n,v in rows))
    print('grid counts verified',len(rows),'rows',len(unique),'distinct')

if __name__=='__main__':
    print(sys.version,PREC,'digits')
    require((7*L).l>16 and L.h<D('2.31') and (2*logs[2]).l>D('1.38'))
    hist,records=first_two()
    above(hist)
    print('PASS standalone finite certificate. Shifted brackets, stale counts, 0.05742 rejected.')
    if len(sys.argv)>1: checks(sys.argv[1],records)
    if len(sys.argv)>2: compare_grids(sys.argv[2])
