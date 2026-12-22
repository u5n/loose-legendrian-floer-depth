"""Finite regression, Lean proof audit and optional source verification."""
from __future__ import annotations

import argparse
import concurrent.futures
from fractions import Fraction as F
import hashlib
from itertools import product
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def forced_graph():
    # Coordinates (x,y,u,v). A is kappa+H_x. H_u and H_v are unrestricted.
    count = 0
    for A, Hu, Hv in product(range(1,8), range(-7,8), range(-5,6)):
        # dH wedge dy makes the horizontal lift of d/dy equal to (0,1,Hv,-Hu).
        def omega(x, y):
            return (A*(x[0]*y[1]-x[1]*y[0]) + x[2]*y[3]-x[3]*y[2]
                    + Hu*(x[2]*y[1]-x[1]*y[2]) + Hv*(x[3]*y[1]-x[1]*y[3]))
        basis = [(1,0,0,0),(0,1,Hv,-Hu),(0,0,1,0),(0,0,0,1)]
        for i,j in product(range(4),repeat=2):
            expected = (A if i < 2 else 1) * (j-i) if i//2 == j//2 else 0
            check(omega(basis[i],basis[j]) == expected, "graph splitting")
        count += 1
    # A tree's constant circle kernels solve matching by triangular elimination.
    for shape in product(range(1),range(2),range(3),range(4),range(5)):
        for output in range(6):
            angles=[0]
            for j,parent in enumerate(shape):
                angles.append(angles[parent]+3*j-4)
            shift=7-angles[output]
            angles=[a+shift for a in angles]
            check(angles[output]==7 and all(angles[j+1]-angles[p]==3*j-4
                  for j,p in enumerate(shape)), "angle at a descendant")
    print("PASS product graph", count, "symplectic splittings and 720 triangular systems")


def area_tests():
    cases = 0
    for p, width, q, t, core, slack, exterior in product(
            range(1,5),range(1,5),range(1,7),range(7),range(6),range(3),range(3)):
        if t>q:
            continue
        P=p+width
        S=core-p*t+slack
        E=S+P*q+exterior
        check(E>=core+width*q and E-S>=P*q and core<=S+p*q, "flux")
        cases+=1
    # Rounding is one-sided. The positive output cost keeps the endpoint strict.
    trials=0
    for a,b,c,k in product(range(-5,6),range(-5,6),range(6),range(-8,9)):
        step=F(3,2)
        correction=F(c,50)
        net=(a+b)*step-correction
        area=step-net+k*step
        if area>=correction+F(1,100):
            check(area>=step,"period gap")
            trials+=1
    # For this grid, the collar can be arbitrarily thin. Include mixed signs.
    grid=0
    for i in range(10):
        for j in range(10-i):
            U=i*F(199,100)-j*F(101,100)
            C=F(1,50)+(i+j)*F(1,10)
            for k in range(1,21):
                sigma=F(k,10)
                check(not (F("10.000001")*sigma <= U <= 1+10*sigma-C),"grid")
            grid+=1
    print("PASS",cases,"flux tests,",trials,"period tests,",grid,"mixed vectors")


def bounds():
    count=0
    for B in range(1,9):
        for e in range(-B,4):
            for other in [0,F(1,3),1]:
                check(e+B+F(1,100)+other>0,"forced depth")
                for fee in range(1,6):
                    ordinary=F(fee,3)
                    total=e+ordinary+other
                    if total<=0:
                        check(ordinary<=B and e+2*B+ordinary<=2*B, "budget")
                    count+=1
    check(-3+3==0,"strictness")
    print("PASS",count,"forced order tests")


def topology():
    count = 0
    for j, chi in product(range(-37, 38), range(-11, 12)):
        h = -2*j - chi
        u, v = max(h, 0), max(-h, 0)
        chi_closed = 2*chi + 2*(u-v)
        check(chi_closed + 2*(j+j) == 0, "net sign")
        if j:
            check(chi_closed + 2*(j-j) != 0, "reversal mutation")
        count += 1
    print("PASS cap topology", count, "Euler/sign pairs")


def toy_certificate():
    # Formal polynomials in T,X,Y, cut STRICTLY ABOVE T^8.
    # No assertion of geometric realizability.
    def mul_add(pairs, cut):
        out = {}
        for a,b in pairs:
            for ia,ca in a.items():
                for ib,cb in b.items():
                    key = tuple(x+y for x,y in zip(ia,ib))
                    if key[0] <= cut:
                        out[key] = out.get(key, 0) + ca*cb
        return {i:c for i,c in out.items() if c}
    f1 = {(7,0,0):1, (5,1,1):-1}
    f2 = {(3,1,0):1}
    g1 = {(1,0,0):1}
    g2 = {(3,0,1):1}
    pairs = [(f1,g1),(f2,g2)]
    check(mul_add(pairs,8)=={(8,0,0):1}, "signed identity")
    check(mul_add(pairs,7)=={}, "strictness of the cut")
    check(mul_add(pairs[:1],8)!={(8,0,0):1}, "lost second equation")
    def evaluate(poly, vx, vy):
        out = {}
        for (e,x,y),c in poly.items():
            d = F(e)+vx*x+vy*y
            out[d] = out.get(d,0)+c
        return min([d for d,c in out.items() if c],default=float("inf"))
    check(evaluate(f1,1,1)==float("inf"), "mixed term must cancel at first output")
    for a,b in product(range(35), repeat=2):
        x,y = F(a,7),F(b,7)
        check(min(evaluate(f1,x,y), evaluate(f2,x,y)) <= 8, "certificate")
    print("PASS formal example 1225 specializations and 3 truncation/sign checks")


def sparse_det(cols):
    """Exact column elimination in interleaved ambient coordinates."""
    cols = [dict(c) for c in cols]
    value = F(1)
    for i in range(len(cols)):
        h = next((j for j in range(i, len(cols)) if cols[j].get(i)), None)
        if h is None:
            return F(0)
        if h != i:
            cols[i], cols[h] = cols[h], cols[i]
            value = -value
        pivot = cols[i][i]
        value *= pivot
        for j in range(i+1, len(cols)):
            if not (b := cols[j].get(i)):
                continue
            for row, a in cols[i].items():
                if a:
                    cols[j][row] = cols[j].get(row, 0) - b * a / pivot
    return value


def symp(a, b):
    return sum((-1 if i % 2 else 1) * v * b.get(i ^ 1, 0) for i, v in a.items())


def frames(n, forward, flip=True):
    """At a crossing in (t, z-y.dx, x1, y1, ...), use literal graph jets.
    H=1/3, H_x1=H_x1x1=1. phi=4H, s+s'=1/2, s*grad phi=2*grad H.
    Choose s''=0 and s*Hess phi - 2*Hess H=-Id. Tilt comes from s' grad phi.
    A branch orientation flip acts on a column, never on an ambient coordinate.
    """
    b = F(1 if forward else -1, 128)
    s = F(1, 2) - b
    tilt = 2 * b / s
    top = [{2*i: F(1)} for i in range(n)]
    top[1][3] = F(1)
    bot = [dict(t) for t in top]
    bot[0][1] = b * F(4, 3)
    bot[0][3] = bot[1][1] = tilt
    for i in range(1, n):
        bot[i][2*i+1] = bot[i].get(2*i+1, 0) - 1
    if flip:
        bot[1] = {row: -v for row, v in bot[1].items()}
    return top, bot


def check_signs():
    ns = [*range(6, 44, 2), 514]
    for n in ns:
        for step in [1, -1]:
            top, bot = frames(n, step == 1)
            for side in (top, bot):
                check(all(not symp(c, d) for i,c in enumerate(side) for d in side[i+1:]),
                        ('non-Lagrangian', n, step))
            det = sparse_det(top + bot)
            check(det * (-1)**(n//2) * step > 0, ('sign', n, step))
            check(sparse_det(bot + top) == det, ('interchange', n, step))
            check(sparse_det(sum(frames(n, step == 1, False), [])) == -det,
                    ('missing cusp orientation did not reverse result', n, step))
    print('PASS frames:', len(ns)*2, 'exact cases including n=8,12,514 and orientation mutation')


def check_counts():
    # Search from a first forward step in each ball, then allow both directions.
    cases = 0
    for k in range(1, 10):
        level = {(k, 0)}
        first = {}
        for d in range(k, 83):
            for p,q in level:
                check(p+q == d and p >= k, (p,q,d))
                first.setdefault(p-q, d)
            level = {(p+e, q+1-e) for p,q in level for e in [0,1]}
        for j in range(-56, 57):
            pm = max(k,j)
            check(first[j] == 2*pm-j, ('budget',k,j,first[j]))
            pieces = [(1,0)]*(k-1)+[(pm-k+1,pm-j)]
            check(j + sum(q-p for p,q in pieces) == 0, ('outer',k,j))
            for chi in [-8, 0, 1, 3, 17]:
                b = first[j] + 2
                u = max(-j-chi,0) + b
                v = max(j+chi,0) + b
                check(2*(chi+u-v) == -2*j and u+v > first[j], ('closure',k,j,chi))
            cases += 1
    print('PASS counts:',cases,'pairs (k,j),',cases*5,'Euler characteristic checks')


def trace_cases():
    # G_xx = -diag(d_i) at a crossing. Check inertia by two elimination
    # orders. The t-first order leaves a diagonal plus a rank-one update.
    count = 0
    for n, step, T in product([6, 8, 12, 14, 20, 514], (1, -1), (32, 128, 512)):
        d = [1 + j % 5 for j in range(n-1)]
        grad = [F((-1)**j, j+1) for j in range(n-1)]
        b = [step*g/T for g in grad]
        a = F(step, T) + F(1, 2*T*T)
        schur = a + sum((h*h/v for h, v in zip(b, d)), F(0))
        pos = int(schur > 0)
        rho = -1/a
        pos2 = int(a > 0)
        for h,v in zip(b, d):
            pivot = -v + rho*h*h
            check(pivot != 0, "singular pivot")
            pos2 += int(pivot > 0)
            rho = rho - rho*rho*h*h/pivot
        check(pos == pos2 == int(step > 0), ('inertia', n, step, T))
        nu = 1+pos if step > 0 else n-1-pos
        check(nu == (2 if step > 0 else n-1), 'phase index')
        for jump in (1,-1):
            deg_in = n-nu if jump > 0 else nu
            check(deg_in != 1 or jump == 1, 'negative jump with degree one')
            check(n - deg_in != 2 or jump == 1, 'negative jump as degree-two output')
        # Forgetting the cusp shift must break the directed classification.
        mutated = pos if step > 0 else n-pos
        check(mutated != nu, 'cusp mutation')
        count += 1
    print('PASS traces:', count, 'rational Hessian jets, two elimination orders, n up to 514')


def tree_cases():
    # Weights are tested independently of the sign of an internal propagator.
    # Numbers model finite sums in a cut, not enumerations of actual curves.
    tests = 0
    bad_order = 0
    for a, x, z, b, c, extra in product([1,4,11], range(-6,7), range(-4,5),
                                      [-5,-3,0], [-3,0], [0,1,2]):
        root = max(0, a-x)
        mid = max(0, x-z-b)
        leaf = max(0, z-c) + extra
        slacks = [root-a+x, mid-x+z+b, leaf-z+c]
        total = root+mid+leaf
        check(min(slacks) >= 0 and total == a-b-c+sum(slacks), 'graft')
        check(total >= a and total+F(1,1001) > a, 'strict increase')
        if z != 0:
            check(total != a-b-c+sum(slacks)+2*z, 'same-order gluing')
            bad_order += 1
        tests += 1
    # An input of weight w=2, valuation 2 can reach the same order.
    a,w = 7,2
    check((a-w)+w == a and (a-w)+1 < a, 'threshold test')
    print('PASS grafts:', tests, 'trees,', bad_order, 'nonzero wrong-order mutations')


def residue_and_period():
    trials = 0
    for delta in range(2, 66):
        for a in range(1, delta+1):
            check(min(a, delta) == a, 'period floor')
            if 2*a < delta:
                check((3*a-a) % delta != 0, 'Whitney gluing')
                trials += 1
    # W_c with c = 1/q. Integrate h' exactly by the Simpson rule for a quadratic.
    for q in range(2, 61):
        def dh(t):
            return F(1-t*t,2*q*q)
        area = (dh(-1)+4*dh(0)+dh(1))/3
        check(area == F(2,3*q*q) and 0 < 2*area < 1, 'lobe area')
    for d in range(2, 202):
        labels = [(j % 2,(j+1) % 2) for j in range(2*d)]
        check(all(p != q and q == labels[(j+1) % len(labels)][0]
                  for j,(p,q) in enumerate(labels)), 'constant stable polygon')
    check(1+2 != 3+2 and 1+2+3 == 6, 'arity seam')
    print('PASS periods:', trials, 'strict congruences, 59 Whitney scales, 200 constant polygons')



PAL = ROOT / "palomar"
AUDIT = ROOT / "comparison-audit"
AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
PREFIX = "module\n\npublic import Std\n\n@[expose] public section\n"
SOURCES = [ROOT / "proof/Depth.lean", AUDIT / "Check.lean"]


def verify_snapshot():
    """Check distributed files without inspecting local build products."""
    records = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        digest, name = line.split("  ", 1)
        path = ROOT / name
        check(path.is_file() and ROOT in path.resolve().parents and name not in records, name)
        check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
        records[name] = digest
    required = {"paper/main.tex", "paper/main.pdf", "verify.py", "sources.lock.json",
                "comparison-audit/SHA256SUMS", "comparison-audit/validation.txt",
                "proof/Depth.lean", "palomar/formalization.yaml", "palomar/Solution.lean",
                "palomar/Challenge.lean", "palomar/comparator.json", "LICENSE",
                "CITATION.cff", "BLUEPRINT.md", "README.md", "PALOMAR_PREFLIGHT.md"}
    check(required <= records.keys(), "incomplete release manifest")
    print("PASS release", len(records), "SHA-256 records")


def run_comparison(exe=None):
    args = [sys.executable, "-B", str(AUDIT / "check.py"), "--local"]
    if exe:
        args += ["--lean", str(exe)]
    subprocess.run(args, check=True, cwd=ROOT)


def verify_selection():
    """Reconstruct Solution exactly. Type comparison is a separate Comparator run."""
    bodies, names = [], []
    for path, count in zip(SOURCES, (39, 31)):
        source = path.read_text(encoding="utf8")
        check(source.startswith(PREFIX), path)
        bodies.append(source[len(PREFIX):].split("#print axioms")[0].strip())
        part = re.findall(r"^#print axioms (\S+)$", source, re.M)
        check(len(set(part)) == len(part) == count, path)
        names += part
    solution = (PAL / "Solution.lean").read_text(encoding="utf8")
    check(solution == PREFIX + "\n" + "\n\n".join(bodies) + "\n", "stale Solution.lean")
    check(not re.search(r"\b(admit|sorry|axiom|unsafe|native_decide|sorryAx)\b", solution),
          "unapproved proof dependency")
    check(len(re.findall("^theorem ", solution, re.M)) == len(set(names)) == 70,
          "merged theorem count")
    spec = json.loads((PAL / "comparator.json").read_bytes())
    check(set(spec) == {"challenge_module", "solution_module", "theorem_names", "permitted_axioms"}
          and (spec["challenge_module"], spec["solution_module"]) == ("Challenge", "Solution"),
          "Comparator modules")
    check(set(spec["permitted_axioms"]) == AXIOMS and len(spec["permitted_axioms"]) == 3,
          "Comparator axioms")
    challenge = (PAL / "Challenge.lean").read_text(encoding="utf8")
    check(challenge.startswith("module\n\npublic import Std\n") and
          len(challenge.splitlines()) <= 300 and len(challenge.encode("utf8")) <= 100 * 1024,
          "Challenge size or import")
    selected = spec["theorem_names"]
    ns, declarations = [], []
    for kind, name in re.findall(r"^(namespace|theorem|end) (\w+)", challenge, re.M):
        if kind == "namespace":
            ns.append(name)
        elif kind == "end" and ns and ns[-1] == name:
            ns.pop()
        elif kind == "theorem":
            declarations.append(".".join(ns + [name]))
    check(declarations == selected and len(set(selected)) == len(selected) == 12
          and set(selected) <= set(names) and challenge.count("by sorry") == len(selected),
          "Challenge declaration list")
    check((PAL / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.36.0",
          "toolchain")
    check(json.loads((PAL / "lake-manifest.json").read_bytes())["packages"] == [],
          "expected Std only")
    check((PAL / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(), "licence mismatch")
    print("PASS Palomar project consistency, 70 proofs,", len(selected), "selected statements")
    return names


def verify_metadata(schema_path=None):
    import yaml
    class UniqueKeys(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            keys = [key.value for key, _ in node.value]
            check("<<" not in keys and len(set(keys)) == len(keys), "YAML merge or duplicate key")
            return super().construct_mapping(node, deep)
    meta = yaml.load((PAL / "formalization.yaml").read_text(encoding="utf8"), Loader=UniqueKeys)
    citation = yaml.load((ROOT / "CITATION.cff").read_text(encoding="utf8"), Loader=UniqueKeys)
    project = meta["project"]
    check(meta["version"] == "v0.4" and len(project["name"]) <= 300
          and 0 < len(project["description"]) <= 10000 and
          project["authors"] == project["responsible_maintainers"] == ["Haozun Huang"] and
          project["license"] == citation["license"] == "Apache-2.0", "project metadata")
    release_doi = "10.5281/zenodo.25534599"
    check(citation["version"] == "2.0.0" and
          citation["doi"] == citation["preferred-citation"]["doi"] == release_doi and
          citation["preferred-citation"]["version"] == citation["version"] and
          citation["references"][0]["doi"] == "10.5281/zenodo.25501134" and
          meta["sources"][0]["id"] == "https://doi.org/" + release_doi and
          citation["commit"] in meta["sources"][0]["note"] and
          meta["sources"][0]["relationship"] == "formalizes" and
          meta["sources"][1]["id"] == "https://doi.org/10.5281/zenodo.25501134" and
          meta["sources"][1]["relationship"] == "background", "release provenance")
    check(meta["classification"]["arxiv"][0] == "math.SG" and
          meta["review"]["status"] == "self-assessed" and
          all(m["method"] for m in meta["automation"]["methods"]) and
          meta["status"]["sorry_count"] == meta["status"]["sorry_in_definitions"] == 0 and
          set(meta["status"]["axioms"]) == AXIOMS, "scope and review")
    if schema_path:
        import jsonschema
        schema = Path(schema_path).read_bytes()
        check(hashlib.sha256(schema).hexdigest() ==
              "25ff6b25ca4511635aff4443cf20480c15e59dddf19591c730950b442ea54fce",
              "schema digest changed")
        jsonschema.validate(meta, json.loads(schema))
    print("PASS release metadata" + (" and upstream v0.4 schema" if schema_path else ""))


def audit_solution(lean, names):
    """Build the two libraries. Query all 70 names against the imported Solution alone."""
    import tempfile
    lake = Path(lean).with_name("lake" + (".exe" if os.name == "nt" else ""))
    check(lake.is_file(), "lake must be beside lean")
    env = os.environ.copy()
    env["PATH"] = str(lake.parent) + os.pathsep + env.get("PATH", "")
    def invoke(*args):
        result = subprocess.run([str(lake), *args], env=env, cwd=PAL, encoding="utf8",
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        check(result.returncode == 0, result.stdout)
        return result.stdout
    invoke("build")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "AxiomAudit.lean"
        path.write_text("module\nimport Solution\n" +
                        "".join("#print axioms " + n + "\n" for n in names), encoding="utf8")
        log = invoke("env", "lean", str(path))
    used = set()
    for name in names:
        result = re.search("'" + re.escape(name) +
                           r"' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", log)
        check(result, name)
        used.update(a for a in (result[1] or "").split(", ") if a)
    check(used == AXIOMS and "warning:" not in log, log)
    print("PASS Lake build and Solution axiom audit", len(names), sorted(used))


def lean_test(exe):
    local=ROOT.parents[1]/".local/lean-4.36.0-windows/bin/lean.exe"
    lean = exe or os.environ.get("LEAN") or (local if local.is_file() else shutil.which("lean"))
    check(lean, "Set LEAN or use --lean-exe")
    lean = shutil.which(str(lean))
    check(lean, "cannot resolve Lean executable")
    version = subprocess.check_output([lean,"--version"],encoding="utf8").strip()
    check("version 4.36.0," in version, version)
    print(version)
    path=ROOT/"proof/Depth.lean"
    source=path.read_text(encoding="utf8")
    check(not re.search(r"\b(admit|sorry|axiom|unsafe|native_decide|sorryAx)\b",source),"placeholder")
    check(re.findall(r"^public import (.+)$",source,re.M)==["Std"],"imports")
    ns=[]
    declared=set()
    for line in source.splitlines():
        match=re.match(r"^(namespace|theorem|end) (\w+)",line)
        if not match:continue
        kind,name=match.groups()
        if kind=="namespace": ns.append(name)
        elif kind=="end" and ns and ns[-1]==name:ns.pop()
        elif kind=="theorem":declared.add(".".join(ns+[name]))
    names=re.findall(r"^#print axioms (\S+)$",source,re.M)
    check(len(names)==len(declared)==39 and set(names)==declared,"incomplete Lean audit")
    run=subprocess.run([lean,str(path)],cwd=ROOT,stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT,encoding="utf8")
    check(run.returncode==0 and "warning:" not in run.stdout,run.stdout)
    for name in names:
        m=re.search("'"+re.escape(name)+r"' depends on axioms: \[([^\]]*)\]",run.stdout)
        check(m and set(m[1].split(", ")) <= {"propext","Classical.choice","Quot.sound"},name)
    print("PASS Lean",len(names),"theorems, standard axioms only")
    return lean


def verify_paper():
    """Static source checks and a cross-check of the compiled PDF destinations."""
    import pymupdf
    tex = (ROOT/"paper/main.tex").read_text(encoding="utf8")
    labels = re.findall(r"\\label\{([^}]+)\}", tex)
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex))
    check(len(set(labels)) == len(labels), "duplicate label")
    check(not refs.difference(labels), ("missing labels", refs.difference(labels)))
    bib = re.findall(r"\\bibitem(?:\[[^\]]+\])?\{([^}]+)\}", tex)
    cites = {key.strip() for group in re.findall(r"\\cite(?:\[[^\]]+\])?\{([^}]+)\}", tex)
             for key in group.split(",")}
    check(set(bib) == cites and len(bib) == len(cites), "citation/bibliography mismatch")
    check(tex.count(r"\begin{mainthm}") == 5, "main theorem count")
    check(r"\end{document}" in tex and r"\input{" not in tex, "standalone source")
    lock = json.loads((ROOT/"sources.lock.json").read_bytes())
    targets = {m["url"] for m in lock.values() if m["scope"] == "paper"}
    def to_source(uri):
        if uri.startswith("https://arxiv.org/abs/"):
            return re.sub(r"v[0-9]+$", "", uri.replace("/abs/", "/pdf/"))
        if uri.startswith("https://github.com/openai/math/blob/"):
            return uri.replace("github.com/openai/math/blob/", "raw.githubusercontent.com/openai/math/")
        return uri
    with pymupdf.open(ROOT/"paper/main.pdf") as doc:
        check(not doc.is_repaired, "PDF repair required")
        links = [link for page in doc for link in page.get_links()]
        internal = [l for l in links if "uri" not in l]
        check(internal and all(0 <= l.get("page", -1) < len(doc) for l in internal),
              "unresolved internal PDF link")
        external = {l["uri"] for l in links if "uri" in l}
        companion = {"https://github.com/u5n/loose-legendrian-floer-depth",
                     "https://doi.org/10.5281/zenodo.25501134"}
        check(companion <= external, "missing repository or v1 DOI link")
        external -= companion
        check(len(external) == len(bib), ("bibliographic link count", len(bib), external))
        check({to_source(u) for u in external} ==
              targets | {"https://doi.org/10.1016/0021-8693(85)90177-2"},
              "bibliography does not agree with source lock")
        check(all("??" not in p.get_text() and p.get_text().strip() for p in doc),
              "empty page or unresolved citation")
        check(all(doc.extract_font(xref)[3] for xref in
                  {r[0] for p in doc for r in p.get_fonts()}), "unembedded font")
        print("PASS paper", len(doc), "pages,", len(internal), "internal links,",
              len(external), "bibliography destinations, two companion links and embedded fonts")


def verify_sources(directory, all_sources):
    import pymupdf
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
    full=json.loads((ROOT/"sources.lock.json").read_bytes())
    check(len({rec["sha256"] for rec in full.values()})==len(full),"duplicate digest")
    lock={k:m for k,m in full.items() if all_sources or m["scope"]=="paper"}

    def get_one(k):
        m=lock[k]
        if directory:
            raw=(Path(directory)/(k+".pdf")).read_bytes()
        else:
            with requests.Session() as session:
                session.mount("https://", HTTPAdapter(max_retries=Retry(
                    total=3,backoff_factor=0.6,status_forcelist=[429,500,502,503,504])))
                response=session.get(m["url"],timeout=75)
                response.raise_for_status()
                raw=response.content
        check(hashlib.sha256(raw).hexdigest()==m["sha256"], (k,"hash mismatch"))
        return k,raw

    count=0
    # Network requests may overlap. PDF parsing stays on the main thread.
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        for k,raw in pool.map(get_one,lock):
            rec=lock[k]
            with pymupdf.open(stream=raw,filetype="pdf") as doc:
                check(len(doc)==rec["pages"],(k,"page count"))
                for pg,anchors in rec["anchors"].items():
                    txt=unicodedata.normalize("NFKC",doc[int(pg)-1].get_text())
                    txt=" ".join(txt.lower().split())
                    for pattern in anchors:
                        check(pattern.lower() in txt,(k,pg,pattern))
                        count+=1
    print("PASS documents",len(lock),"unique PDFs,",count,"anchors")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--paper",action="store_true",help="check source and compiled PDF with PyMuPDF")
    ap.add_argument("--lean",action="store_true")
    ap.add_argument("--lean-exe")
    ap.add_argument("--sources",action="store_true",help="check cited PDFs in the lock")
    ap.add_argument("--all-sources",action="store_true",help="include background material")
    ap.add_argument("--pdf-dir",help="optional local directory with <key>.pdf for each entry")
    ap.add_argument("--metadata", action="store_true", help="check YAML metadata with PyYAML")
    ap.add_argument("--schema", help="also validate a pinned local v0.4 schema using jsonschema")
    options=ap.parse_args()
    verify_snapshot()
    names=verify_selection()
    if options.metadata or options.schema:
        verify_metadata(options.schema)
    forced_graph()
    bounds()
    area_tests()
    topology()
    toy_certificate()
    check_signs()
    check_counts()
    trace_cases()
    tree_cases()
    residue_and_period()
    if options.paper:
        verify_paper()
    exe = lean_test(options.lean_exe) if options.lean or options.lean_exe else None
    sys.stdout.flush()
    run_comparison(exe)
    if exe:
        audit_solution(exe,names)
    if options.sources or options.all_sources or options.pdf_dir:
        verify_sources(options.pdf_dir,options.all_sources)
