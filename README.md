# Central susceptibility with pinned surfaces

**Question.** In the three-dimensional critical nearest-neighbor Ising ferromagnet, is the variance of the central block magnetization with every exterior spin fixed to plus at least a size-independent fraction of its variance with free boundary?

Use the zero-field unit ferromagnet on $\mathbb Z^3$, with one interaction per undirected edge. Fix $\beta_c$ at the onset of spontaneous magnetization. The fluctuating volume is $\Lambda_{2n}=[-2n,2n]^3\cap\mathbb Z^3$, $n\ge1$ an integer. Free drops outgoing edges. A fixed boundary retains them with prescribed signs of the neighboring exterior spins. Write $S_n=\sum_{x\in\Lambda_n}\sigma_x$. The precise target is
$$
 \inf_{n\ge1}\ \min_{\tau}
 \frac{{\rm Var}_{\Lambda_{2n},\beta_c}^{\tau}(S_n)}
      {{\rm Var}_{\Lambda_{2n},\beta_c}^{\rm free}(S_n)}>0 .
$$
The minimum above ranges over all deterministic exterior assignments and is attained at all plus, by [the two-replica comparison](comparison.md). [Scale bounds and a planar check](scale.md) give a lower bound on smaller cubes and a sufficient criterion. The uniform three-dimensional claim remains a question.

This arose while studying [PC-1524](https://github.com/OpenRSI-Foundation/physics-commons/issues/2613), where control of a raw second moment somewhere in a clean region sufficed. Here the connected response on a prescribed macroscopic cube is at issue. Equal contributions (50% each): Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, proof development, tests and writing. Original text and data CC BY 4.0; original code Apache-2.0.

## Reproduce the finite checks

Run with Python 3.12.3 and assertions enabled; no additional packages:

~~~sh
python3 -B check.py
python3 -B controls.py
~~~

[Output](check_output.txt) · [Work log](log.md) · [Selected timed excerpts](trace.jsonl)

The scripts check the finite-graph reduction and pitfalls by exact rational arithmetic. They neither use a numerical estimate of the critical temperature nor check an asymptotic proof. In particular a counterexample would require a sequence, since every fixed finite ratio is strictly positive.
