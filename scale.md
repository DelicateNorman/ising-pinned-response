# How far the comparison goes at criticality

On $\mathbb Z^3$ write $\Lambda_r=[-r,r]^3\cap\mathbb Z^3$. Use the nearest-neighbor ferromagnet at its critical inverse temperature $\beta_c$ for unit bonds counted once. Keep the spins of $\Lambda_{2n}$ variable. The free law drops outgoing edges; the law with pins retains them with prescribed exterior neighbors. Let $S_A=\sum_{x\in A}\sigma_x$. We compare variances of this **same** observable in this **same** volume. Write $m_n$ for the mean at zero in $\Lambda_n$ with **exterior** plus pins.

## Local deficit

For every $A\subset\Lambda_n$ and every deterministic assignment $\tau$,
$$
 0\le {\rm Var}_0(S_A)-{\rm Var}_\tau(S_A)
 \le |A|^2 m_n^2 . \tag{2}
$$
Here subscript $0$ means free. By [the finite comparison](comparison.md), it suffices for the right inequality to treat plus pins. Their raw second moment is at least the free one by ferromagnetic monotonicity. Each mean in the central cube is between zero and $m_n$: condition outside a translated radius-$n$ box around that site and maximize the conditioned mean by plus pins. Subtraction gives (2).

For any radius-$r$ cube $A$ in the central cube, $1\le r\le n$, the free variance in the outer volume is at least $c |A|r$. Indeed for $x$ in the middle half of $A$ and each cube $B$ centered at $x$ of integer radius from one to $\lfloor r/2\rfloor$, the finite-set criterion of [Duminil-Copin and Tassion, after Theorem 2.1](https://arxiv.org/abs/1502.03050) gives
$$
 \tanh(\beta_c)\sum_{u\in B,\ v\notin B,\ u\sim v}\langle\sigma_x\sigma_u\rangle_{B,0}\ge1.
$$
A strict reverse inequality on one finite set would persist to the right of criticality. Each shell therefore contributes a constant to the sum from $x$, since the multiplicity is at most six and free correlations increase with domain. Small radii follow from the diagonal. Thus
$$
 \frac{{\rm Var}_\tau(S_A)}{{\rm Var}_0(S_A)}
 \ge 1-C r^2 m_n^2 . \tag{3}
$$

## The full central cube

Take $r$ comparable to a small constant times $\min(n,1/m_n)$, rounded down. By (3) the variance ratio is at least $1/2$ there. For large $n$ this radius diverges by [continuity at criticality, Aizenman, Duminil-Copin and Sidoravicius, Corollary 1.5](https://arxiv.org/abs/1311.1937); for a bounded minimum use the uniform single-site variance lower bound $1-\tanh^2(6\beta_c)$ by conditioning on all neighbors. Pack at least $c(n/r)^3$ disjoint such cubes. The spin law with any deterministic exterior is positively associated by ferromagnetism, so cross covariances of their sums and the sum over the leftover sites are nonnegative. Therefore
$$
 \frac{{\rm Var}_\tau(S_{\Lambda_n})}{|\Lambda_n|}
 \ge c\min(n,1/m_n). \tag{4}
$$
This uses true variances; adding back squared means is not required. By [van Engelenburg et al., Theorem 1.1 and the discussion around (1.7)](https://arxiv.org/abs/2510.23423) the wired arm to radius $n+1$ is at least $c/(n+1)$; fixing that outer vertex layer corresponds to exterior pins on $\Lambda_n$. Thus $1/m_n$ is at most order $n$. If one invokes [Pei's recent preprint, Theorem 1.2](https://arxiv.org/abs/2612.12311), (4) gives at least $c_a n^a$ for any $0<a<1/88128$, and (3) gives ratio tending to one on radii $o(n^a)$. We separate that input from the proof of (2)–(4).

The shell bound already gives order at least $n$ for the free variance per site. The estimate in (4) **does not** give a uniform fraction of the actual free answer.

## A sufficient scaling condition and a two-dimensional check

The ratio would be bounded below in dimension $d$ if for some $0<q<d$ all three estimates held with positive constants independent of size:

* $m_n^2\le C n^{-q}$;
* the free variance of the whole radius-$r$ cube in itself is at least $c r^{2d-q}$;
* the free variance of the central cube in the outer volume is at most $C n^{2d-q}$.

Indeed choose $r=\lfloor\delta n\rfloor$. Apply (2) in that dimension to the central radius-$r$ cube. The free numerator before subtracting the deficit is at least the standalone free variance by domain monotonicity, and the relative error is at most $C'(r/n)^q$. Choose $\delta$ so this is below one half. Nonnegative covariances then extend the lower bound to the full central cube, giving the desired ratio using the third estimate. Constants for finitely many small sizes follow by strict positivity. Existence of matching exponents with unspecified subpower errors would not establish these constant-factor hypotheses.

This criterion works in the planar square model with $q=1/4$. By [Chelkak, Hongler and Izyurov, Theorems 1.1 and 1.2](https://arxiv.org/abs/1202.2838), the central plus mean is $O(n^{-1/8})$ and the free pair expectation between two separated interior subsquares of fixed proportions is at least $c r^{-1/4}$. Sum over those pairs. For the upper bound take points at maximum-norm distance $s\ge1$ and condition outside the square of radius $2s$ about the first point. If necessary first enlarge the free volume to contain that square, increasing the raw correlation. The raw field comparison in [the proof of (1)](comparison.md) bounds the conditional pair expectation by that for plus pins. Theorem 1.1 on the rescaled square gives $O(s^{-1/4})$, uniformly since both points stay away from the boundary and each other in rescaled units. Summing over $O(s)$ points per shell gives the third estimate. Plus pins one layer further out just correspond to fixing the next square boundary. These planar inputs are not assumed in three dimensions.
