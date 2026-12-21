"""Exact structural and computational verification; Python standard library."""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json


def build_tree(h):
    assert h >= 2
    edges = []
    level = [0]
    n = 1
    for d in range(h):
        nxt = []
        for u in level:
            for _ in range(3 if d == 0 else 2):
                edges.append((u,n))
                nxt.append(n)
                n += 1
        level = nxt
    return n, edges


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for u,v in edges:
        assert 0 <= u < v < n and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def line_graph(n, edges):
    incident = [[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        incident[u].append(i)
        incident[v].append(i)
    pairs = sorted({tuple(sorted(pair)) for ids in incident
                    for pair in combinations(ids,2)})
    return pairs


def bfs(adj, start):
    dist = {start:0}
    parent = {start:None}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in sorted(adj[u]):
            if v not in dist:
                dist[v]=dist[u]+1
                parent[v]=u
                q.append(v)
    return dist,parent


def tree_diameter(adj):
    # Two BFS sweeps give the exact diameter of a tree.
    d,_=bfs(adj,0)
    assert len(d)==len(adj)
    u=max(d,key=d.get)
    d,parent=bfs(adj,u)
    v=max(d,key=d.get)
    diameter=d[v]
    path=[v]
    while path[-1]!=u:
        path.append(parent[path[-1]])
    return diameter,path[::-1]


def analyze(h):
    n,edges=build_tree(h)
    ta=adjacency(n,edges)
    assert len(edges)==n-1
    diameter,path=tree_diameter(ta)
    assert diameter==2*h
    ge=line_graph(n,edges)
    ga=adjacency(len(edges),ge)
    assert len(bfs(ga,0)[0])==len(ga)
    triangles=[sum(w in ga[v] for v,w in combinations(ns,2)) for ns in ga]
    histogram=Counter(triangles)
    F=histogram[max(histogram)]
    avg=Fraction(2*len(ge),len(ga))
    bound=Fraction(F,avg.numerator//avg.denominator)
    edge_ids={e:i for i,e in enumerate(edges)}
    witness=[edge_ids[tuple(sorted((u,v)))] for u,v in zip(path,path[1:])]
    for i,j in combinations(range(len(witness)),2):
        assert (witness[j] in ga[witness[i]])==(j==i+1)
    # By the lemma in PROOF.md, the diameter equals the true maximum.
    assert len(ga)==3*(2**h-1)
    assert len(ge)==3*(3*2**(h-1)-2)
    assert avg==3-Fraction(1,2**h-1)
    assert max(histogram)==2 and F==3*2**(h-1)-3
    assert diameter==len(witness)
    return dict(depth=h,tree_vertices=n,tree_edges=edges,
                line_graph_vertices=len(ga),line_graph_edges=ge,
                diameter_path=path,induced_tree_witness=witness,
                average_degree=str(avg),
                triangle_histogram={str(k):v for k,v in sorted(histogram.items())},
                maximum_triangle_frequency=F,induced_tree_order=diameter,
                conjectured_bound=str(bound))


def main():
    explicit=analyze(4)
    stored=json.loads(Path(__file__).with_name("graph.json").read_text())
    assert json.loads(json.dumps(explicit))==stored
    assert (explicit["tree_vertices"],explicit["line_graph_vertices"],
            len(explicit["line_graph_edges"]),explicit["average_degree"],
            explicit["maximum_triangle_frequency"],explicit["induced_tree_order"],
            explicit["conjectured_bound"])==(46,45,66,"44/15",21,8,"21/2")
    print("Explicit depth-4 counterexample verified.")
    print("Triangle histogram:",explicit["triangle_histogram"])
    print("Induced path witness:",explicit["induced_tree_witness"])
    print("\nFamily checks:")
    for h in range(2,10):
        r=analyze(h)
        t=r["induced_tree_order"]
        bound=Fraction(r["conjectured_bound"])
        assert (bound>t)==(h>=4)
        print(f"h={h}: n={r['line_graph_vertices']}, avg={r['average_degree']}, "
              f"F={r['maximum_triangle_frequency']}, t={t}, bound={bound}, gap={bound-t}")
    print("\nAll exact checks passed. The upper bound uses the structural lemma.")


if __name__=="__main__":
    main()
