# A counterexample to Erde's generalized knight-tour conjecture

A connected rectangular (1,8)-knight graph without a Hamiltonian cycle exists in every dimension $r\ge 2$. This disproves Conjecture 2 in Joshua Erde's 2012 preprint *Knight's Tours in Higher Dimensions*.

## Source and scope

Joshua Erde, *Knight's Tours in Higher Dimensions*, arXiv:1202.5548v1 (24 February 2012), p. 6, Conjecture 2. [Preprint](https://arxiv.org/abs/1202.5548) · [PDF, p. 6](https://arxiv.org/pdf/1202.5548#page=6).

The conjecture asserts that for every pair $a,b$ with $\gcd(a+b,a-b)=1$, there exists a dimension $r$ in which every connected rectangular $(a,b)$-knight graph admits a closed tour. A legal move changes two distinct coordinates by signed displacements of magnitudes $a$ and $b$, leaving all other coordinates unchanged. A closed tour is a Hamiltonian cycle.

We exhibit one fixed pair, $(a,b)=(1,8)$, and a counterexample in every dimension $r\ge2$. Its side lengths are all at least two and its total number of vertices is even.

## The two-dimensional board

Let $B=\{0,\ldots,23\}\times\{0,\ldots,8\}$. Mark the set

$$S=(\{0,\ldots,7\}\cup\{16,\ldots,23\})\times\{1,\ldots,7\}.$$

![The marked independent set on the 24 by 9 board](board.svg)

The board has 216 vertices and $|S|=112$, leaving 104 vertices outside $S$.

**Independence.** No legal move joins two marked vertices. If the displacement of magnitude eight is vertical, the endpoints must have row coordinates 0 and 8, both excluded from $S$. If it is horizontal, an eight-step displacement starting in either marked column block lands in the middle block (columns 8 through 15) or outside the board. Thus $S$ is an independent set.

**No closed tour.** In a Hamiltonian cycle, orient the cycle in either direction. Every vertex of an independent set has a successor outside that set, and these successors are distinct. Hence every independent set in a graph with a Hamiltonian cycle has size at most half the vertex count. Here $112>104$, so no Hamiltonian cycle exists. In fact, a Hamiltonian path would require $|S|\le |B\setminus S|+1$, so even an open tour is impossible.

**Connectivity.** Knuth's connectivity criterion (Theorem 1 in *Leaper Graphs*, arXiv:math/9411240) applies to the shorter side 9 and longer side 24: $\gcd(9,7)=1$, $24\ge 16$, and $9\ge 9$. Consequently the graph is connected. The included verifier independently checks this by breadth-first search.

## Extension to every dimension

For each integer $r\ge2$, define

$$B_r=B\times\{0,1\}^{r-2},\qquad S_r=S\times\{0,1\}^{r-2}.$$

For $r=2$ the product with zero additional coordinates is interpreted as the original board.

1. **Connectivity:** Fix the last $r-2$ coordinates. The resulting layer contains a connected copy of the two-dimensional knight graph. Whenever two layer labels differ in exactly one coordinate, the vertex with first two coordinates $(0,0)$ in one layer is adjacent to the vertex with first two coordinates $(8,0)$ in the other layer. This is a legal move with an eight-step displacement along the first axis and a one-step displacement along the changed layer axis. The graph of layer labels is connected (one can flip differing bits one by one). Hence the entire knight graph on $B_r$ is connected.
2. **Independence:** An eight-step displacement cannot fit along an axis of length two. It must therefore occur along the first or second axis. If it occurs along the first, an endpoint starting in a marked column block cannot land in a marked column. If it occurs along the second, the two row coordinates must be 0 and 8. Both cases exclude an edge within $S_r$, regardless of which axis carries the one-step displacement.
3. **Counting obstruction:** We have $|S_r|=112\cdot2^{r-2}$ and $|B_r\setminus S_r|=104\cdot2^{r-2}$. The former exceeds the latter by $8\cdot2^{r-2}$. Thus neither a Hamiltonian cycle nor a Hamiltonian path can exist.

Since the same pair $(1,8)$ satisfies the arithmetic hypothesis and violates the proposed conclusion for every $r\ge2$, no qualifying dimension exists for that pair. This refutes Conjecture 2 as stated. The proof is symbolic for all dimensions, not an extrapolation from finite computational tests.

## Reproduce the verification

Python 3, standard library only. From this repository's directory:

```sh
python verify.py
python verify.py --max-dimension 8
```

The script enumerates every legal edge in the requested boards, checks the independent set, counts both parts and runs breadth-first search. It also checks that the marked squares in `board.json` agree with the construction. The default verifies dimensions 2 through 6. Enumeration grows exponentially with dimension; the proof above applies without that computational limitation.

## Prior work and limitations

- Donald E. Knuth, *Leaper Graphs*, arXiv:math/9411240 (1994), [preprint](https://arxiv.org/abs/math/9411240), Theorems 1 and 7. Theorem 1 gives connectivity, and Theorem 7 already implies that the 24 by 9 board has no closed (1,8)-tour: its area 216 is below the lower bound $(4k+1)(4k+2)=306$ for $k=4$. The two-dimensional nonexistence is therefore not claimed as new. The independent-set certificate here is useful because it extends to every dimension.
- Joshua Erde, Bruno Golénia and Sylvain Golénia, *The Closed Knight Tour Problem in Higher Dimensions*, Electronic Journal of Combinatorics 19(4) (2012), P9, [arXiv:1202.5291](https://arxiv.org/abs/1202.5291), Conjecture 5.6. Its sufficiently-large-board conjecture is different and is not addressed here. Neither is Conjecture 1 in Erde's solo preprint.

Documented 7 December 2026. No claim of priority, minimality, or publication in a peer-reviewed journal is made.

## Files

- `README.md` — proof and source references.
- `verify.py` — reproducible graph verification.
- `board.json` — explicit base board and marked coordinates.
- `board.svg` — labeled visualization of the independent set.
- `LICENSE` — MIT license for repository materials.
