# Counterexamples to Graffiti.pc Conjecture 76

A 45-vertex connected graph has largest induced tree order 8, whereas the conjectured lower bound is 21/2. An infinite family shows that the ratio between the proposed lower bound and the actual maximum is unbounded.

## Source

Ermelinda DeLaViña, *Written on the Wall II: Conjectures of Graffiti.pc*, Conjecture 76, announced April 4, 2004.

[Official archive](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) · [November 6, 2026 snapshot, p. 45](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=45)

The November 2026 snapshot lists the conjecture as open. Historical priority is not asserted.

For a simple connected graph $G$, let $t(G)$ be its largest induced tree order, $F(G)$ the number of vertices attaining the maximum incident triangle count, and $\bar d(G)$ the average degree. The conjecture proposes

$$
t(G)\ge \frac{F(G)}{\lfloor\bar d(G)\rfloor}.
$$

## Counterexample

Let $T_h$ have a root with three children, two children at each other nonleaf vertex, and all leaves at depth $h$. Let $G_h=L(T_h)$ be its line graph. For $h=4$:

| Quantity | Exact value |
|---|---:|
| Tree vertices | 46 |
| Graph vertices | 45 |
| Graph edges | 66 |
| Average degree | 44/15 |
| Maximum incident triangle count | 2 |
| Frequency of maximum | 21 |
| Largest induced tree order | 8 |
| Proposed lower bound | 21/2 |

For every $h\ge4$, the conjectured bound exceeds the true value:

$$
t(G_h)=2h,\qquad \frac{F(G_h)}{\lfloor\bar d(G_h)\rfloor}=\frac{3(2^{h-1}-1)}2.
$$

See [PROOF.md](PROOF.md) for the structural proof and unbounded-ratio result.

## Reproduce

Python 3.10+, no external packages.

~~~sh
python verify.py
~~~

- [graph.json](graph.json): labelled original tree, line graph and induced-tree witness.
- [verify.py](verify.py): independently constructs the graphs, counts triangles and verifies the exact parameters and witness.
- [results.txt](results.txt): recorded output.

The maximum induced tree order is certified by a structural theorem and an exact diameter computation, not brute force over every subset of the 45-vertex graph.
