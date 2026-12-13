# Global minimum of the rounded log-flatness loss

## Statistic and split

The PC-000715 input pools circular longitudinal increments on 192 cuts, each with 4,095 retained points after dropping the repeated periodic endpoint. Thus $N=786240$. At lag $k$, let $U_{2,k}$ and $U_{4,k}$ denote the two integer power sums in `moments.json`. Their common velocity scaling cancels in

\[
 F_k=\frac{N U_{4,k}}{U_{2,k}^2},\qquad x_k=\log(k/51),\qquad y_k=\log F_k.
\]

Use natural logarithms. For $F\propto r^{-d}$ the log-amplitude minimizing calibration squared error is $a(d)=\bar y+d\bar x$, where **both** means use only lags 51–97. On lags 98–185 put $X_k=x_k-\bar x$ and $Y_k=y_k-\bar y$. The residual is $Y_k+dX_k$. Centering on the scoring lags instead would solve a different problem.

## Real lower bound and rational witness

Let angle brackets denote the equal-weight mean over the 88 scoring lags. Define $A=\langle X^2\rangle$, $B=\langle XY\rangle$, $C=\langle Y^2\rangle$. Then

\[
 E(d)=Ad^2+2Bd+C=A(d+B/A)^2+C-B^2/A.
\]

Every scoring lag is larger than every calibration lag, so $A>0$. The independent bounds below also establish $B<0$. Hence the unique minimum over nonnegative reals is $d_*=-B/A$, providing a lower bound for every allowed rational. The generator evaluates the vertex with 70 decimal digits and rounds to the nearest multiple of $10^{-20}$. The proof does not rely on that estimate.

## Integer enclosures

`verify_optimality.py` pins the table by SHA-256, checks its lag order and sample count, and operates on the exact integers. Each positive ratio here is at least one. Divide by powers of two to write it as $2^j u$, $1\le u\le2$. For $z=(u-1)/(u+1)$, $0\le z\le1/3$, and

\[
 \log u=2\sum_{i=0}^{M-1}\frac{z^{2i+1}}{2i+1}+R,
 \qquad 0\le R\le\frac{2\,3^{-(2M+1)}}{(2M+1)(1-1/9)}.
\]

This follows by integrating the geometric series for $2/(1-z^2)$. With $M=72$ and scale $S=10^{55}$ the tail is less than one tick, an inequality checked by integer multiplication. Floor each scaled summand separately. Adding $M+1$ ticks to the lower sum gives an upper bound, including all floors. Compute $\log 2$ the same way and add its interval $j$ times.

Subtract the opposite endpoints of the calibration sum from 47 times the scoring endpoints. These integers bound $47S X_k$ and $47S Y_k$. For each product take the extrema of all four endpoint products. Summing and dividing by $88(47S)^2$ gives rational intervals for $A,B,C$. If subscripts $-$ and $+$ indicate their endpoints, then

\[
 -B_+/A_+\le d_*\le -B_-/A_-,\qquad
 C_--B_-^2/A_-\le E(d_*)\le C_+-B_+^2/A_+.
\]

At nonnegative rational $d$, evaluating the original quadratic at all lower or all upper coefficient bounds encloses $E(d)$. No floating-point operations are needed in this proof.

## Decision

The independent enclosures give

\[
 0.141531600055416018940571249678\le d_*\le
 0.141531600055416018940571249679.
\]

Both $10^{12}E(d_*)$ and $10^{12}E(14153160005541601894/10^{20})$ are in

\[
 [34465168.308418861632154119636197667198,\;
   34465168.308418861632154119636197667199].
\]

The real lower bound exceeds 34,465,168 and the submitted upper bound is below 34,465,169. Taking ceilings proves that **34,465,169 is attainable and cannot be beaten**. The checker's own two endpoint ceilings agree. The exact reference $925/6996$ independently gives 73,923,352. The minimum of the rounded objective need not have a unique rational witness.

## Scope and sources

Conditional on the selected exponent, the amplitude is calibrated using only lags 51–97. The exponent was selected by minimizing loss on those very lags. This identifies the best rounded score for the frozen cuts and scale split, not a forcing-independent intermittency exponent, an independent forecast, or separate estimates of $\zeta_2$ and $\zeta_4$.

The input and scoring definitions are PC-000715 `data/moments.json`, `statement.md`, `records.json` and `check.py`. The cut archive and mean-field exercise are described in G. Eyink, *Turbulence, Homework 8*, §§2–3, https://www.ams.jhu.edu/~eyink/Turbulence/hw08.pdf. The lag partition and integer loss are specific to this benchmark.
