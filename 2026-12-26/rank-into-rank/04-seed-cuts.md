# Local tests at an opening height

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

These notes isolate an obstruction in the bounded game. The last step is open. All references to the game are to [the second version](02-bounded-tail-game.md).

## 1. A seed with a common measure

For inaccessible $b<\eta<\lambda$, $x\in V_\eta$, $U\subseteq\mathcal P(V_b)$ and each fixed natural number $i$, write

$$
 Z^\eta_i(b,x,U)\quad\Longleftrightarrow\quad
 \exists r\in E_i\ \bigl(\operatorname{crit}(r)=b,\ r(b)=\eta,\
 U=\{Y\subseteq V_b:x\in r(Y)\}\bigr).
$$

Let $Z^\eta=\bigcap_i Z^\eta_i$. Put $\eta\in D_b^*$ if every $x\in V_\eta$ has some $U$ with $Z^\eta(b,x,U)$. Any actual first image $\eta\in D_b$ has this property. Indeed, the first trace fixes the image of every subset of $V_b$.

At any opening from $\kappa$ to $\rho$ in $C$, any witness $r$ for $C_0$ satisfies

$$
 r(Z^\kappa)=Z^\rho,\qquad
 r(\{b<\kappa:\kappa\in D_b^*\})=\{b<\rho:\rho\in D_b^*\}.
$$

Indeed $Z^\kappa_i\subseteq V_\kappa$ is defined over $B$ by a fixed formula for each $i$. The same argument as for $C\cap V_\kappa$ gives the first equality. The quantifiers over $x,U$ in the second equality are computed in $V_\lambda$. Similarly $r$ transports the full array of the $Z^\eta$ at all $\eta<\kappa$.

The following weaker statement needs no common trace. Suppose $\eta\in D_\kappa^*$ and $\chi<\eta$. There is an $E_n$ witness $r_n$ from $\kappa$ to $\eta$ for each $n$ such that

$$
 r_n(C\cap V_\kappa)\cap V_\chi=C\cap V_\chi
$$

for **every** $n$. Choose the seed

$$
 x=(\chi,\langle C_i\cap V_\chi:i<\omega\rangle)\in V_\eta.
$$

Fix a common $U$ witnessing $Z^\eta(\kappa,x,U)$ and take $r_n$ witnessing each clause. For fixed $i$ form the single test $Y_i\subseteq V_\kappa$ consisting of $(\zeta,z)$ with $z$ an $\omega$-sequence and $z(i)=(C_i\cap V_\kappa)\cap V_\zeta$. For all sufficiently large $m$,
$r_m(C_i\cap V_\kappa)=C_i\cap V_\eta$. Thus $x\in r_m(Y_i)$, so $Y_i\in U$, so $x\in r_n(Y_i)$ for every $n$. Intersect over $i$ in $V_\lambda$. The same seed may package all the $Z_i^\nu$ at all $\nu\le\chi$, and any fixed countable sequence of such uniformly cut-definable arrays. For an entire bounded family of actual nodes one tests the whole family against each $C_i$ as one set. This makes no interchange of an unbounded universal quantifier with a varying witness.

## 2. What an endpoint test would yield

Consider an adaptive game at $b$ with initial caps $f(\rho)<b^+$ for first images $\rho$. For each $\eta$ in a suitable family of test cuts, require the caps on all first images below $\eta$ to be bounded by a single ordinal below $b^+$. On the bounded game at $\theta$ include $\theta$ itself in the test if it belongs to the family. This uses the array at $\theta$, separate from $C\cap V_\theta$. A first trace transports the whole array for $D^*$, so the argument of the bounded game transfers a global II winning strategy at all smaller starts to bounded strategies at true first images. In particular the transported strategy there has a uniform bound, since true first images belong to $D^*$. Choose the least successful such bound at each test endpoint and a corresponding strategy whenever it exists.

At a minimal winning start $\kappa$ the desired global caps at all actual images $\rho$ are the least successful bounded caps $\beta_\rho(\kappa)$ plus one. This suffices for all first comparisons by the calculation with $Q_1$ in [the first-move note](../main/05-game-obstruction.md). Suppose they are unbounded below some test cut $\eta\in D_\kappa^*$. As $\eta$ is regular and above $\kappa^+$, already a collection of $\kappa^+$ witnesses lies below some $\chi<\eta$. Part 1 allows us to transport the bounded tree and every proper-cut test up to $\chi$ correctly along $r_n$. If the transported lower strategy had a uniform bound at start $\kappa$ in this model, its restrictions to every one of these images would provide a single bound for the conflicting $\beta_\rho(\kappa)$.

The obstruction is that we need

$$
 \kappa\in r_n(\{b<\kappa:\kappa\in D_b^*\}).
$$

This holds for an actual common trace. The chosen seed for a weaker opening only supplies correctness of the proper cuts through $\chi$. It gives no simultaneous agreement about all $x\in V_\eta$. The problem remains even if we require a bound only on the segment below $\chi$ for some single $x$ encoding $\chi$ and its bounded data. Then we need the transferred relation to recognize **that same** $x$ as having a common witness $U'$.

## 3. The self-reference obstacle

Write $r_n=k_n\circ j_U$ using the ultrapower by the common seed measure of $x$. Its factor maps $k_n$ take the same seed class to $x$. For each fixed $i$ the desired actual pair $(x,U)$ belongs to the transported $i$th test for large $n$. To use the common-seed argument a second time, we would like $U$ itself to be available in the common hull. This cannot be presumed. In general it would amount to putting the derived ultrafilter in its own ultrapower. One can encode $(x,U)$ in a **new** seed, but the common measure on that new seed would then be needed at the endpoint.

In formula terms, if the internal intersection fails, the common ultrapower has a function sending a proposed measure to its first failed test number. Its $k_n$-images evaluated at the external $U$ can grow with $n$. No bound has been proved for them.
