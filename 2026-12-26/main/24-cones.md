# Cones of I0 witnesses and what every sufficiently small cone can fix

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Continue in $N=N_0$ of [22](22-intersection.md). Put $H=L_\Theta(X)$. Take as witnesses elementary self-embeddings of $H$ with $\lambda$ fixed and critical sequence cofinal in $\lambda$. This is a first-order test on a set available in $M$. Within $N$, $\Theta$ is regular. Hence by [Schlutzenberg, Theorem 5.6](https://arxiv.org/pdf/2006.01077#page=29) each such witness extends uniquely to an elementary embedding of $M$ and is determined by its low code. Its extension is proper by the same theorem and Proposition 3.5. Use the same letter for the extension when the argument makes it clear.

For such a witness $v$ let $N(v)=L(X,v)$. Write $w\le v$ if $w\in N(v)$, equivalently $N(w)\subseteq N(v)$. All such relations between witnesses inside a given $N(v)$ are absolute to $N$. Different parameterizations of the same cone cause no difficulty. We work with the preorder, without identifying equivalent witnesses.

## 1. Coding and the first shift

Two witnesses in $N$ with the same restriction to $V_\lambda$ agree. This follows by common fixed good levels, using regularity of $\Theta$ in $N$ and agreement with $M$ on bounded countable sequences. Thus the poset of codes, with its order, belongs to $M$ as a relation on $X$. Its entire family of restrictions to any given bounded parameter set in $M$ of size at most an $X$-image belongs to $M$ by 22, when the individual restrictions do.

For each witness $v$, [Schlutzenberg, Theorems 4.2 and 4.4](https://arxiv.org/pdf/2006.01077) give an elementary ultrapower

$$
             \widehat v:N(v)\longrightarrow N(v^+),\qquad
             v^+=\widehat v(v)\le v,
$$

with restriction $v$ on $M$. Here $v^+$ denotes the next proper shift, not the operation on $V_{\lambda+1}$. As in 22, the inclusion of targets is strict. The first-order definition of witnesses uses only $\lambda$, fixed by $\widehat v$. The small code for the collection and order of **all** witnesses in $N(v)$ is therefore sent by $v$ to the corresponding code for $N(v^+)$, a proper subcone.

## 2. Simultaneous fixation on a subcone

**Proposition.** For each finite tuple of ordinals $\vec\alpha<\Theta$ and each $v$ there exists $w\le v$ such that every $u\le w$ fixes $\vec\alpha$ pointwise.

Suppose the conclusion fails somewhere, taking a fixed tuple length. In $N$ take the least tuple where failure occurs, comparing tuples lexicographically, and choose an offending $v$. Thus in every subcone $N(w)$ with $w\le v$ there is a witness moving the tuple. Consequently within each such $N(w)$ this very tuple still exhibits a failure, and no earlier tuple does. Indeed every witness and all of its descendants in $N(w)$ are also present in $N$, with the same membership relations. In each such universe the tuple is definable just from $\lambda$ and its length as the least failure.

There is a $u\le v$ moving the tuple. But $\widehat u:N(u)\to N(u^+)$ must fix that definition and its value. This contradicts the choice of $u$.

This also works for arbitrary finite tuples of ordinals. Evaluate the lifted action using the proper ultrapower of $M$ by the measure derived from the set map. The functions for this calculation are in $M$, which is the same across the cones, so their equivalence classes and well-founded collapses agree. The same minimal counterexample argument therefore applies. Including any one additional bound $\zeta<\lambda$ in the tuple forces every critical point in the chosen subcone above $\zeta$, since the critical orbit is cofinal in $\lambda$. Consequently one can uniformly fix any given member of $\mathrm{OD}^M(V_\lambda)$ on some whole subcone.

## 3. A forcing observation

Let $\mathbb P$ be the aforementioned preorder on low codes in $M$. For each fixed $\xi<\Theta$ write

$$
 D_\xi=\{\text{codes of }v:\forall u\le v\quad u(\xi)=\xi\}.
$$

This belongs to $M$ because it is a subset of $X$ in $N$, and it is dense open in $\mathbb P$. In fact for each $\beta<\Theta$ the entire $\langle D_\xi:\xi<\beta\rangle$ belongs to $M$ by 22. We do not infer that the full $\Theta$-sequence does.

For any particular set $a\in\mathrm{OD}^M(V_\lambda)$ one likewise gets an open dense set in $M$ forcing fixation of $a$ in the sense that all witnesses below the condition fix it. The argument applies to all ordinal parameters of its definition. The conclusion cannot simply be extended to arbitrary parameters in $X$. For instance no witness fixes any increasing cofinal map $\omega\to\lambda$.
