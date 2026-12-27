# 06. Factorization, the jump gap and a finite-fragment trap

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Necessary consequences of [04](04-one-power-set.md). The single measure clause is unnecessary for the elementary factorization. This does not give a refutation.*

Keep $p,\lambda,H$ from 04. Write $P=p\restriction V_{\lambda+1}$. Take any one high witness $r$, $b=r(\lambda)<H$, and $P_b=r\restriction V_{\lambda+1}$. We have $P_b(X)=P(X)\cap V_b$ for $X\subseteq V_\lambda$.

## A second embedding with a higher critical point

Write $p_n=p\restriction V_{\lambda+n}$. These graphs are in $V_{H+\omega}$. The coherent union

$$
 s=\bigcup_{n<\omega} r(p_n):V_{b+\omega}\longrightarrow V_{H+\omega}
$$

is elementary of critical point $b$, $s(b)=H$, and $s(P_b)=P$.

Here is the reason for full elementarity at the union, which is not automatic for arbitrary systems of bounded maps. For each fixed formula $\varphi$, and on every bounded list of arguments in $V_{\lambda+n}$, the statement

$$
 \varphi^{V_{\lambda+\omega}}(x)\ \longleftrightarrow\ \varphi(p_n(x))
$$

holds in $V_{H+\omega}$. The right side is evaluated in the ambient structure and the left side in its indicated set. Apply $r$ to that statement. The resulting bounded lists cover the source of $s$. The critical point follows already at the first successor rank. For $X\subseteq V_\lambda$, $s$ fixes $X$ and $s(P_b)(X)=r(P(X))=P(X)$.

In particular **the whole seed hull of ordinal values fits below every genuine jump**:

$$
 p(f)(\lambda)=s(r(f)(\lambda))=r(f)(\lambda)<b
 \qquad(f:\lambda\to\lambda).
$$

The last equality uses $\operatorname{crit}(s)=b$. In contrast the family of genuine jumps is required to be cofinal in $H$.

## A minimum invisible to the allowed parameters

For a single $X\subseteq V_\lambda$, let $m_X(a)$, $a<\lambda$, be the minimum first jump of an elementary selfmap of $V_{\lambda+\omega}$ with critical point $a$, fixing $\lambda,X$. Use zero when there is none. This is a function $\lambda\to\lambda$ and its definition is absolute in the outer source of 04. Then $p(m_X)(\lambda)$ is the least jump of a high map preserving that one image $p(X)$ and $H$. Consequently it lies **strictly below** every genuine jump that simultaneously preserves the whole image of $V_{\lambda+1}$. This argument works just as well for a finite tuple, or a family indexed by a set in $V_\lambda$ coded into one predicate and preserved pointwise by the high map.

## No uniform positivity of the finite fragments

For $n\ge1$, let $S_n(H,P)$ consist of the jumps $b=e(\lambda)$ of elementary selfmaps $e$ of $V_{H+n}$ of critical point $\lambda$, fixing $H$ and every $P(X)$, $X\subseteq V_\lambda$. Define $S_n(b,P_b)$ in the identical manner at the smaller height. Put $S_\infty=\bigcap_{n\ge1}S_n$. Genuine jumps belong to $S_\infty(H,P)$, so this intersection is unbounded. No sequence of witnesses has been selected.

Let $\sigma=\min S_\infty(H,P)$. For every fixed $n$, there is a high enough finite witness $e$ of jump $\sigma$ for us to take $s_m=e(p_m)$ where $m>n$ has finite room for truth computations and any other fixed finite amount of rank. Then

$$
 s_m:V_{\sigma+m}\prec V_{H+m},\qquad
 s_m(\sigma)=H,\quad\operatorname{crit}(s_m)=\sigma,\qquad
 s_m(P_\sigma)=P.
$$

Here $P_\sigma(X)=P(X)\cap V_\sigma$ is independent of $e$. For every fixed $n$ this gives

$$
 S_n(\sigma,P_\sigma)=S_n(H,P)\cap\sigma,
 \qquad S_n(\sigma,P_\sigma)\text{ unbounded in }\sigma.
$$

Nevertheless the intersection of all the sets on the left is empty by minimality. In particular $\sigma$ cannot be a genuine jump at $V_{H+\omega}$, since a single $s$ as in the first section would transfer the whole intersection and its unboundedness at once.

There is no countably complete proper filter containing all the $S_n(H,P)$ which is uniquely definable at a **fixed finite rank** $V_{H+d}$ from $H,\lambda,P$ and parameters in $V_\lambda$, with $d$ large enough to contain the relevant objects. Indeed, choose $m$ in the last argument above $d$ and $n$ with room to spare. By relativizing that definition to $V_{H+d}$, the same single filter definition works in $V_{\sigma+d}$ for all $n$. Countable completeness and each separate membership pull back. This contradicts the empty intersection. No well-ordering or choice of a family of clubs has been used.

This observation is related to the [locked truncation argument](../main/07-locked-truncations.md). Here the marker $\lambda$ is fixed under the factor embeddings, and it is the least common *jump*, rather than the least critical point, at which realization through all finite cuts fails to produce a full map.

## What has not been justified

The high condition of 04 gives a fixed-point set in $p(U)$ for each genuine witness. It does **not** say that the possible jump sets $S_n(H,P)$ belong to that measure. Nor has $p(U)$ been defined using just the allowed parameters in the last paragraph. A secondary assumption that supplies one of these facts need not supply the other.
