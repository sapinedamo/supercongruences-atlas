# Catalan transforms at general parameters

[Four bases and original proof](DUAL_81.md#a-proposed-proof-of-all-eight-congruences-in-613) · [Exact checks](../tools/check_catalan82.py) · [Sun, 6.13](https://arxiv.org/pdf/1512.00712v5#page=32)

This generalizes the proposal for DUAL-13 and does not increase the number of source problems. Define $c=-x(1+x)$ and
$$
A_j=\binom{x}j\binom{-1-x}j,\quad
G_n=\sum_{j=0}^n(-1)^j\binom nj A_j,\quad
V_n=\sum_{j=0}^n(-1)^j\binom nj\frac{A_j}{j+1}.
$$
For every positive integer $N$ in characteristic zero with $c\ne0$, take $P=G_N$, $R=G_{N-1}$ and $H=N^2(R-P)$. The two exact identities are
$$
\begin{aligned}
c^2\sum_{n<N}V_n^2&=c\sum_{n<N}G_n^2-PH,\\
c^2\sum_{n<N}(n+1)V_n^2&=cN^2PR/2-NPH+(c+1)H^2/(2c).
\end{aligned}
$$
Indeed, Pascal's identity gives $G_n-G_{n+1}=\sum_{j=0}^n(-1)^j\binom nj A_{j+1}$. Multiply by $n+1$ and use $(n+1)\binom nj=(j+1)(\binom nj+\binom n{j+1})$. The coefficient becomes $(j+1)A_{j+1}-jA_j=cA_j/(j+1)$. Thus $(n+1)^2(G_n-G_{n+1})=c(n+1)V_n=c\sum_{j\le n}G_j$. Apply [the two telescopings](DUAL_81.md#two-exact-telescopings) with $p$ replaced by $N$ before reduction. Substituting $M=N^2PR+H^2/c$ gives both identities.

For an odd prime $p$ and $x\in\mathbb Z_p$ with $c$ a unit let $s$ be the least residue, $\delta=(x-s)/p$, $u=1+\delta(1+\delta)$ and $e=(-1)^s$. The [endpoint proof](DUAL_81.md#endpoint-cancellation) works without the rational specialization. Its last step now gives $A_p\equiv-\delta(1+\delta)(1+2pH_s)\bmod p^2$, so $P\equiv u(1+2pH_s)$, $R\equiv e(1-2pH_s)$ at length $p$. Consequently
$$
\begin{aligned}
\sum_{n<p}V_n^2&\equiv Z/c+p^2u(u-e)/c^2\pmod{p^3},\\
\sum_{n<p}(n+1)V_n^2&\equiv p^2eu/(2c)+p^3u(u-e)/c^2\pmod{p^4}.
\end{aligned}
$$
Here $Z=\sum_{n<p}G_n^2$. At $p>3$, [Wang and Wang, Theorem 1.1](https://arxiv.org/abs/2506.18287) gives $Z\equiv ep(1+2\delta)/(1+2x)\bmod p^3$ for $x\ne-1/2$. For $s=(p-1)/2$ that fraction cancels to $e$, with $x=-1/2$ itself covered by [Long, Osburn and Swisher, Theorem 2(2)](https://arxiv.org/abs/1404.4723v2). At 3 use $Z=1+(1-c)^2+(1-3c/2+c^2/4)^2$. For $x=-1/d$ in the four rows of Sun 6.13, $\delta$ is $-1/d$ or $1/d-1$, giving $u=1-c$. In general these two quantities can differ.
 
The Python script checks 96 specializations, 873 lifts representing every eligible residue modulo $p^2$ through $p=19$, and 18,371 exact length instances. These are rational computations on CPU.
