# 55. Adding the ordinal action to the paired seed

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use the pure version of [49](49-paired-seeds-and-true-tables.md), with $D=\mathrm{OD}_{\mathcal F}$ as in [51](51-independent-descriptions.md). Keep a single actual input $x$, the height $G(x)$, its family $\mathcal H_x$ and $c=m(x)$. The argument here does not solve the fixed-point problem. It shows exactly why a particular extension of the tests necessarily increases their distinguishing power.

## 1. Varying the required fixed points

Let $\mathcal K$ be any $D$-definable subfamily of $\mathcal H_x$ containing the restriction of every sufficiently late genuine shift. Write

$$
  Y=x\times V_\lambda,\qquad
  M_h=\{(u,a)\in Y:h(u)=u,\ h(a)=a\}.
$$

Let $\mathcal U(\mathcal K)$ consist of the ultrafilters on $Y$ containing every $M_h$ for $h\in\mathcal K$. No well-foundedness requirement is necessary here. For every sufficiently late shift $A_m$, the family of ultrafilters is fixed as a set, by its definition, and every member is fixed by the argument of 49 §2. Here the eventual fixation of a $D$-object follows by first fixing its finite definition parameters. The fixed table $\mathcal F$ is the one in the earlier construction.

As usual let the label of a set $Z\subseteq Y$ be the set of ultrafilters in this family containing it. Enumerate the distinct labels for $Z\in D$ using least definition codes, with representatives $\Pi=\langle P_\xi:\xi<\eta\rangle$. Then $\eta<\lambda$. The tests and the enumeration are $D$-objects. If $\mathcal K'\subseteq\mathcal K$ then $\mathcal U(\mathcal K')\supseteq\mathcal U(\mathcal K)$, so a pair of tests with distinct labels remains distinct. In the ordering of least codes the former representatives are still representatives. In particular the order type cannot decrease. This does not say that the former representatives form an initial segment.

## 2. A diagonal contradiction if the labels do not split

Suppose that a family $\mathcal K'\subseteq\mathcal K$ as above satisfies

$$
                    h|\eta=\mathrm{id}_\eta\qquad(h\in\mathcal K').
 \tag{1}
$$

Choose a sufficiently high actual witness $e$ with $C=e(c)>\eta+\omega$, using 49 (1). Let

$$
                      g=e|\eta.
$$

This is a set in $V_\lambda$, since its range is bounded by $e(\eta)<\lambda$. For every $h\in\mathcal K'$, the map $e(h)$ fixes $x$ by the endpoint calculation and has critical point at least $C$. It fixes $g$, since it fixes the domain pointwise and

$$
                    e(h)(e(\xi))=e(h(\xi))=e(\xi)\qquad(\xi<\eta).
$$

Consequently all ultrafilters on $Y$ derived from $e$ at

$$
                       (x,(g,a))\qquad (a\in V_C)
$$

belong to $\mathcal U(\mathcal K')$.

Suppose no former label of a $D$-test splits on passing to $\mathcal U(\mathcal K')$. Then for

$$
              J(a)=\{\xi<\eta:(x,(g,a))\in e(P_\xi)\}
                        \qquad (a\in V_C)
$$

equality of $J$-values gives equality on **every** $D$-test on these new seeds. In this situation $J$ can itself be tested all at once. At a source point $(u,(q,t))$ require $q$ to be a map from an ordinal into the domain of $\Pi$. Use the set

$$
                 B(u,q,t)=
           \{\xi\in\operatorname{dom}q:(u,(q,t))\in\Pi(q(\xi))\}.
$$

For the target $(x,(g,a))$ this expression gives $J(a)$, since $e(\Pi)(g(\xi))=e(P_\xi)$. There is no assertion about the individual images of all the earlier test functions having the original indices.

Use the following one $D$-test. Require $t$ to be a function on some $V_\rho$, with all values subsets of $\operatorname{dom}q$, and require

$$
          \forall b\in\operatorname{dom}t\quad t(b)=B(u,q,b),
                 \qquad B(u,q,t)\in\operatorname{ran}t.
$$

At the target the test says exactly that $a=J|V_\rho$ and $J(a)\in\operatorname{ran}a$. Use only $a\in V_C$, so the ranks of the inspected arguments lie in the domain of $J$.

By 49 §4 every value of $J$ is attained by some argument in one bounded $V_\rho$ with $\rho<C$. Let $A=J|V_\rho$, which is in $V_C$. Put $v=J(A)$, and take the least rank of an argument of value $v$. This rank is below $\rho$, so fix one such argument $b$ of least rank. The test holds at $A$, hence at $b$. In particular $J(b)\in\operatorname{ran} b$ and $b$ is a true restriction of $J$. Thus $v$ is already attained at an element of the domain of $b$, whose rank is smaller than that of $b$. This is impossible.

## 3. An elementary shortcut and its limitation

There is a substantially shorter way to see the necessary splitting, which also shows its limitation. Define

$$
 Z=\{(u,\alpha)\in Y:\alpha<\eta,\ (u,\alpha)\notin P_\alpha\}.
$$

It belongs to $D$. If its new label agrees with that of $P_\xi$, use the principal ultrafilter at $(0,\xi)$. This belongs to $\mathcal U(\mathcal K')$ by (1), so the equality gives a direct contradiction. In fact it is enough that all the maps fix this one index $\xi$. If principal ultrafilters are disallowed but the derived paired measures remain, use the seed $(x,e(\xi))$ and the same diagonal. This works because $e(h)$ fixes $e(\xi)$ when $h$ fixes $\xi$.

In particular the growth in §2 is also forced by a simple ordinal diagonal and should not on its own be taken as an extra consequence against the existence of high maps. As a numerical matter put

$$
                  \mathcal K_\beta
           =\{h\in\mathcal H_x:\operatorname{crit}h\ge\beta\}
                     \qquad(\beta<\lambda).
$$

For this family let $\eta(\beta)$ be the number in ordinal order of §1. The shortcut shows $\beta<\eta(\beta)$, while the label calculation gives $\eta(\beta)<\lambda$. A monotone function with these inequalities need not have any fixed point below $\lambda$.

The use of the entire parameter $g$ may still be useful when restricting the collection of tests to which a comparison applies. The issue is to transfer the required tests without already imposing pointwise fixation of the whole earlier label order by every participating map.
