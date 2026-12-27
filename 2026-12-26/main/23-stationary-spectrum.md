# Reading each expanded iterate from stationarity at a single cofinality

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This strengthens [01](01-escape-and-stationarity.md) and uses [20](20-single-nonreflection.md), [21](21-shift-coloring.md) and [22](22-intersection.md). All statements are about the proper I0 setting. Write $e_n=J_n$ and use the same array $p_{\beta,n}\in R$ as in 21. Fix any infinite regular $\tau<\Theta$ in $M$, for instance $\omega$. The models between $M$ and $N_0$ have the same bounded subsets of $\Theta$ and the same cofinalities there. Write $E_\tau$ for their common set of points of cofinality $\tau$ below $\Theta$.

## 1. Exact trace

The family below belongs to $R=\mathrm{HOD}^M_{i_0}$:

$$
 S^n_{x,y}=\{\beta\in E_\tau:\beta>x,\ p_{\beta,n}\text{ exists and }p_{\beta,n}(x)=y\},
 \qquad x,y<\Theta,\quad n<\omega .
$$

Indeed $E_\tau$ is OD in $M$. For fixed $n,x$ the sets for different $y$ are disjoint.

**Proposition.** In $N_n$ there is exactly one stationary member for fixed $n,x$. Its label is $y=e_n(x)$. This member contains $E_\tau$ on a tail of a club. In particular the trace of the nonstationary ideal of $N_n$ on these sets suffices, together with $M$, to recover all of $N_n$.

To see this, work in $N_n$ and take the club of limit closure points of $e_n|\Theta$. For each such $\beta$ a true fixed point $\gamma>\beta$ exists by countable closure and continuity. Its entry in 21 witnesses $p_{\beta,n}=e_n|\beta$. Intersecting any club with $E_\tau$ is possible by taking a continuous increasing sequence of length $\tau$ in the club. The reconstruction now follows from 22 §2.

## 2. The change at the very next model

Let

$$
       D^n_x=\{y<\Theta:S^n_{x,y}\text{ is stationary in }N_{n+1}\}.
$$

The function $x\mapsto D^n_x$ belongs to $N_{n+1}$ by separation there. The true value $e_n(x)$ is in $D^n_x$, since stationarity descends to the smaller model.

**Proposition.** For each fixed $n,\tau$, $D^n_x$ is unbounded in $\Theta$ for **every sufficiently large** $x<\Theta$.

If there are cofinally many $x$ with bounded $D^n_x$, $N_{n+1}$ can define a function bounding the increasing map $e_n$ everywhere. At input $\xi$ take the supremum of $D^n_x$ plus one for the next such $x\ge\xi$. The limit closure points of this function of countable cofinality form an unbounded set in $N_{n+1}$ consisting of fixed points of $e_n$. At all those points the entries of 21 give the true restricted map. Their union recovers $e_n|\Theta$ in $N_{n+1}$, contrary to 22 §5.

## 3. A single countable partition

In $N_0$ take $x<\Theta$ fixed by $e_0$ above every threshold from §2 for this $\tau$. This is possible since the $N_n$ and their stationarity calculations are uniformly definable there from the expanded iteration, the threshold list is countable, $\Theta$ is regular and fixed points are cofinal. Every $e_n$ then fixes $x$. Use this one ordinal as parameter in $R$.

On $E_\tau\setminus(x+1)$ put

$$
 t(\beta)=\min\{k<\omega:\forall n\ge k\quad p_{\beta,n}\text{ exists and }p_{\beta,n}(x)=x\}.
$$

This minimum always exists by eventual fixation at $\beta,\beta+1,x$. The corresponding partition $T_k=t^{-1}[\{k\}]$ is in $R$.

**Theorem.** $T_k$ is stationary in $N_j$ if and only if $k\le j$. All $T_k$ are stationary in $M$ and in $R$. More precisely, for $k>0$, the set $T_k$ includes $\Theta$ disjoint subsets in $R$ stationary in $N_k$ which are all nonstationary in $N_{k-1}$.

Indeed in $N_j$ there is a single club closed under $e_n|\Theta$ for all $n\ge j$. The entire sequence of these ordinal maps is available by 21 §3. Thus on a tail of this club in $E_\tau$, $t\le j$. For $j=0$ this also proves stationarity of $T_0$. Now take $k>0$. For each $y\in D^{k-1}_x$ with $y>x$, intersect $S^{k-1}_{x,y}$ with $T_k$. In $N_k$ this removes at most a nonstationary subset, by the common club for $n\ge k$. There are $\Theta$ such $y$ by §2. All the intersections are elements of $R$, and stationarity descends to the smaller universes.

This describes a concrete change of the ideal at each finite step. It coexists with the very different behavior from 20 and 22, where a single stationary set in the intersection is nonstationary in **all** finite expanded iterates.
