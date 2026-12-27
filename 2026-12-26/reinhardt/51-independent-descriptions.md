# 51. Independent base descriptions and the first readable bound

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This note reduces the height issue of [50](50-first-plateau-and-missing-column.md) to a problem about elementary maps at arbitrary preassigned heights. It uses [49](49-paired-seeds-and-true-tables.md). It does not resolve the issue at all heights.

## 1. Removing the fork data from a description

In the weak construction we can use pure membership throughout, keeping $\lambda,\mu,\mathcal F$ and the remaining constants as fixed objects. Only [45 §§2–3](45-ambient-row-at-the-escape.md) are needed, and the extra predicate there is unnecessary for these sections. The maps in [49](49-paired-seeds-and-true-tables.md) still obey the critical orbit requirement. Put $D=\mathrm{OD}_{\mathcal F}$, using ordinary ordinal parameters. All constants except $\mathcal F$ may be chosen as ordinals. In particular the size of the initial height parameter used for a run of the fork construction leaves $D$ unchanged.

First choose a regular $\nu>\mu+\omega$ exceeding the Hartogs number of $\mathcal P(V_{\mu+\omega})$. Use [Goldberg, Theorem 2.20](https://arxiv.org/pdf/2106.05916). It will be included in the fixed tuple. The row arrays in 50 can all be normalized to rank $<\nu+\omega$, as follows. At step $(i,\alpha)$ in lexicographic order, replace the middle entry of a triple by

$$
              \mathbf1_{s_e(i)|\alpha=R_i|\alpha}.
$$

The indicated earlier columns in row $i$ already exist, so this introduces no circularity. Each column is now a subset of $V_\lambda\times 2\times 2$. Replace the occurrence test (4) of 50 by $(t,1,1)\in s_e(k)(\alpha)$. At a matching witness this has exactly the effect needed in 50 §3.

Use a parameter $\pi=(u,z,\Pi,\mathcal A)$, where $\lambda<u<z<\mu$, $Y=Y_u=u\times V_\lambda$, $\Pi=\langle P_\xi:\xi<\eta\rangle$ is a sequence of subsets of $Y$ with $\eta<\lambda$, and $\mathcal A\subseteq\mathcal P(Y)$. These parameters all have rank below $\mu+\omega$. An additional low family $\mathcal L$ may be supplied as a fixed parameter, or included among the data of each witness as explained below.

Use any limit rank $\sigma>\nu+\omega\cdot 2$ and elementary

$$
                e:V_\sigma\longrightarrow V_\sigma
$$

fixing $\lambda,\mu,\nu,\mathcal F$ and sending $u$ to $z$. Take $C<\lambda$ greater than $\eta+\omega$. Set

$$
    H(a)=\{\xi<\eta:(u,a)\in e(P_\xi)\}\quad (a\in V_C).
$$

Require three explicit tests on the resulting data.

1. If $H(a)=H(a')$, then for every $Z\in\mathcal A$,
   $(u,a)\in e(Z)$ iff $(u,a')\in e(Z)$.
2. If in addition $a=H|V_\rho$, then $a'=H|V_{\rho'}$ for some $\rho'<C$.
3. There is $\rho<C$ with $\operatorname{ran}(H|V_\rho)=\operatorname{ran}H$. Let $\rho$ be least and $A=H|V_\rho$.

These tests are on sets. We can require $A\in V_C$ explicitly. The prediction $s$ is a normalized array of the shape above given by $e(M)(u)$ for a function $M$ on $u$ whose values are normalized arrays. All such functions have rank $<\nu+\omega$.

To dispense even with $\mathcal L$, require directly that the single test $Z_\alpha$ in the proof of 50 §3 formed from $M$ belong to $\mathcal A$ for each $\alpha<\nu$. Concretely at $(v,t)$ use $M(v)$ in place of the target array $s_e$, use the column $\alpha$, apply the least-row and minimum-height requirements in 50, and use the modified occurrence test. The transported test at $(u,t)$ thus uses $s=e(M)(u)$ and column $e(\alpha)$. Alternatively require the agreement in test 1 directly for these extra tests too. No definability condition on the individual $M$ is then necessary.

Retain only the description

$$
                (\pi,A,s,e|\nu).
$$

The complete universe of descriptions has a rank bound depending only on $\nu$. The predicate that a description has a realization at any specified $\sigma$ is absolute in sufficiently larger limit ranks, by the use of set satisfaction. It mentions no fork, $G$, $H$ as initial height, or exterior correctness threshold.

## 2. Richness at a prescribed height

Let $\sigma>\nu+\omega\cdot 2$ be any preassigned limit ordinal. We may even prescribe finitely many further ordinals to be fixed. Include them and $\sigma$ in the constants for a fresh fork construction, increasing its initial height accordingly. Use the actual $x,y$ of [47](47-filtered-histories-and-multiplicity.md) and the representatives of 49, so that

$$
         \pi=(x,y,\Pi,\mathcal P(Y_x)\cap D).
$$

For this one choice of $\pi$, every array $s\in D$ is predicted by some realization at the **same** height $\sigma$. Indeed choose a sufficiently high upper map as in 49 predicting $s$ and the other required objects simultaneously. Restrict this map to the fixed height. It still realizes the same tests on $H$ and the seed computations. Normalize the appropriate projection of $F_x$ pointwise in the source to obtain $M$, which belongs to $D$. All the extra tests in §1 belong to $D$. This proves the assertion.

We also have a version for arbitrary heights with finitely many preassigned ordinal markers fixed. For each $s$, arbitrarily high witnessing maps with these markers exist before taking restrictions. There are only set many descriptions, so at least one description with this $s$ recurs at arbitrarily large heights.

In particular for a $D$-definable family $P$ of descriptions which contains all the descriptions at such a height, or all the arbitrarily recurrent descriptions with the chosen fixed markers, there is a $\pi$ with the following two properties.

* Every $s\in D$ has a realization with this $\pi$ in $P$.
* The three tests and the test-transfer rule of §1 hold for every member of $P$ with this $\pi$, provided $P$ consists entirely of descriptions satisfying the stated local tests.

The array of 50 using this $P,\pi$ belongs to $D$. Hence the first property suffices to supply a complete predictor.

## 3. A uniform ordinal test

For any set $P$ of descriptions and any $\pi$, perform 50 using the low description coordinate $a=e|\nu$ in place of the map for all ordinal tests. This is a bounded set construction. In the absence of a complete predictor or of a first plateau give the output zero. Otherwise take the first plateau index $j$, height $r_j$, and form the set of ordinals $\alpha<\nu$ for which some $P$-description at $\pi$ has table of height $r_j$ belonging to $S_{j+1}$, fixes $\alpha$, and matches through $j+1$ below $\alpha+1$. If this set is bounded let $B(P,\pi)$ be the supremum of its successors. Otherwise give the output zero as well.

For the genuine $\pi$ of §2 and any such $P$, the bounded case holds. Indeed the proof of 50 §3 works for each one table. A set of distinct first bounds for such tables injects into $\mathcal P(V_\lambda)$ by the corresponding disjoint nonempty classes of tables, so these bounds have supremum $<\nu$.

For each fixed $P$,

$$
         B_*(P)=\sup_\pi\big(B(P,\pi)+1\big)<\nu.
$$

Here use regularity and the Hartogs bound of §1 applied to the disjoint nonempty fibers of $B(P,\cdot)$. In particular no well-order of the set of parameters is required.

For the genuine $\pi$ a cofinal set of ordinals $\delta<\nu$ has a witnessing description at the first plateau matching through $j+1$ below $\delta$ with $a(\delta)=\delta$. For every such $\delta>B(P,\pi)$,

$$
                  \delta=\sup_{n<\omega} a^n\big(B(P,\pi)\big).
$$

The right side is at most $\delta$ and is a fixed point by countable continuity of the realizing map, also when the sequence is eventually constant. A smaller value contradicts the choice of $B$ by restricting the match to the smaller fixed point plus one.

Consequently it is impossible for all descriptions in this family at the genuine $\pi$ to be realized by maps of sufficiently high ranks **preserving $P$**. Here the rank requirement is only to contain $P$ and the fixed-rank calculations of this section. In fact for each such realization one would have

$$
           a^n(B(P,\pi))=B(P,e^n(\pi))<B_*(P)\quad(n<\omega).
$$

The left sides are unbounded jointly over these descriptions and $n$. One can also work with the single ordinal $B_*(P)$ if it is fixed by all the maps.

## 4. A limitation and the remaining problem

For $P$ the unrestricted set of descriptions, there is a bound $T$ on the first occurrence heights for every description, with extra room for set satisfaction. Any realizing map at a limit rank above $T$ fixes $P$, since $P$ is then computed correctly from the fixed constants. Therefore for the genuine $\pi$ all the descriptions witnessing $\delta>B_*(P)$ in §3 have **only** bounded-height realizations, below this one threshold. Taking a new run with a larger initial height does not erase these earlier realizations from $P$.

For a potential refinement, put

$$
 d\in P_\theta\quad\Longleftrightarrow\quad
 \exists\zeta\ \text{arbitrarily high realizations }e\text{ of }d
                       \text{ satisfy }\sup_{n<\omega}e^n(\theta)<\zeta .
$$

Use only $\sigma>\theta$. These sets decrease with $\theta$ and are eventually constant since the universe of descriptions is a set. The final value $P_\infty$ still satisfies §2. Indeed choose an ordinal marker in the final interval and require that marker to be fixed. Conversely, for any prescribed $\theta$, each member of $P_\infty$ has arbitrarily high realizations whose iterates on $\theta$ are bounded independently of the realizing height. This does not give a single choice of bound working simultaneously for all $\theta$. We have no proof that the value $P_\infty$ can itself be computed correctly in enough of its realizing ranks, or even that its bound $B_*(P_\infty)$ has suitably bounded images there.
