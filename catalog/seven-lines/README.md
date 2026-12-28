# Seven Lines · a real CM catalogue

**[All 7,308 equations and proof locations](evaluations/)** · [Combined CSV](evaluations/equations.csv)

The expanded index gives a public reference or a draft location and the direct sum length for each presentation. It includes 3,654 arc inputs and 17 further entries alongside the original axis grid below. The 7,308 rows include six repeated pairs. Draft proofs remain under review.

[Browse the 3,637-row index](summary.csv) · [Error checks](bounds.csv) · [Full tables](data) · [Source preprint](https://hexagonmath.org/2612.09664v1)

This dataset evaluates seven published trinomial parametrizations on eleven real branches near the cusp. The grid has 910 imaginary quadratic order discriminants. The entries are numerical evaluations. A row count does not measure mathematical novelty, and different rows can represent equivalent periods. This directory is independent of the supercongruence status counts in the parent project.

## How to read a row

Let $T_n(b,c)=[r^n](r^2+br+c)^n$. Use the three pairs in the detailed CSV to form $a_n=z^n\prod_i T_n(b_i,c_i)$. The two comparisons are

$$
\sum_{n\ge0}a_n\ \simeq\ F,\qquad \sum_{n\ge0}(n+W)a_n\ \simeq\ C/\pi.
$$

For example, select VII-2a, positive branch, $N=9$. The point is $x=(2+10\sqrt2)/49$, $X=1/(256\cdot7^4)$ and $\lambda=3/40$. Use the central binomial factor $T_n(2,1)$ and two copies of $T_n(2-x,2)$ with $z=x/[4(1+x)(2+x)^2]$. The index gives $W\approx0.240449928572$ and $C\approx2.70185997924$.

The level $\ell$ is the integer after the hyphen. We use $\tau=i y$ with $y=\sqrt{N/\ell}$. If $N/\ell=a/b$ in lowest terms, $D=-4ab$ is the discriminant of the primitive equation $b\tau^2+a=0$. The sign selects the inverse near zero. This grid includes all integers from the indicated starting values to 256 and all intervening half-integers through 100.

| Line | Positive from | Negative from | Rows |
|---|---:|---:|---:|
| [VIII-6](data/VIII-6.csv) | 8 | 14 | 670 |
| [VII-14a](data/VII-14a.csv) | — | 3 | 351 |
| [VII-14b](data/VII-14b.csv) | 4 | 6 | 694 |
| [VII-2a](data/VII-2a.csv) | 8 | 36 | 626 |
| [VII-2b](data/VII-2b.csv) | 18 | 36 | 606 |
| [VII-34](data/VII-34.csv) | 4 | — | 349 |
| [IX-6](data/IX-6.csv) | 8 | — | 341 |

With the functions of the source preprint, $X=X_\ell(i y)=R(x)$, $E=-(d\log X/dy)/(2\pi)$ and $Z=E/\sqrt{G_\ell(X)}$. We compute

$$
\lambda=\frac{1/y+d\log Z/dy}{2\pi E},\quad
W=\beta(\theta\log R)\lambda-\alpha-\beta\theta\log\rho,\quad
C=\frac{\beta(\theta\log R)\rho}{2y\sqrt{G_\ell(X)}}.
$$

Here $\theta=x\,d/dx$, $F=\rho Z$ and $a_1=z\prod_i b_i$. The sign of the rate is the sign of the base. Its absolute value is an upper bound on the geometric growth per term from the angular integral. No continuation through a boundary of convergence is used. The numerical observation (8.3) in the source lies outside this grid.

## Reproduce and explore

Use Python 3 with python-flint 0.9.0. Run the commands in this directory with assertions enabled.

```bash
python -m pip install python-flint==0.9.0
python catalog.py
python independent.py
python index.py
```

The last command creates Seven_Lines.html, a standalone reader with branch filters, a parameter search and sorting by convergence. It also rebuilds the index and seven detailed tables. No browser connection is needed to use the generated reader.

The first program uses interval arithmetic on eta products at 170 decimal digits of working precision. The second sums the trinomials directly via their three-term recurrence. For $r=|\mathrm{signed\_rate}|<1$ a common tail bound starting at $m$ is $r^m((m+|W|+1)/(1-r)+r/(1-r)^2)$. Both errors are bounded by $10^{-32}$ for every row at working precision, with 166,169 terms in total. These bounds concern the internally computed values. The index rounds to 12 significant digits and the individual tables to 50. The file bounds.csv encodes branch signs by 1 and −1.

## Attribution and limits

Parametrizations and transfer functions adapted from S. Pineda Montoya and V. Menđušić, [Seven Lines of Trinomial Series for 1/π and Their Ramanujan–Sato Evaluations](https://hexagonmath.org/2612.09664v1), Tables 2 and 3 and the IX-6 formulas. [Original supplementary material](https://doi.org/10.5281/zenodo.25697879). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include the sampling grid, implementation, numerical tables and browser. AI-assisted computation and documentation. The original grid is based on the public preprint. The expanded proof index explicitly distinguishes public sources from drafts under review. Neither table makes an exhaustive comparison with other catalogues.
