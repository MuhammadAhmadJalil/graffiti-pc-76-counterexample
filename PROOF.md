# Proof

## 1. Statement and notation

Let $t(G)$ denote the largest number of vertices of an induced tree in a simple connected graph $G$. For a vertex $v$, let $T(v)$ count the triangles containing $v$, and let $F(G)$ count the vertices attaining the maximum of $T(v)$. The average degree is $\bar d(G)$.

Graffiti.pc Conjecture 76 proposes $t(G)\ge F(G)/\lfloor\bar d(G)\rfloor$. We refute this for an infinite family, with positive denominator.

## 2. Construction and graph parameters

For an integer $h\ge2$, define the rooted tree $T_h$ by giving the root three children, all nonroot nonleaf vertices two children, and all leaves distance $h$ from the root. Thus all internal vertices have degree 3, while the leaves have degree 1.

There are $3\cdot2^{i-1}$ vertices at depth $i$ for $1\le i\le h$. The original tree has

$$
n_T=1+3(2^h-1),\qquad
I=3\cdot2^{h-1}-2,\qquad
\ell=3\cdot2^{h-1},
$$

where $I$ and $\ell$ are the numbers of internal vertices and leaves.

Let $G_h=L(T_h)$, the graph whose vertices are the edges of $T_h$, adjacent when the corresponding edges have an endpoint in common. As $T_h$ is a nonempty connected tree, $G_h$ is simple and connected.

The number of vertices of $G_h$ is

$$
N=|E(T_h)|=3(2^h-1).
$$

Each degree-3 tree vertex contributes exactly three distinct adjacency pairs in $G_h$; degree-1 vertices contribute none. Hence

$$
|E(G_h)|=3I,\qquad
\bar d(G_h)=\frac{6I}{N}=3-\frac1{2^h-1}.
$$

For every $h\ge2$, the floor of the average degree is therefore 2.

## 3. Triangle-count frequency

Any three mutually incident edges in a tree share a common endpoint: otherwise they form a cycle of length three in the original tree, impossible. Each degree-3 vertex gives exactly one triangle in the line graph.

Thus a vertex of $G_h$ corresponding to an edge of $T_h$ belongs to one triangle for each internal endpoint of that edge. Leaf edges have incident triangle count 1; internal-to-internal edges have count 2.

For $h\ge2$ such internal edges exist. The internal vertices induce a tree (a path between internal vertices cannot have a leaf as an intermediate vertex). Its number of edges is $I-1$, and consequently

$$
F(G_h)=I-1=3\cdot2^{h-1}-3.
$$

## 4. Exact induced-tree maximum

**Lemma.** For any tree $T$ with at least one edge, $t(L(T))$ equals the diameter of $T$ measured in edges.

*Proof.* An induced tree in $L(T)$ corresponds to a nonempty set of edges $S$ of $T$. Connectedness of the induced subgraph implies that those edges, together with their endpoints, form a connected subgraph of $T$. This is a tree. If a vertex has degree at least 3 in the selected subgraph, three selected incident edges create a triangle in the induced line graph, contradicting acyclicity. Therefore the selected subgraph is a path, and $|S|\le\operatorname{diam}(T)$. Conversely, the edges of a diameter path in $T$ induce a path in $L(T)$ with exactly $\operatorname{diam}(T)$ vertices: nonconsecutive edges of a simple path share no endpoint. This proves equality. $\square$

All vertices of $T_h$ are within distance $h$ of the root, so every pair has distance at most $2h$. Two depth-$h$ leaves in distinct root branches are at distance $2h$. By the lemma, $t(G_h)=2h$.

## 5. Explicit violation and infinite family

When $h=4$, the original tree has 46 vertices, including 22 internal vertices and 24 leaves; $G_4$ has 45 vertices and 66 edges. Its average degree is $44/15$, and 21 vertices attain the maximal triangle count of 2. Therefore

$$
t(G_4)=8<\frac{21}{2}.
$$

In general the proposed right-hand side is

$$
\frac{F(G_h)}{\lfloor\bar d(G_h)\rfloor}
=\frac{3(2^{h-1}-1)}2.
$$

The difference from $2h$ is positive at $h=4$ (equal to $5/2$). Increasing $h$ by one increases the proposed bound by $3\cdot2^{h-2}$ and the actual maximum by just 2, so the difference remains positive for every $h\ge4$.

Moreover,

$$
\frac{F(G_h)}{\lfloor\bar d(G_h)\rfloor\,t(G_h)}
=\frac{3(2^{h-1}-1)}{4h}\longrightarrow\infty.
$$

The failure is not confined to a single graph; the proposed lower bound exceeds the actual induced-tree maximum by an arbitrarily large factor.

## Source

Ermelinda DeLaViña, *Written on the Wall II: Conjectures of Graffiti.pc*, Conjecture 76 (announced April 4, 2004), official archive:
https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html

November 6, 2026 snapshot, p. 45:
https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=45

The snapshot lists Conjecture 76 as open. Historical priority has not been independently established.
