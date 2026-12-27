# 48. The last two open steps in the stage approach

**Working note.** This does not settle rank Berkeley in ZF. The notation for a fork and a word is from [47](47-shifted-tree-rank.zh-CN.md).

## Terminal words

Given an alphabet of self-embeddings fixing $k$, use their actions on $\mathcal P(k)$ to compute the word tree $T_D$. Suppose this tree is well-founded and $z$ is the composition represented by a terminal word. Then

$$
D_z=\{A\subseteq k:z(A)\in D\}
$$

contains the fixed-point set of every letter. The word may be empty. A terminal node exists by well-foundedness, without choosing an infinite sequence.

For a lower test map $t$ fixing $k$ with $\operatorname{Fix}_k(t)\in D_z$, the high map $p=e(z(t))$ fixes $k$ whenever the displayed applications are defined as actual set images. To read back the low minimum using $E=d(z(D_z))$, one needs $p(E)=E$ and preservation of the other parameters. A sufficient condition is $\operatorname{Fix}_k(p)\in p(E)$. Membership in $E$ alone does not prove this. Also, the collection of all labels realized at a height need not be preserved by a map acting only at that height. Its definition quantifies over graphs of that very height.

## Exact Mahlo levels

Write $M$ for the stationary reflection operation of [the Mahlo note](../Rank-Berkeley-Mahlo.md). Suppose $\gamma$ is regular and belongs to $M^r(R)$ but fails to belong to $M^{r+1}(R)$, where $R$ consists of uncountable regular cardinals. If a sufficiently high elementary self-embedding $q$ fixes $r$ and maps every ordinal below $\gamma$ below $\gamma$, then $q(\gamma)=\gamma$. Otherwise, for any club $C$ in $\gamma$, the point $\gamma$ belongs to $q(C)$ and to the image of $M^r(R)\cap\gamma$. This reflects a point of $C\cap M^r(R)$, a contradiction. The height must suffice for the relevant iteration tables.

An attempted use takes the labels realized stationarily often at a given exact level and keeps those recurring at unboundedly many levels. To transfer a representative down, the lower level must simultaneously avoid discarded labels and be fixed by the maps involved. Choosing a common closure point of cofinality $\omega$ addresses fixedness, but a recurring label may only recur at upper levels of cofinality $\omega$. There need not be cofinally many common fixed points below any one of those levels.

A possible refinement distinguishes labels recurring on unbounded sets from those recurring on stationary sets at arbitrarily high regular cutoffs. The latter allow intersecting explicit clubs of correct initial computations. This recovers information about the former. No argument identifies the two classes or shows that the representatives needed for the terminal word belong to the stronger one. This is the outstanding uniformity problem.
