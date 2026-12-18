# The least favorable boundary for a connected correlation

Here is a finite comparison used in the proposed question. We give the proof so the reduction does not depend on a priority claim. Consider any finite graph with weight
$$
 \exp\left(\sum_{ij}K_{ij}\sigma_i\sigma_j+\sum_i g_i\sigma_i\right),
 \qquad K_{ij}\ge0,\qquad \sigma_i=\pm1
$$
with each edge counted once. Write $C_g(i,j)$ for the covariance of the two spins. For real fields with $|g_i|\le h_i$ pointwise we have
$$
 C_h(i,j)\le C_g(i,j)\le C_0(i,j). \tag{1}
$$
The **upper** bound is [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/abs/2107.09243). It is a separate input. In particular (1) does not say that multiplying a mixed field by a positive scalar always decreases covariance.

## Two elementary ingredients for the lower bound

First, for **uncentered** expectations,
$$
 \langle\sigma_i\sigma_j\rangle_g\le\langle\sigma_i\sigma_j\rangle_h .
$$
Indeed add a fixed plus vertex and replace each field by an edge to it with magnitude $|g_i|$ and sign that of $g_i$. Mark an edge of magnitude $u$ open with probability $1-e^{-2u}$ on satisfaction of its sign constraint and zero otherwise. Summing out spins gives the positive random-cluster weight with cluster parameter two conditioned on consistency of the open signs: each component missing the fixed vertex contributes two choices. In particular the absolute raw expectation is bounded by the conditional probability of connection. Consistency is decreasing. Positive association of the ordinary ferromagnetic edge law and then increase of field magnitudes give the claim. For the ordinary law, edge opening conditional on all other edges has probability $p$ if already connected and $p/(2-p)$ otherwise, $p=1-e^{-2u}$. These increasing probabilities give the FKG lattice condition and monotonicity by ordered resampling.

Second, write $Z_U(K,h)$ for the partition function restricted to the graph induced by $U$ with restricted fields. At $h\ge0$ this is log-supermodular in $U$:
$$
 Z_{U\cup V} Z_{U\cap V}\ge Z_U Z_V .
$$
To see increasing returns, add a site $i$ outside a set $U$. This first gives a factor $2\cosh h_i$ and then adds edges from $i$ to $U$. Interpolate these couplings. Each log derivative is a raw pair expectation, nonnegative and increasing when the starting set is enlarged, by the positive edge representation (new edges from $i$ can only help). Thus the log increment increases with the set, proving the assertion.

## Duplicate spins

Take two independent replicas $\sigma,\sigma'$ with field $g$. For $D=\{i:\sigma_i\ne\sigma_i'\}$ and $U=D^c$ the unnormalized weight after summing over the spins is
$$
 W_g(D)=Z_D(2K,0)\,Z_U(2K,2g).
$$
Cross edges cancel, and the first replica on $D$ has zero field. Consequently
$$
 C_g(i,j)=2\,\mathbb E_{W_g}\left[
  1_{\{i,j\in D\}}\,\langle\sigma_i\sigma_j\rangle_{D,2K,0}\right].
$$
This follows by taking half the expectation of $(\sigma_i-\sigma_i')(\sigma_j-\sigma_j')$. The integrand increases with $D$, and $W_h$ is log-supermodular by the second ingredient and complementation.

Finally $W_g(D)/W_h(D)=Z_U(2K,2g)/Z_U(2K,2h)$ is increasing in $D$. In fact adding a vertex to $U$ first contributes the factor $\cosh(2g_i)/\cosh(2h_i)\le1$ to this ratio. Interpolate its incident edges; the log ratio has nonpositive derivative by the first ingredient, valid on every intermediate graph. Positive association under $W_h$ now gives the lower bound in (1) by weighting the increasing integrand by this increasing likelihood ratio and normalizing.

In our cube each exterior bond contributes $\pm\beta_c$ to the field at its interior endpoint, so the all-plus assignment realizes the envelope $h$. The inequalities sum for the variance of any nonnegatively weighted magnetization. For a mixture of boundary laws the lower bound persists by total variance; the upper bound need not. The distinction between the variance and the raw second moment matters.
