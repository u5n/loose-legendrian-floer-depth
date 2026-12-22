"""Finite checks for the comparison audit. Python >=3.10, standard library."""
from __future__ import annotations
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys

here = Path(__file__).resolve().parent

def check(ok, *args):
    if not ok:
        raise AssertionError(args)

def add_scaled(target, src, k):
    for j, x in src.items():
        y = target.get(j, 0) + k*x
        if y:
            target[j] = y
        else:
            target.pop(j, None)

def solve(rows):
    """A b = e_empty. Return and recheck a sparse primal or dual certificate."""
    piv = {}
    for label, row in rows.items():
        v, provenance = dict(row), {label: F(1)}
        while v:
            p = min(v)
            k = v[p]
            if p not in piv:
                piv[p] = ({j:x/k for j,x in v.items()},
                          {j:x/k for j,x in provenance.items()})
                break
            base, how = piv[p]
            add_scaled(v, base, -k)
            add_scaled(provenance, how, -k)
        else:
            c = provenance.get("", 0)
            if c:
                dual = {t:y/c for t,y in provenance.items()}
                test = {}
                for t,k in dual.items():
                    add_scaled(test, rows[t], k)
                check(not test and dual[""] == 1, "dual", test)
                return False, dual
    primal = {}
    for p in sorted(piv, reverse=True):
        base, how = piv[p]
        y = how.get("", F(0)) - sum(x*primal.get(j, 0) for j,x in base.items())
        if y:
            primal[p] = y
    for t,row in rows.items():
        check(sum(x*primal.get(j, 0) for j,x in row.items()) == int(t == ""),
              "primal", t)
    return True, primal

def matrix(data):
    """Each letter is one character. All omitted coefficients are zero.
    delta absent: (14)-(15). delta positive: (18), ell(x)=alpha, ell(y)=0,
    also enforcing the original necessary bounds on the marked contexts.
    """
    B = F(data["B"])
    strict = data.get("strict", False)
    check(B > 0 and isinstance(strict, bool), "budget / strict")
    shift = "delta" in data
    delta = F(data["delta"]) if shift else F(0)
    check(not shift or delta > 0, "shift must be positive")
    L = 2*B if shift else B
    w = {j:F(x[0]) for j,x in data["letters"].items()}
    a = {j:F(x[1]) for j,x in data["letters"].items()}
    check(all(len(j)==1 and a[j]>0 for j in w), "letters / positive costs")
    weight = {j:w[j]+a[j]-delta if shift else w[j] for j in w}
    rows = {"": {}}
    cols = []
    for i,rel in enumerate(data["relations"]):
        A, beta = F(rel["A"]), F(rel["beta"])
        check(beta>0, "beta")
        terms = {}
        for word, val in rel["terms"].items():
            val = F(val)
            if not val:
                continue
            E = A - sum(w[j] for j in word)
            check(E >= beta+sum(a[j] for j in word), "ordinary cost", i, word)
            energy = A - sum(weight[j] for j in word)
            check(energy >= delta*len(word), "shifted ordinary cost")
            if energy <= L:
                terms[word] = energy, val
        if not terms:
            continue
        # Enumerate concatenated outside words and all splits, including
        # repeated letters. The cutoff must not prune a prefix by S alone.
        stack = [("", A, A, F(0))]
        limit = int((2*B)//(delta if shift else min(a.values(), default=1)))
        while stack:
            ctx, S, sh, q = stack.pop()
            if 0 <= sh <= L and S <= B and (not strict or S < B) and q+beta+S <= 2*B:
                check(L-sh >= delta*len(ctx), "shifted context cost")
                surviving = [(word,c) for word,(E,c) in terms.items() if E <= sh]
                if surviving:
                    for z in range(len(ctx)+1):
                        u,v = ctx[:z], ctx[z:]
                        j = len(cols)
                        cols.append((i,u,v))
                        for word,c in surviving:
                            t = u+word+v
                            exp = L-sum(weight[b] for b in t)
                            check(exp == L-sh+terms[word][0] and 0 <= exp <= L, t)
                            check(len(t) <= limit, "row length", t)
                            rows.setdefault(t, {})[j] = c
            if len(ctx) >= limit:
                continue
            for j in w:
                if not shift and q+a[j]+beta > 2*B:
                    continue
                if weight and min(weight.values()) >= 0 and sh+weight[j] > L:
                    continue
                if weight and max(weight.values()) <= 0 and sh+weight[j] < 0:
                    continue
                stack.append((ctx+j, S+w[j], sh+weight[j], q+a[j]))
    return rows,cols


def cycle_matrix(data):
    """Theorem 5 on pure words through raw_length, with all charge signs.
    Keep negative context weights. This mode has no exponent relabeling.
    """
    check("delta" not in data, "raw_length and delta select distinct tests")
    n = data["raw_length"]
    strict = data.get("strict", False)
    B = F(data["B"])
    check(type(n) is int and n>=0 and B>0 and type(strict) is bool,"cut and strict")
    w = {j:F(x[0]) for j,x in data["letters"].items()}
    a = {j:F(x[1]) for j,x in data["letters"].items()}
    check(all(len(j)==1 and (a[j]>0 or a[j]==w[j]==0) for j in a),
          "point costs positive, diagonal weight and cost both zero")
    def kept(W,q):
        return (W<B if strict else W<=B) and W+q<=2*B
    def wt(t):
        return sum((w[x] for x in t),F(0))
    def cost(t):
        return sum((a[x] for x in t),F(0))
    relations=[]
    for item in data["relations"]:
        A,beta=F(item["A"]),F(item["beta"])
        check(beta>0,"output cost")
        entries={t:F(x) for t,x in item["terms"].items() if F(x)}
        for t in entries:
            check(A-wt(t)>=cost(t)+beta,"ordinary charge",t)
        relations.append((A,beta,entries))
    cols={}
    rows={"":{}}
    for k in range(n+1):
        for word in product(w,repeat=k):
            t="".join(word)
            if not kept(wt(t),cost(t)):
                continue
            row={}
            for i,(A,beta,entries) in enumerate(relations):
                for start in range(k+1):
                    for end in range(start,k+1):
                        mid=t[start:end]
                        if mid not in entries:
                            continue
                        u,v=t[:start],t[end:]
                        if kept(A+wt(u+v),beta+cost(u+v)):
                            j=cols.setdefault((i,u,v),len(cols))
                            check(j not in row,"duplicate position")
                            row[j]=entries[mid]
            if row:
                rows[t]=row
    return rows,list(cols)

def cycles_and_isomorphisms():
    # Formula (38), checked before any Novikov truncation.
    count=0
    for B,alpha,d in product((F(5,2),F(3),F(7,2)),(F(1),F(3,2)),
                             (F(0),F(1,4),F(1,2),F(1),F(3,2))):
        t=dict(case(B,-d,alpha,F(1,2),{"":1,"X":-1}),strict=True)
        if alpha>d:
            n=int((2*B-2-F(1,2))//(alpha-d))+1
            check(analyze(dict(t,raw_length=n-1))["feasible"],"too early",n)
            result=analyze(dict(t,raw_length=n))
            check(not result["feasible"] and
                  result["certificate"]=={"X"*i:"1" for i in range(n+1)},
                  "missing telescoping cycle",B,alpha,d,n)
        else:
            check(analyze(dict(t,raw_length=9))["feasible"],"charged side")
        count+=1
    # Whole word checks. The operator discards exponents only after fixing
    # endpoints. Every term used has exponent equal to the weight difference.
    from functools import lru_cache
    @lru_cache(None)
    def coal(t,inv):
        if not t:
            return {"":1}
        out={}
        # Every admissible one-output block.
        for k in range(1,len(t)+1):
            block=t[:k]
            if k==1:
                val,x=block,1
            elif block=="x"*(k-1)+"y" and (inv or k==2):
                val,x="y",1 if inv else -1
            else:
                continue
            for suffix,z in coal(t[k:],inv).items():
                add_scaled(out,{val+suffix:z},x)
        return out
    def differential(t,unary):
        out={}
        for i in range(len(t)+1):
            sign=(-1)**t[:i].count("y")
            add_scaled(out,{t[:i]+"y"+t[i:]:1},sign)
            if unary and t[i:i+1]=="x":
                add_scaled(out,{t[:i]+"y"+t[i+1:]:1},-sign)
        return out
    def compose(f,terms):
        out={}
        for t,a in terms.items():
            add_scaled(out,f(t),a)
        return out
    tested=0
    for k in range(8):
        for word in product("xy",repeat=k):
            t="".join(word)
            for flag in (True,False):
                q=lambda z:differential(z,flag)
                check(not compose(q,q(t)),"square",t,flag)
                check(compose(lambda z:coal(z,not flag),coal(t,flag))=={t:1},"inverse",t)
            check(compose(lambda z:differential(z,True),coal(t,False))==
                  compose(lambda z:coal(z,False),differential(t,False)),"intertwining",t)
            tested+=1
    return dict(threshold_cases=count,whole_words=tested)

def analyze(data):
    rows, cols = cycle_matrix(data) if "raw_length" in data else matrix(data)
    ok, cert = solve(rows)
    return dict(feasible=ok, rows=len(rows), columns=len(cols),
                kind="primal" if ok else "dual",
                certificate=([dict(output=cols[i][0],left=cols[i][1],
                                   right=cols[i][2],value=str(v))
                              for i,v in cert.items()] if ok else
                             {t:str(v) for t,v in cert.items()}))

def case(B, w, alpha, beta, *terms):
    symbols = sorted(set(''.join(word for f in terms for word in f)))
    return {"B":B, "letters":{x:[w,alpha] for x in symbols},
            "relations":[{"A":2, "beta":beta, "terms":f} for f in terms]}

def regressions():
    weak = case(3, "-1/4",1,"1/2",{"":1,"X":-1})
    eq = case(3,-1,1,"1/2",{"":1,"X":-1})
    bordered = case(3,"1/4","1/5","1/5",{"":1,"XYXY":1,"YXYX":-1})
    comm = case(3,"1/2","1/4","1/4",{"":1,"XY":-1,"YX":1})
    two = case(3,1,"1/4","1/4",{"X":1},{"":1,"X":1})
    cases = {"commutator":(comm,False), "bordered":(bordered,False),
             "two_outputs":(two,True), "negative_before":(weak,True),
             "negative_shifted":(dict(weak,delta="1/4"),False),
             "equality_shifted":(dict(eq,delta="1/4"),True),
             "scalar_equal":(case(2,0,1,1,{"":2}),True),
             "strict_equal":(dict(case(2,0,1,1,{"":2}),strict=True),False),
             "no_outputs":(case(2,0,1,1),False),
             "zero_weight":(case(3,0,"1","1/2",{"":1,"X":-1}),False)}
    result = {}
    for name,(data,expected) in cases.items():
        r = analyze(data)
        check(r["feasible"] == expected, name, r)
        result[name] = [r["rows"],r["columns"],r["kind"]]
    check(analyze(dict(weak,delta="1/4"))["certificate"] ==
          {"X"*i:"1" for i in range(6)}, "five gaps")
    for r in range(100):
        S = 2-r
        check(r+F(1,2)+S <= 6 and S<3, "saturated example")
        check(-S+2 == r and (not r or -(S+1)+3 == r), "row power")
    # Commutation destroys both leading obstructions. In the longer case
    # every maximal word has a proper nonempty border.
    for rel in (bordered,comm):
        terms=rel["relations"][0]["terms"]
        d = {}
        for word,c in terms.items():
            key = "".join(sorted(word))
            d[key] = d.get(key,0)+c
        check({k:v for k,v in d.items() if v} == {"":1}, "abelianization")
    for word in ("XYXY","YXYX"):
        check(any(word[:j]==word[-j:] for j in range(1,len(word))), word)
    return result
def exhaustive():
    # Build column vectors independently by explicit pairs (u,v), without
    # dropping any prefix by its weight. Here every letter cost is 1.
    runs = 0
    for B,A in ((2,1),(2,2),(2,3),(F(5,2),2)):
        words = ["".join(w) for n in range(int(2*B)+1)
                 for w in product("XY",repeat=n)]
        for wx,wy in product((-1,0,1),repeat=2):
            weight = {w:w.count("X")*wx+w.count("Y")*wy for w in words}
            terms = {w:(-1)**(i%3)*(i+1) for i,w in enumerate(words)
                     if len(w)<=3 and A-weight[w] >= F(1,2)+len(w)}
            for delta,strict in product((0,1,2), (False,True)):
                shifted = delta>0
                data=dict(B=B,strict=strict,letters={"X":[wx,1],"Y":[wy,1]},
                          relations=[dict(A=A,beta="1/2",terms=terms)])
                if shifted:
                    data["delta"]=delta
                move = 1-delta if shifted else 0
                L = 2*B if shifted else B
                expected={}
                for u in words:
                    for v in words:
                        if len(u)+len(v)>2*B:
                            continue
                        S = A+weight[u]+weight[v]
                        hat = S+move*(len(u)+len(v))
                        if not (0<=hat<=L) or S>B or (strict and S==B):
                            continue
                        if S+len(u)+len(v)+F(1,2)>2*B:
                            continue
                        for t,x in terms.items():
                            if (L-hat)+(A-weight[t]-move*len(t)) <= L:
                                expected[u+t+v,(0,u,v)] = F(x)
                rows,cols=matrix(data)
                got={(t,cols[j]):x for t,r in rows.items() for j,x in r.items()}
                check(len(cols)==len(set(cols)) and got==expected,
                      "omitted or spurious entry",B,A,wx,wy,strict,shifted)
                solve(rows)
                runs+=1
    return runs

def newton_regressions():
    """Exact scalar examples of the local finiteness proof, with known roots.
    This is not an oracle for equations over a noncommutative division ring.
    """
    from math import comb, factorial
    def plus(p, q):
        r = dict(p)
        add_scaled(r, q, 1)
        return r
    def mon(r, j, a=1):
        return {(F(r),j): F(a)}
    def mul(p,q):
        r = {}
        for (a,i),x in p.items():
            for (b,j),y in q.items():
                add_scaled(r,{(a+b,i+j):x*y},1)
        return r
    def power(p,n):
        t=mon(0,0)
        for _ in range(n):
            t=mul(t,p)
        return t
    def translate(p, rho, c, u):
        # Replace x by T^rho*(c+x), then shift down by u.
        q={}
        for (r,j),a in p.items():
            for k in range(j+1):
                add_scaled(q,{(r+j*rho-u,k):a*comb(j,k)*c**(j-k)},1)
        return q
    def lift(f, choices, expected=None):
        p=f
        d=max(j for r,j in p)
        lam=F(0)
        hist=[]
        unroll={}
        factors=1
        for i,c0 in enumerate(choices):
            u=min(r for r,j in p if j==0)
            rho=max((u-r)/j for r,j in p if j>0)
            check(i==0 or rho>0,"correction progress")
            g={j:a for (r,j),a in p.items() if r+j*rho==u}
            m=max(g)
            if hist:
                check(hist[-1][0]>=m,"degree increase")
                if m==hist[-1][0]:
                    check(hist[-1][1],"missing neighboring power")
                else:
                    factors*=hist[-1][0]
            lam+=rho
            check((lam*factors*m).denominator==1,"factor bound",lam)
            check(factorial(d)%(factors*m)==0,"degree product")
            if expected is not None:
                check(lam==expected[i], "wrong absolute correction",i,lam)
            if c0 is None:
                check(m==1,"test needs explicit root")
                c0=-g[0]/g[1]
            c=F(c0)
            check(sum(a*c**j for j,a in g.items())==0,"bad test root")
            hist.append((m,m-1 in g))
            p=translate(p,rho,c,u)
            check(min(r for r,j in p)==0 and (F(0),0) not in p,"normalization")
            check(max(j for r,j in p if r==0)==m,"translation loses degree")
            unroll=plus(unroll,mon(lam,0,c))
            # Independent direct substitution into the starting polynomial.
            residual={}
            for (r,j),a in f.items():
                residual=plus(residual,mul(mon(r,0,a),power(unroll,j)))
            if i:
                check(not residual or next_val<min(r for r,j in residual),"residual")
            if residual:
                next_val=min(r for r,j in residual)
            else:
                check(not any(j==0 for r,j in p) and i+1==len(choices),"early root")
        return [m for m,_ in hist]
    x=mon(0,1)
    slopes=[0,1,3,4,9,14]
    poly=x
    for j,r in enumerate(slopes):
        poly=plus(poly,mon(r,0,-(j+1)))
    count=0
    for m in range(1,7):
        check(lift(power(poly,m),range(1,7),slopes)==[m]*6,"repeated root")
        check(lift(plus(power(x,m),mon(1,0,-1)),[1],[F(1,m)])==[m],"ramified")
        count+=7
    # x = T^(1/2)*(1+T^(1/3))^(1/2), with successive active degrees 6,3,1.
    f=plus(power(plus(power(x,2),mon(1,0,-1)),3),mon(4,0,-1))
    check(lift(f,[1,F(1,2)]+[None]*6,[F(1,2)+F(i,3) for i in range(8)])
          ==[6,3]+[1]*6,"nested ramification")
    check(lift(plus(power(x,3),mon(-2,0,-1)),[1],[F(-2,3)])==[3],"Laurent")
    return count+9

def matrix_geometry():
    """Noncommutation, matched cokernels and incorrect auxiliary taper."""
    from math import comb, factorial
    def add(a,b,k=1):
        return tuple(tuple(x+k*y for x,y in zip(r,s)) for r,s in zip(a,b))
    def scale(k,a):
        return tuple(tuple(k*x for x in r) for r in a)
    def mul(a,b):
        return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
    def eye(n):
        return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
    def prod(mats):
        r=eye(len(mats[0]))
        for m in mats:
            r=mul(r,m)
        return r
    c=((1,1),(0,1))
    a=((0,1),(1,0))
    b=((2,0),(1,1))
    check(mul(a,c)!=mul(c,a),"commuting stress values")
    check(add(mul(a,c),mul(c,a))!=scale(2,mul(a,c)),"ordered derivative")
    for m in range(1,9):
        def h(z):
            return prod([y for i in range(m) for y in (z, (a if i%2 else b))])
        # Delta^(m-1) at zero minus the contribution of the top power.
        u=scale(0,c)
        for i in range(m):
            u=add(u,h(add(scale(i,c),c,-1)),(-1)**(m-1-i)*comb(m-1,i))
        penult=add(scale(F(1,factorial(m-1)),u),h(c),-comb(m,2))
        check(penult==scale(-m,h(c)) and penult!=scale(0,c),"equation 22",m)
    matched=0
    for n in range(2,7):
        I=eye(n)
        zero=scale(0,I)
        for a1,a2 in product((-2,-1,1,2),repeat=2):
            # Projection discards the first coordinate. The error is zero
            # on the matching subspace, but can be nonzero into it.
            N=tuple(tuple((a1 if j==i+1 else a2 if j>i+1 else 0)
                          for j in range(n)) for i in range(n))
            check(prod([N]*n)==zero and prod([N]*(n-1))!=zero,"nilpotent exponent")
            for s in (0,F(1,5),F(1,2),1):
                A=add(I,N,s)
                inv=I
                term=I
                for _ in range(n-1):
                    term=mul(term,scale(-s,N))
                    inv=add(inv,term)
                check(mul(A,inv)==I==mul(inv,A),"matched inverse")
                matched+=1
    # V with u(v)=v^2 and z=v. A common taper on r,z changes the equation.
    for v,s in product((F(-2),F(1,2),F(9)), (F(1,3),F(2,3))):
        check(s*v*v+(1-s)*v*v==v*v,"preserve z")
        check(s*v*s*v+(1-s)*v*v!=v*v,"wrong taper undetected")
    return dict(noncentral=8,matched=matched,taper_countertests=6)

def family_tests():
    levels=(F(0),F(1,3),F(2,3),F(1))
    decisions=0
    for n in range(1,5):
        for tree in product(*(range(i) for i in range(1,n+1))):
            for edges in product(levels,repeat=n):
                param=[F(0)]
                for i,h in enumerate(edges):
                    s=param[tree[i]]
                    param.append(1-(1-s)*(1-h))
                for i,h in enumerate(edges):
                    if h==0:
                        check(param[i+1]==param[tree[i]],"forgotten collar")
                    v=i+1
                    remain=F(1)
                    while v:
                        remain*=1-edges[v-1]
                        v=tree[v-1]
                    check(1-remain==param[i+1],"path formula")
                    if h==1:
                        for j in range(i+1,n+1):
                            v=j
                            while v>i+1:
                                v=tree[v-1]
                            if v==i+1:
                                check(param[j]==1,"lost endpoint on descendant")
                decisions+=1
    for a in levels:
        for z in [F(i,20) for i in range(-20,21)]:
            val=(1-a)*z+a*z**3
            check(abs(val)>=abs(z)**3 and (val==0)==(z==0),"stabilization")
            check(1-a+3*a*z*z>0 or (a==1 and z==0),"auxiliary derivative")
    return decisions


def collar():
    # Rooted labelled trees, including branched ones. Use c=2, cutoff=4.
    # 5 represents a noncut, and 0 a genuine outer face.
    ncases=orders=changes=0
    for n in range(1,5):
        for parent in product(*(range(i) for i in range(1,n+1))):
            for dist in product(range(6),repeat=n):
                b=[6]
                for i,d in enumerate(dist):
                    b.append(min(b[parent[i]],d))
                for old_target in (False,True):
                    def old(v):
                        return v>2 or (v==2 and old_target)
                    types=[old(v) for v in b]
                    for i,d in enumerate(dist):
                        if d>4:
                            check(types[i+1]==types[parent[i]],"dropping a cut")
                        if d==0:
                            for j in range(i+1,n+1):
                                v=j
                                while v>i+1:
                                    v=parent[v-1]
                                if v==i+1:
                                    check(not types[j],"detached subtree")
                    ncases+=1
                # Independent order of deleting outer edges, including nesting.
                outer=[i for i,d in enumerate(dist) if d==0]
                for perm in permutations(outer):
                    marked=set()
                    for i in perm:
                        for j in range(i+1,n+1):
                            v=j
                            while v>i+1:
                                v=parent[v-1]
                            if v==i+1:
                                marked.add(j)
                    check(marked=={j for j,u in enumerate(b) if u==0},"nested faces")
                    orders+=1
    for n in range(1,5):
        # 0 strict new, 1 tie, 2 strict old.
        def near(path):
            return product(*((0,1,2) if d==1 else (d,) for d in path))
        for p in product(range(3),repeat=n):
            for q in near(p):
                for r in near(q):
                    for target in (0,2):
                        a,b,c=(int(min(t) in (1,target)) for t in (p,q,r))
                        check(c<=b<=a,"direction",p,q,r)
                        changes+=1
    check(min(0,3)<2<3,"incoming edge counterexample")
    return dict(labelled=ncases,orders=orders,triples=changes)

def signs():
    # Both binomial and form parity in 03 §4, summed in blocks.
    n=0
    for f,g,P,A,C,R,Z,l in product(range(4),range(4),*([range(2)]*6)):
        # C = sum of form degrees in the child. The local weighted prefixes
        # of the child and the tail cancel. Z = sum of tail form degrees.
        def corr(t):
            return (t+1)*t//2+1+l*(t+1)
        o=f-g-1
        # The child occupies prefix-width sum(1-h_child)=g-h_out
        # mod 2. Replacement has width 1-h_out. Difference g+1.
        entire=(A+C+Z)*(1+f)+(C+Z)*P+corr(f)
        inner=C*(1+g)+corr(g)
        outer=(A+C-g+Z)*(1+o)+(C-g+Z)*P+Z*(g+1)+corr(o)
        # R is the shared intrinsic prefix contribution, present twice.
        entire+=R
        inner+=R
        check((entire+f+(1+P)*(1+g)+g*A-P-A-outer-inner)%2==0,"face sign")
        check((A+f+1+f+P-(1+A+P))%2==0,"parameter")
        n+=1
    return n


def marked_disks():
    """12: interpolation, an exact model integral and all small planar trees."""
    from functools import lru_cache
    from math import comb, prod

    # Rational points on S^1.  The polynomial factors are 1-cos(theta-theta_i).
    circle = [(F(1-t*t, 1+t*t), F(2*t, 1+t*t)) for t in (-3, -1, 0, 1, 2, 4)]
    samples = 0
    for marks in permutations(circle, 4):
        for j in (1, 2, 3):
            def bump(point):
                x, y = point
                return prod(1-x*u-y*v for i, (u, v) in enumerate(marks) if i != j)
            scale = bump(marks[j])
            check(scale > 0 and all(bump(p)/scale == int(i == j)
                                    for i, p in enumerate(marks)), "mark variation")
            samples += 1

    # Integrate b^d db for b(y) = y^q(1-y)^q with rational monomial integrals.
    # The two halves have opposite nonzero integrals. These are polynomial
    # regression models of the primitive argument, not claims about smooth germs.
    integrals = 0
    for q, d in product(range(2, 6), range(9)):
        def integral(end):
            k = q*(1+d)
            return sum(
                (-1)**i * comb(k-1, i)*q*
                (end**(k+i)/F(k+i)-2*end**(k+i+1)/F(k+i+1)) for i in range(k))
        check(integral(F(1)) == 0 and integral(F(1, 2)) > 0, "pulse")
        integrals += 1

    @lru_cache(None)
    def trees(k):
        if k == 1:
            return ((),)
        result = []
        # Every nontrivial ordered composition of k gives a root.
        for mask in range(1, 1 << (k-1)):
            ends = [0]+[i for i in range(1, k) if mask >> (i-1) & 1]+[k]
            result.extend(product(*(trees(b-a) for a, b in zip(ends, ends[1:]))))
        return tuple(result)

    def labels(tree, start=0):
        if not tree:
            return [()], start
        mine = start if len(tree) == 3 else None
        start += int(mine is not None)
        rows = []
        for i, child in enumerate(tree):
            a, start = labels(child, start)
            rows += [((mine,) if i == 0 and mine is not None else ())+p for p in a]
        return rows, start

    cases = 0
    for k, expected in enumerate((1, 3, 11, 45, 197, 903, 4279), 2):
        check(len(trees(k)) == expected, "plane tree count", k)
        for tree in trees(k):
            paths, h = labels(tree)
            check(len(paths) == k and 2*h <= k-1, "ternary vertices")
            check({j for path in paths for j in path} == set(range(h)), "unseen time")
            check(k < 4 or h < k-2, "vertical rank")
            cases += 1
    return dict(interpolants=samples, integrals=integrals, trees=cases)

def equation_ideal():
    """13: exact matrix models. A new matching row precedes the old flag."""
    from math import prod
    def determinant(A):
        n = len(A)
        return sum((-1)**sum(i > j for k, i in enumerate(p) for j in p[k+1:])
                   * prod(A[i][j] for i, j in enumerate(p)) for p in permutations(range(n)))
    def blend(A, B, t):
        return [[(1-t)*a+t*b for a, b in zip(x, y)] for x, y in zip(A, B)]
    def block(a, b, c, d):
        return [[1, c, d], [0, 1, b], [0, 0, a]]
    cases = 0
    for a, b, c, d, e, t in product([F(1, 3), F(1), F(4)], [-5, 0, 9],
                                     [-2, 1], [-1, 0, 6], [F(2, 5), F(7)],
                                     [F(i, 6) for i in range(7)]):
        mat = blend(block(a, b, c, d), block(e, -c, d, b), t)
        check(determinant(mat) == (1-t)*a+t*e > 0, "rank one blend")
        cases += 1
    A = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    B = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
    check(determinant(A) == determinant(B) == 1 and determinant(blend(A,B,F(1,2))) == 0,
          "rank two countertest")
    return dict(positive_blends=cases, rank_two_singular=True)


def mass_projections():
    """14: every rooted increasing tree through four vertices, including ghosts."""
    from math import comb, prod
    from functools import lru_cache

    @lru_cache(None)
    def blocks(n, edges, cuts):
        reps = list(range(n))
        for (u, v), cut in zip(edges, cuts):
            if not cut:
                # Edges are in child order. The parent has its final representative.
                reps[v] = reps[u]
        return tuple(reps)

    @lru_cache(None)
    def projection(m, reps):
        pos = [i for i, a in enumerate(m) if a]
        den = {k: sum(m[j] for j in pos if reps[j] == k) for k in set(reps)}
        return tuple(tuple(F(m[j], den[reps[i]]) if reps[i] == reps[j] else F(0)
                           for j in pos) for i in pos)

    @lru_cache(None)
    def mixture(m, edges, theta):
        n = len(m)
        picks = [((0, 1-t), (1, t)) if 0 < t < 1 else ((int(t), F(1)),) for t in theta]
        terms = []
        for choice in product(*picks):
            weight = prod((w for j, w in choice), start=F(1))
            reps = blocks(n, edges, tuple(j for j, w in choice))
            terms.append((weight, projection(m, reps)))
        size = sum(x > 0 for x in m)
        return tuple(tuple(sum(w*P[i][j] for w, P in terms) for j in range(size))
                     for i in range(size))

    cases = contractions = faces = 0
    for n in range(1, 5):
        for parents in product(*(range(i) for i in range(1, n))):
            edges = tuple((p, i) for i, p in enumerate(parents, 1))
            for m in product(range(3), repeat=n):
                if not sum(m):
                    continue
                pos = [i for i, a in enumerate(m) if a]
                for theta in product((F(0), F(1, 3), F(1)), repeat=n-1):
                    cases += 1
                    P = mixture(m, edges, theta)
                    check(all(sum(row) == 1 and min(row) >= 0 for row in P), "rows")
                    check(all(m[a]*P[i][j] == m[b]*P[j][i]
                              for i, a in enumerate(pos) for j, b in enumerate(pos)), "adjoint")
                    if 0 in theta:
                        reps = blocks(n, edges, tuple(t != 0 for t in theta))
                        chunks = sorted(set(reps))
                        idx = [chunks.index(k) for k in reps]
                        mc = tuple(sum(m[j] for j in range(n) if reps[j] == k) for k in chunks)
                        ec = tuple((idx[u], idx[v]) for (u,v), t in zip(edges, theta) if t)
                        pc = [i for i, a in enumerate(mc) if a]
                        C = mixture(mc, ec, tuple(t for t in theta if t))
                        check(all(P[i][j] == C[pc.index(idx[a])][pc.index(idx[b])]*
                                  F(m[b], mc[idx[b]]) for i, a in enumerate(pos)
                                  for j, b in enumerate(pos)), "simultaneous contraction")
                        contractions += 1
                    if 1 in theta:
                        reps = blocks(n, edges, tuple(t == 1 for t in theta))
                        for k in set(reps):
                            vs = [i for i in range(n) if reps[i] == k]
                            internal = [(u,v,t) for (u,v),t in zip(edges,theta) if u in vs and v in vs]
                            C = mixture(tuple(m[i] for i in vs),
                                        tuple((vs.index(u),vs.index(v)) for u,v,t in internal),
                                        tuple(t for u,v,t in internal))
                            inds = [i for i,a in enumerate(pos) if a in vs]
                            check(tuple(tuple(P[i][j] for j in inds) for i in inds) == C,
                                  "simultaneous face")
                            check(all(P[i][j] == 0 for i in inds for j in range(len(pos))
                                      if j not in inds), "off block")
                        faces += 1

    # A two-atom sample law for testing the projection of independent averages.
    laws = 0
    for m in product(range(1, 4), repeat=3):
        law = {}
        for counts in product(*(range(a+1) for a in m)):
            av = tuple(F(j, a) for j, a in zip(counts, m))
            y = sum(a*x for a,x in zip(m,av))/sum(m)
            law[y] = law.get(y, 0)+prod(comb(a, j) for a, j in zip(m,counts))
        check(law == {F(j, sum(m)): comb(sum(m),j) for j in range(sum(m)+1)}, "noise")
        laws += 1
    return dict(cases=cases, contractions=contractions, faces=faces, noise=laws)


def leaf_prescriptions():
    """15: compare direct and nested leaf substitution on every small cut list."""
    cases = edges_checked = 0
    for n in range(2, 7):
        for parents in product(*(range(i) for i in range(1, n))):
            # Every nonroot vertex is indexed by its unique incoming edge.
            terminals = tuple(i for i in range(1, n) if i not in parents)
            for values in product((F(0), F(2, 5), F(1)), repeat=len(terminals)):
                active = dict(zip(terminals, values))
                # A terminal with h=0 can be hidden in the coarse selected chart.
                common = F(3, 7)
                direct = {i: common*h for i,h in active.items()}
                through_refinement = {i: (common*active[i] if active[i] else 0)
                                      for i in reversed(terminals)}
                check(direct == through_refinement, "dropped prescription")
                for v in range(1, n):
                    if v in active and active[v] != 1:
                        continue
                    # Outer cut at v. A detached designated child uses common s.
                    sub = {v}
                    for j, p in enumerate(parents, 1):
                        if p in sub:
                            sub.add(j)
                    lower = {i: x for i, x in direct.items() if i not in sub}
                    lower.update({i: common if i == v else common*active[i]
                                  for i in terminals if i in sub})
                    check(lower == direct, "nested prescription")
                    edges_checked += 1
                cases += 1
    # S^1 test models include powers, conjugate powers, and a constant map.
    # The numeric check below is only on exact angular winding in turns.
    for degree in range(-6, 7):
        for N in (17, 29):
            turns = [(F(j*degree, N) % 1) for j in range(N+1)]
            winding = sum((b-a+F(1,2))%1-F(1,2) for a,b in zip(turns, turns[1:]))
            check(winding == degree, "angular degree")
    return dict(trees=cases, restrictions=edges_checked, sampled_windings=26)

def lean_check(exe):
    path=here/"Check.lean"
    src=path.read_text("utf-8-sig")
    check(not re.search(r"\b(sorry|admit|axiom|unsafe|native_decide)\b",src),"Lean source")
    check(src.startswith("module\n\npublic import Std\n"),"module header")
    run=subprocess.run([exe,str(path)],capture_output=True,text=True,encoding="utf-8")
    log=run.stdout+run.stderr
    check(run.returncode==0 and "warning:" not in log and "sorry" not in log,log)
    ax=re.findall(r"'Comparison\.(\w+)' depends on axioms: \[([^]]*)\]",log)
    ax.extend((k,"") for k in re.findall(r"'Comparison\.(\w+)' does not depend on any axioms",log))
    names=re.findall(r"^theorem (\w+)",src,re.M)
    check(set(k for k,_ in ax)==set(names) and len(names)==len(ax)==31,log)
    used=set(word for _,s in ax for word in s.split(", ") if word)
    check(used <= {"propext","Classical.choice","Quot.sound"},used)
    return dict(lemmas=len(names),axioms=sorted(used))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_files():
    path=here/"SHA256SUMS"
    lines=path.read_text("utf-8-sig").splitlines()
    expected = {p.name for p in here.iterdir() if p.is_file() and
                p.suffix in {".md", ".json", ".lean", ".py"}}
    recorded = [line.split("  ",1)[1] for line in lines]
    check(len(set(recorded)) == len(recorded) and expected <= set(recorded),
          "incomplete audit manifest", sorted(expected - set(recorded)))
    for line in lines:
        h,name=line.split("  ",1)
        check((here/name).resolve().parent == here, name)
        check(digest(here/name)==h,name)
    return len(lines)

def check_inputs():
    items=json.loads((here/"inputs.json").read_text("utf-8-sig"))
    names = {row["file"] for row in items}
    check(len(names) == len(items) and {"../paper/main.tex","../paper/main.pdf",
          "../proof/Depth.lean","../palomar/Solution.lean","../sources.lock.json"} <= names,
          "incomplete release inputs")
    for row in items:
        path=(here/row["file"]).resolve()
        check(here.parent in path.parents, "input outside checkout", path)
        check(digest(path)==row["sha256"],str(path))
    return len(items)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--lean",nargs="?",const="lean",metavar="PATH")
    parser.add_argument("--local",action="store_true",help="Verify the associated manuscript, Lean sources and reference notes in this checkout")
    parser.add_argument("--instance",type=Path,help="Solve one finite rational matrix problem")
    args=parser.parse_args()
    if args.instance:
        data=json.loads(args.instance.read_text("utf-8-sig"),parse_float=F)
        print(json.dumps(analyze(data),ensure_ascii=False,indent=2))
        return
    out=dict(collar=collar(),signs=signs(),matrix=regressions(),brute=exhaustive(),
             cycles=cycles_and_isomorphisms(),lifts=newton_regressions(),
             geometry=matrix_geometry(),families=family_tests(),
             disks=marked_disks(), ideals=equation_ideal(),
             projections=mass_projections(), isolated=leaf_prescriptions(),
             files=verify_files())
    if args.local:
        out["local_inputs"]=check_inputs()
    if args.lean:
        out["lean"]=lean_check(args.lean)
    print(json.dumps(out,sort_keys=True,indent=2))
    print("PASS - finite checks only")

if __name__=="__main__":
    main()
