# 60. Predictions along the finite ranks above a covering table

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use the fixed $x,y,c,\mathcal W,\Pi,\eta$ of [49](49-paired-seeds-and-true-tables.md), with $D=\mathrm{OD}_{\mathcal F}$ as in [51](51-independent-descriptions.md). The proposals below use genuine high realizations, with **one fixed** prediction function $M$ at the source. Normalize $s_e=e(M)(x)$ to the format below by a uniform definition and defaults. The space of predictions consists of sets of rank at most $\lambda+\omega$, and each prediction in $D$ can be required in 49 (1). We record two partial transfer calculations. Neither yields a contradiction.

## 1. Tables with a final block of length $\omega$

Let $r_e$ be the least covering rank, $H_e$ the full trace function, and put

$$
          t_e=H_e|V_{r_e+\omega},\qquad T_e=H_e(t_e).
$$

The increased rank is below $C=e(c)$. Use a uniform coding of tables, with a rank argument explicitly available when necessary. A table $t=t_e$ determines $r_e$ as the least rank at which its own range is reached. Write $r(t)$ for this rank and

$$
                        p_n(t)=t|V_{r(t)+n}.
$$

For such a table the shorter prefix $b$ realizing $T_e$ can be chosen to be the one of least domain height. Indeed some $b\in V_{r_e}$ realizes $T_e$, and it is a genuine prefix by 49 (3). Hence the least such prefix is determined by $t_e,T_e$. It is itself padded in the same sense, by transferring the test that the domain height is the least covering rank plus $\omega$. This use of $r(b)$ refers to the range of the table $b$, which may be smaller than the range of $H_e$.

Recursively on the domain height of a table $p$, let $Q(p)$ consist of all pairs $(t_e,T_e)$ such that $p$ is a proper rank restriction of $t_e$, and

$$
               s_e(q)=Q(q)\qquad
                      (q\text{ a proper rank restriction of }p).
$$

Use all such high witnesses, with the fixed extra predictions of the base calculation imposed before making this recursion. This quantification only uses a previously specified condition on $e$. It is a set recursion with outputs subsets of $V_\lambda\times\mathcal P(\eta)$. A single sufficiently high witness with $s_e=Q$ supplies a pair belonging to every $Q(p_n(t_e))$.

Suppose $t,T$ have this latter membership for all $n<\omega$, with witnesses allowed to vary. Then a single shorter $b$ as above works for all of them. Fix $n$ and take the witness at $p_{n+1}(t)$. Its $s_e$ is accurate at $p_n(t)$ **and at every proper restriction of $b$**. At $t$ the test

$$
                      \exists z\quad(t,z)\in s_e(p_n(t))
$$

holds. Transfer to $b$. We obtain

$$
                      \forall n\ \exists z\quad (b,z)\in Q(p_n(b)).
                      \tag{1}
$$

This does not put a single $z$ in all the sets. The test cannot use $T$ directly as a parameter merely from the fact that $T=H_e(t)$.

## 2. The projections with finite ranks are determined

For any $e$ with this fixed $t_e=t$, consider

$$
  \exists (t',z)\in s_e(p_n(t))\
             [\,r(t')=r(t)\ \land\ p_m(t')=p_m(t)\,],
             \tag{2}
$$

where $z\subseteq\eta$ is prescribed. This is read at the seed $(x,a)$, with $a$ coding $p_n(t),p_m(t),z,r(t),n,m$. Such an $a$ belongs to $V_{r(t)+\omega}$, for each pair $n,m$. Use one $D$-test at the source, putting $M(v)$ in place of the target $s_e$ and using the components of the second seed. Thus for the label index $\xi$ of this test, (2) is exactly $\xi\in t(a)$.

In particular all $e$ with the given $t$ agree on **all** these projected membership questions, even beyond where their predictions have so far been required to match. For a fixed pair $t,T$ belonging to every $Q(p_n(t))$, take the matching witness one step later at each $n$. It follows that for **every** such witness (2) holds for **every** $n,m$ with $z=T$. Apply the single test that there exists a $z$ making all of (2) true. Its transfer to $b$ gives

$$
 \exists z\subseteq\eta\ \forall n,m<\omega\
        \exists (t',z)\in Q(p_n(b))\
             [\,r(t')=r(b)\ \land\ p_m(t')=p_m(b)\,].
             \tag{3}
$$

Here the prediction is correct at every proper restriction of $b$ already for the one witness used for the transfer. The quantification over all $n,m$ in this last transfer is an ordinary formula about $s_e$, justified at $t$ by the separate applications of (2).

The deficiency of (3) is in the first coordinate. It supplies arbitrarily long proper restrictions of the **same** padded table, with a fixed terminal value $z$, but the full witnessing tables can differ in their last finite ranks. It has not been shown that $b$ itself is a first coordinate with this $z$. Nor does the existence of arbitrarily long initial agreements make (2) available at all ranks for a **single** such varying witness. Thus (1) and (3) separately retain the two desired forms of agreement, without their conjunction.

## 3. Bounding a countable family of earlier prefixes

Here is an extra-seed observation from the main series. Suppose $A=H_e|V_p$ is the shortest covering table, and a sequence $\langle T_n:n<\omega\rangle$ is given, each member of which occurs on a true prefix in the domain of $A$. The first such prefixes are uniformly bounded below $p$. In fact encode the entire sequence together with $A$ as a single new seed. Its trace is attained by some pair $(\langle T_n:n<\omega\rangle,b)\in V_p$, with the sequence unchanged by the individual readings and $b$ a proper true prefix. Transfer the test saying that each member of the sequence occurs on a true rank restriction of the table belonging to its domain. All the first occurrences are therefore already in the domain of $b$.

This needs no countable choice. For example if for each $n$ a nonempty set of values is specified among the values on true prefixes, the first position in the list gives an actual choice for each $n$. This observation gives a strict bound when $p$ is attained by a common covering table. An infimum of upper bounds for finite approximations might instead be the supremum of increasing ranks with no table attaining it. The argument has not eliminated that case.
