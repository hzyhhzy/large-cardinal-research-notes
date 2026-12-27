# 47. Filtered histories and the last occurrence in a column

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note uses the weak forks of [46](46-weak-forks-and-colours.md), subject to the expanded-structure calculations of [45](45-ambient-row-at-the-escape.md). The notation $G,b,D,f,x,L,p,\mu,\Gamma$ is unchanged. We obtain bounds on histories of the smaller inputs, and a one-step obstruction to a multiplicity argument. The argument does not give a contradiction.

## 1. Local histories

Write $E(u,z)$ for the class of heights $\tau$ of local witnesses with input $u$, upper value $z$, and $f^\tau(u)=b^\tau(u)$. Put $E(u)=\bigcup_{z<\mu}E(u,z)$. These definitions use the calculation in the witness's **own** rank. No global correctness test is part of the formula. Each test on a strictly earlier height is absolute between larger limit ranks with the actual predicate.

As in [rank 34 §1](../rank-forks/34-uniform-seed-prediction.md),

$$
  E(x)\text{ is unbounded in the ordinals},\qquad
  \forall u<x\quad\sup E(u)<b=b(x).
  \tag{1}
$$

For clarity, a smaller input has bounded local indices at heights above $G(L)+\omega^2$. At upper value below $L$ there are no such heights, and at $L$ the index determines the height. At an upper value $z>L$, regularity gives $z>L+1$. The local index $b^\tau(z)$ exceeds $G^\tau(L+1)$, which in turn exceeds every global $D_L$ height below $\tau$. Thus all the smaller inputs jointly have a height bound. Choose an upper witness at $x$ above this bound with room to spare. Under its iterates a smaller input stays below $x$, so none of its heights can be at least the first escaping ordinal $b$. If the heights at one input were cofinal in $b$, moving the entire set by the upper map would contradict the same observation at the new input.

For $u<x$ the table

$$
       R_u=\{(\sigma,z):z<\mu,\ \sigma\in E(u,z)\}
$$

is computed correctly both at $G(x)$ and in a sufficiently high witness at $x$. It has the same image under the paired $d,e$. Indeed, $d(u)=e(u)<x$ and both images are $R_{d(u)}$. Also $d,e$ agree on the predicate cut at $\sup E(u)$, by the expanded elementarity and agreement on this ordinal. Suprema here include zero for an empty class.

A useful convention is to choose in advance any fixed bounded-rank set calculation using $p,u,R_u$, the bounded predicate just indicated, and parameters from $X=V_{\lambda+1}$ and ordinals $<x$. Its output, if an ordinal $<\mu$, must be **below $x$**. The test must compute the same single output on both image sides. For example one can compute an order type of a column, a code projection from an order type, or the first column satisfying an arithmetic test. One can use the entire structure on a rank above the input data by a fixed finite margin when this margin lies below $b$. There is no inference for an arbitrary definition over the two different ambient domains.

Transfer this statement, for each specified calculation, by $e$ to the internal prefix at $y=e(x)$. At $u=x<y$ the table used is

$$
         R_x^\tau=\{(\sigma,z):\sigma\in E(x,z)\cap\tau,\ z<\mu\}.
$$

This is a set in the domain, with its relevant heights bounded below $e(b)$, by transfer of (1) expressed there for smaller inputs. Every such output below $\mu$ from this earlier history with parameters in $X$ and ordinals below $y$ is less than $y$. In particular $y$ itself is **not** an available ordinal parameter.

## 2. Keeping the upper value fixed

There are unboundedly many $y<\mu$ for which $E(x,y)$ is unbounded in the ordinals. In fact enumerate $E(x)$ increasingly. At its $\alpha$-th member the earlier history recovers $\alpha$ by projection and order type. The ordinal coding of [rank 34 §3](../rank-forks/34-uniform-seed-prediction.md) lets any specified $\gamma<\mu$ appear as a coordinate of arbitrarily large such $\alpha$'s, so all the corresponding upper values exceed $\gamma$. Boundedly occurring upper values have a common bound on their heights by expanded Replacement.

Fix any such recurrent $y$. For $u<x$ put

$$
                 t_x(u)=\operatorname{otp} E(u,x).
$$

Every true $h$ at $G(x)$ fixing $x$ fixes the table $t_x$. At the $\beta$-th height of $E(x,y)$ the paired upper map has

$$
                 e(t_x)(x)=\operatorname{otp}(E(x,y)\cap\tau)=\beta
                 \tag{2}
$$

provided the height is sufficiently large. Thus all sufficiently large ordinals are obtained at this one upper value. For such $h$, $e(h)$ fixes both $x$ and $y$, and hence also the seed value in (2). Here the endpoint argument of [rank 27 §6](../rank-forks/27-unbounded-upper-fork.md) is used in the expanded language. In the bounded application proof, for each fixed formula with the predicate, apply elementarity to the bounded parts of the other graph. Each part preserves this formula on all tuples in its domain by a single relativized statement. Taking the union gives preservation for that formula on the full domain. Only one formula is used at a time.

In particular an ordinal code in (2) can require $e(h)$ to fix any prescribed finite tuple of ordinals and objects explicitly defined over a specified bounded segment with predicate $\Gamma$ from these ordinals and $p$. The coding height and required margins are included in the tuple. The individual values $t_x(u)$ need not have the same image under $d,e$, since their filter is $x$.

## 3. A two-sided restriction on exceptional columns

For $u<x$, write

$$
 C(u,z)=\operatorname{otp} E(u,z),\qquad
 k(u)=\min\{\alpha:\{z<\mu:C(u,z)\ge\alpha\}
                                    \text{ is bounded in }\mu\}.
$$

These ordinals are below $b$ by (1). The least bound on the exceptional columns $C(u,z)\ge k(u)$ is itself a calculation of §1, so is $<x$. Consequently

$$
                      u<x,\ z\ge x\quad\Longrightarrow\quad C(u,z)<k(u).
                 \tag{3}
$$

Alternatively all the exception sets have a common bound $Y<\mu$ by regularity in $\mathrm{HOD}_j$. Use a high upper map with $e(x)>Y$. An exception to (3) would move to an actual exception above $Y$, since $e(u)<x$ has its entire history present.

At a sufficiently high witness $\tau\in E(x,y)$ transfer (3) by its upper map. We obtain

$$
  y\le z<\mu\quad\Longrightarrow\quad
        C^\tau(x,z)<k^\tau(x).
               \tag{4}
$$

If the current position within its column is $\beta=C^\tau(x,y)$, unboundedly many $z$ have $C^\tau(x,z)\ge\beta$. The stronger inequality $\ge\beta+1$ would require $\beta+1<k^\tau(x)$. In particular, for any $\beta$ above the rank cutoffs, let $\tau_\beta$ be the first height in any column with position $\beta$. It exists by recurrence in §2. Then

$$
 \boxed{\ k^{\tau_\beta}(x)=\beta+1,\qquad
          \sup_{z<\mu} C^{\tau_\beta}(x,z)=\beta .\ }
$$

All earlier counts are at most $\beta$, and the maximum has unboundedly many occurrences. This is exactly the successor case missed by a direct descent on the first height.

## 4. The smallest recurrent column

Let $y_0$ be the least recurrent upper value. The counts of all $z<y_0$ have a common ordinal bound $B$ such that $C(x,z)<B$ there. At a sufficiently late height $\tau\in E(x,y_0)$ let $\beta=C^\tau(x,y_0)>B$. For $k=k^\tau(x)$, every earlier count is $<k$, by (4) and the bound on lower columns. Also

$$
      k=\sup_{z<\mu} C^\tau(x,z),\qquad
      \operatorname{cf}^{\mathrm{HOD}_j}k=\mu .
$$

Indeed if $k$ were successor, the greatest prior count would be attained and its least attaining column would be at least $y_0$, contrary to §1. At a limit the supremum is $k$ by definition. If a prefix of length $<\mu$ already had supremum $k$, its least such length would be at least $y_0$, again impossible. Thus the running suprema form a cofinal sequence with no early cofinal prefix. The table is in $\mathrm{HOD}_j$, where $\mu$ is regular, giving the claimed cofinality.

More generally, no ordinal in $[B,k)$ can be recovered by a permitted calculation of §1 at such a height. Otherwise the first column at or above that count would be definable and at least $y_0$. In particular these occurrences of the least recurrent column cannot be the first occurrences of their position among all columns. Formula (2) cannot be used to recover $\beta$ without its filter, which is precisely the missing parameter $y_0$.
