# 34. A tree of inversions of the disagreement outputs

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use the notation and families of [33](33-registering-positive-theories.md). The minimum-output calculation is from [02](02-square-root-comparison.md) and [03](03-one-step-obstruction.md). This note gives a strengthened first-deviation constraint using positive tests. No contradiction is concluded.

## Order and ranges

Write $q$ also for the action of the common square on $\mu$. Every $g\in W$ satisfies

$$
 g(\xi)\ge q(\xi),\qquad
 g(\xi)=q(\xi)\ \Longleftrightarrow\ \xi\in g[\mu].
$$

The inequality is the least-counterexample proof in 02. For the nontrivial direction of the equivalence use a sufficiently high witness $B$ with $B(g)=q$ on $\mu$. If $g(\xi)=q(\xi)$, the unique preimage of $g(\xi)$ under $q$ lies in the range of $B$, by elementarity. The other direction follows from $qg=gg$. Here juxtaposition denotes ordinary composition.

Two members agreeing at a point agree below it. If $g(\xi)>h(\xi)$, then

$$
                 g(\xi)>h^\omega(\xi):=\sup_{n<\omega} h^n(\xi).
                                                                    \tag{1}
$$

Indeed each individual orbit has supremum below $\mu$ by using $q$ after the first application and regularity in $\operatorname{HOD}_q$. If the inequality failed then the two suprema would agree by monotonicity of $q$, giving a common fixed point, as in 19.

Say that a position is a triple $p=(f,g,\xi)$, $f,g\in W$, such that $\xi$ is the first disagreement and $f(\xi)<g(\xi)$. Put $y(p)=g(\xi)$. Requiring the first disagreement of a particular pair is preserved on enlarging the family. Let

$$
                 E=\{\alpha<\mu:\forall g\in W\ A(\alpha)\le g(\alpha)\}.
$$

Any ordinal minimum $M$ of the outputs of a nonempty class of positions defined by a condition preserved on enlarging $W$ is in $A[\mu]$, provided the remaining parameters have the same images under the compared maps. One can additionally allow an ordinal threshold $i\in E$ if increasing it makes the condition stronger. In fact, taking a position realizing the minimum, the witness $B$ for its upper member $g$ satisfies $B(W)\subseteq A(W)$, and hence

$$
                        A(M)\le g(M)=q(M)\le A(M).
$$

In particular $g$ and $a=A\restriction\mu$ agree through $M$. If the condition looks at the upper member only through the output, it is permissible to replace $g$ by $a$ in that position.

Write $M$ for the unrestricted minimum. It follows that $M=A(\delta)$ for a first disagreement at which the true member is larger. In fact

$$
                   \delta=\min(\mu\setminus E).
$$

Otherwise $A$ would already have been larger at some earlier argument. For any $h\in W$ with $h(\delta)<M$, it agrees with $A$ below $\delta$: a larger value at an earlier argument would still be less than $M$ and violate minimality at the corresponding first split. All such $h$ have the same value $K=h(\delta)$, again by minimality. By (1),

$$
                           \delta\le K\le h^\omega(\delta)<M .
$$

Every such $h$ is pointwise minimal at any argument where its output is below $M$. This includes all arguments below $h^\omega(\delta)$, but does not by itself cover all arguments below $M$.

## Earlier jumps higher than $M$

For every $\alpha<\delta$ there is a map $g$ splitting from $a$ at some $\xi\in[\alpha,\delta)$ with $g(\xi)>M$.

To check this, add the agreement at $\alpha$ as a condition on $W$, retaining both $a$ and $h$ above. Call this subfamily $U$. The common-image argument gives $B(U)\subseteq A(U)$ for a witness of $h$, since the marker $\alpha,A(\alpha)$ is transported correctly. For $k\in U$ put

$$
        N(U,k)=\min\bigl(\{\ k(i):\exists l\in U\ k(i)<l(i)\ \}
                                    \cup\{\mu\}\bigr).
$$

Then $A(N(U,a))\le h(N(U,h))$, since the two distinguished images of $a,h$ are both $q$. The latter ordinal is at most $h(K)<M$. Thus $N(U,a)<\delta$, proving existence of a larger competitor before $\delta$ and agreeing through $\alpha$. At their first split the larger output is at least $M$, and equality would imply agreement with $a$ through $M$, an impossibility.

## Inversion ranks

Define $p'$ to be a child of $p=(f,g,\xi)$ when its input is greater than $\xi$, its output smaller than $y(p)$, and both its members agree with $f$ through $\xi$. Ranks $R(p)$ in this relation exist by strict descent of the outputs. They are at most $y(p)$. On enlarging the family, a position retains at least its old rank. Put

$$
                  B_i=\min\{y(p):R(p)\ge i\}
$$

when nonempty. The sequence is strictly increasing while defined, since a point of rank at least $i+1$ has a child of rank at least $i$. When $i\in E$, the preceding transport argument gives $B_i=A(\eta_i)$ for an input $\eta_i\ge\delta$. The true member can replace the upper member, since the subtree uses only the lower member's prefix and the comparison at the input.

Every early split $p=(a,g,\xi)$ as in the previous section has rank at least $\delta$. Inductively for $i<\delta$, the existence of $p$ at rank at least $i$ gives $B_i\le y(p)$; equality is impossible because $B_i$ belongs to $A[\mu]$ and $y(p)$ does not. A position with output $B_i$ and upper member $a$ is a child of $p$, since its input is at least $\delta$ and both its members agree with $a$ through $\xi$. This proves the next step. The same argument runs until the first $\alpha$ with $B_\alpha\notin A[\mu]$. Such a first $\alpha$ must occur, since otherwise the induction on the rank of a single $p$ could be run strictly beyond its output.

For instance the additional condition

$$
                                R(p)\ge \xi
$$

is preserved on enlarging the family and is satisfied by every early split. Its minimum is therefore realized with the true map as the larger member at an input $\eta\ge\delta$ of rank at least $\eta$. More generally one can ask for $R(p)\ge F(\xi)$ where $F$ is transported with the same image and $F[\delta]\subseteq\delta$.

## A partial restriction on the first failed rank

Let $p=(f,g,\xi)$ realize $B_\alpha\notin A[\mu]$ at the first such index. Necessarily $A(\alpha)>g(\alpha)$, since otherwise the same witness-specific comparison would place $B_\alpha$ in the range of $A$. Suppose $\xi<\alpha$. For $i<\alpha$,

$$
                   A(\eta_i)=B_i<B_\alpha=g(\xi)<A(\alpha).
$$

Thus the strictly increasing $\eta_i$ lie in $[\delta,\alpha)$ and are cofinal in $\alpha$. In particular $\alpha$ is a limit. At each sufficiently large $\eta_i$, we have $A(\eta_i)<g(\eta_i)$. If $A(\eta_i)\ge\alpha$, then $A^2(\eta_i)\ge A(\alpha)>g(\eta_i)$, contradicting (1). Hence $A[\alpha]\subseteq\alpha$, the $B_i$ are cofinal in $\alpha$, and $g(\xi)>\alpha$. Every disagreement output from an input below $\alpha$ which is at least $\alpha$ and whose lower member agrees with $a$ through that input up to the first split can be compared with these ranks by the same child argument.

For $\xi\ge\alpha$, the displayed strict ordering of all the markers need not hold. Moreover even the first case allows a discontinuity of $A$ at a larger closure point. The argument has not ruled out either case.
