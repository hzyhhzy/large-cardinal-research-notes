# 45. The regularity condition for simultaneous interpretation is necessary

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [44](44-generic-real-powerset.md), retaining ground DC, real determinacy and universal Baireness of every real set. Do not assume regularity of $\Theta$. As there, $M=L(\mathcal P(R)^W,R)$, where $R=\mathbb R^W$. The following are equivalent.

1. $M$ thinks that $\Theta$ is regular.
2. $M$ has choice for arbitrary families of nonempty sets indexed by the reals.
3. In all pairs of forcing extensions there are coherent elementary maps as in 44 with the indicated action on the interpreted real sets.
4. In one extension $U$ collapsing the old reals to a countable set there is a transitive full-height model $N$ of ZF containing all the new reals and an elementary map $j:M\to N$ such that

$$
              j(B)=B^U\quad(B\in\Gamma),\qquad
              \mathcal P(R_U)^N=\Gamma_U.
$$

Here $\Gamma_U$ consists of the sections using arbitrary new reals of interpreted old binary relations. The embedding is not required to belong to $N$.

The equivalence of 1 and 2 and the implication to 3 are in 44. For 3 to 4 take the first extension trivial and use the forcing of finite lists of old reals ordered by end extension.

## Why 4 forces regularity

First,

$$
                       j(\Theta)=\sup_{\alpha<\Theta}j(\alpha).    \tag{1}
$$

For every $C\subseteq R_U$ in $N$ there are a ground binary real relation $B$ and a real $x\in R_U$ with $C=(B^U)_x$. Using the fixed homeomorphism to code pairs as reals, $B^U=j(B)$. In $N$, the map adjoining $x$ is continuous, so the Wadge rank of $C$ is at most the Wadge rank of $j(B)$, which is $j(|B|_W)$. Wadge ranks are being computed in the respective inner models, and $N$ satisfies real determinacy by elementarity. Their supremum in $N$ is its $\Theta$, giving (1).

In $M$ we have $\operatorname{cf}(\Theta)>\omega$. Otherwise take a cofinal countable sequence of ranks in $M$, and use DC in $W$ to pick one real set of each rank. Coding all these sets as sections of one real set gives a single Wadge bound, a contradiction. All real sets and their Wadge ranks agree between $W$ and $M$.

Suppose $\rho=\operatorname{cf}^M(\Theta)<\Theta$. In $M$ take an increasing cofinal $h:\rho\to\Theta$ and a surjection $b:R\to\rho$. Let $u\in R_U$ code an enumeration $\langle r_n:n<\omega\rangle$ of the old reals. Since $N$ contains all the new reals, it contains $u$ and the decoded sequence. In $N$, the sequence

$$
                  \langle j(h)(j(b)(r_n)):n<\omega\rangle
                 =\langle j(h(b(r_n))):n<\omega\rangle
$$

is cofinal in $j(\Theta)$ by (1). We used only that elementary embeddings between these transitive classes fix ground reals pointwise. But $N$ thinks the cofinality of $j(\Theta)$ is $j(\rho)>\omega$, a contradiction.

The same argument only needs the ground images of binary real relations to be cofinal for continuous reducibility among target real sets. If $\Theta$ is singular in $M$, a purported elementary target after collapsing $R$ that contains all the new reals must have some set of reals of rank above every ground image. It cannot consist of the displayed sections alone. This obstruction does not apply to the one-parameter statement in Remark 9.6, whose base does not contain arbitrary ground real sets.
