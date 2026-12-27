# 42. Simultaneous stationary reflection above fixed cofinalities

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Assume ZFR. Write $A=j,\ \kappa=\operatorname{crit}A,\ \lambda=\kappa_\omega(A)$, and let $A_m$ be the finite self-application shifts. All the stationary sets and cofinalities in this note are in **the ambient universe**.

We use [Goldberg, *Measurable cardinals and choiceless axioms*, Theorems 2.20, 3.3 and 4.11](https://arxiv.org/pdf/2106.05916) for arbitrarily high regular cardinals, arbitrary prescribed completeness of the club filter at sufficiently high regular cardinals, and the decomposition of a thin stationary set into at most $\lambda$ atoms there. The argument with least bad heights below is a parameter version of the method of Goldberg's Lemma 2.4 and Theorem 2.9. We also use eventual stability of ordinals under the shifts, from [Schlutzenberg, *On Reinhardt cardinals*, Lemma 3.4](https://arxiv.org/pdf/2002.01215#page=7). The simultaneous reflection calculation and the recursion below are given explicitly. No inconsistency follows here.

Put $S^\Theta_\sigma=\{\xi<\Theta:\operatorname{cf}\xi=\sigma\}$ for an infinite regular $\sigma<\Theta$. Given a set $D$ of such regulars and an index set $X$, write $R(\Theta,D,X,\rho)$ for the assertion that for every family of stationary sets $S_z\subseteq S^\Theta_{\sigma_z}$, with $z$ in any subset of $X$ and $\sigma_z\in D$, the set

$$
   \{\delta\in S^\Theta_\rho:
       \forall z\quad S_z\cap\delta\text{ is stationary in }\delta\}
$$

is stationary in $\Theta$. The regular $\rho$ must work for every such family. The reflection points may depend on the family. No point reflects all stationary subsets of a given cofinality at once, since one could delete an initial segment through that point.

## A supply of extensions

Suppose $D$ is any set fixed by all sufficiently late $A_m$, and $\nu<\lambda$. There are arbitrarily large ordinals $\eta$ such that, at every sufficiently high domain rank $\zeta>\eta$, there exists an elementary map

$$
          i:V_\zeta\longrightarrow V_{\zeta'},\qquad
          i(D)=D,\quad \operatorname{crit}i>\nu,\quad i(\eta)>\zeta.
                                                                    \tag{1}
$$

In fact the argument gives this for every $\zeta>\eta$ by choosing $\eta$ above the ranks of the parameters. Any finite number of additional fixed parameters of the same kind can be packed into $D$.

Otherwise start above all successful ordinals, at $b$ larger than the ranks needed, and define $\eta_0=b$. Given $\eta_\xi$ let $\zeta_\xi>\eta_\xi$ be the least domain height with no such map for this value of $\eta$, and set $\eta_{\xi+1}=\zeta_\xi+1$. Use suprema at limits. This is a strictly increasing sequence defined in the pure language from $D,\nu,b$. Take a late $A_m$ fixing these parameters with critical point $c>\nu$. Then

$$
           A_m(\eta_c)=\eta_{A_m(c)}\ \ge\ \eta_{c+1}>\zeta_c .
$$

Its restriction at $\zeta_c$ contradicts the definition of $\zeta_c$.

## The small quotient on one cofinality

If $\Theta$ and $\sigma$ are regular, $A(\Theta)=\Theta,\ A(\sigma)=\sigma$, then $A$ fixes every point of $S^\Theta_\sigma$ on a club relative to that set. Indeed at a closure point $\alpha$ there, apply $A$ to a cofinal map $f:\sigma\to\alpha$. Since $A[\sigma]$ is cofinal in $A(\sigma)=\sigma$, the image values $A(f(\xi))$ for $\xi<\sigma$ are cofinal in $A(\alpha)$ and below $\alpha$.

The set $S^\Theta_\sigma$ is thin. At a point of cofinality $\sigma$, a continuous cofinal sequence with successor values at successor steps gives a club avoiding that cofinality below the point. For $\sigma=\omega$ use a cofinal sequence of successors. Consequently at sufficiently high regular $\Theta$ the atoms on it have a wellorderable set of classes modulo the nonstationary ideal by Goldberg's Theorem 4.11. More precisely use the partition into at most $\lambda$ atoms, and a club filter complete for sequences of length $\lambda$. Each stationary subset meets one of the pieces stationarily, and hence includes that piece modulo the ideal. This also shows that the classes of the pieces exhaust the atoms.

Write $\mathcal A_\sigma$ for this set of atom classes. The preceding fixed-point observation gives $A(S)=S$ modulo the nonstationary ideal on $S^\Theta_\sigma$ for each $S\subseteq S^\Theta_\sigma$. Thus $A(\mathcal A_\sigma)=\mathcal A_\sigma=A[\mathcal A_\sigma]$ and $A$ fixes each class individually. In particular

$$
                              |\mathcal A_\sigma|<\kappa .         \tag{2}
$$

For an enumeration without repetitions, its image is already exhausted on the direct image of its index set. An ordinal domain at least $\kappa$ would miss $\kappa$ in that direct image. The same argument with $A_m$ gives the bound $\operatorname{crit}A_m$ when the two cardinals are fixed only by that shift.

## Uniform choice of a reflecting cofinality

Let $D$ be a set of infinite regular cardinals fixed individually by $A$, with $\operatorname{otp}D<\lambda$. Fix an arbitrary index set $X$ and an ordinal bound $\gamma>\sup D,\lambda$. Take $\nu<\lambda$ at least $\kappa,\operatorname{otp}D$. The set $D$ is fixed by every sufficiently late $A_m$, by applying the maps to its increasing enumeration. Thus choose an $\eta>\gamma$ as in (1) with both $D,\gamma$ fixed.

For all sufficiently high regular $\Theta>\eta$ fixed by $A$, there is a regular

$$
            \gamma<\rho<\eta
     \quad\text{with}\quad R(\Theta,D,X,\rho).                      \tag{3}
$$

The height requirement can be made independent of $D$ once $X,\eta,\lambda$ and the decomposition bound are specified.

Choose a set $J$ bounding the size of a simultaneous hitting set for any $\eta$-sequence of nonempty sets, by [Goldberg's Theorem 2.24](https://arxiv.org/pdf/2106.05916#page=11). In addition to the assumptions used for (2), require the club filter on $\Theta$ to be closed under intersections indexed by subsets of $X$ and $J\times X$. This is possible since for any fixed set $Y$, completeness up to the Hartogs number of $\mathcal P(Y)$ suffices by [Goldberg's Lemma 3.5](https://arxiv.org/pdf/2106.05916#page=13).

First take any allowed family $\vec S$ indexed by a subset of $X$ or of $J\times X$. For each $\sigma\in D$ and $a\in\mathcal A_\sigma$, define

$$
 B_{\sigma,a}=\{\beta\in S^\Theta_\sigma:
       \forall z\quad (\beta\in S_z\ \longleftrightarrow\
                             a\text{ is contained in }S_z\text{ modulo NS})\}.
$$

This set is stationary. Take one representative of $a$. For each coordinate the exceptions to that coordinate's required answer on the representative form a nonstationary set by atomicity. Their union is nonstationary by the closure just imposed. This proof requires only one representative at a time.

Every $S_z$ contains **as a subset** some $B_{\sigma,a}$, by the decomposition. Thus we have a family of stationary witnesses that is exhaustive without choosing representatives uniformly. Inclusion modulo nonstationarity here would not suffice for the argument at a particular reflection point.

For an arbitrary club $C\subseteq\Theta$, use (1) at a rank sufficiently far above $\Theta$ and the parameters to compute these assertions correctly on both sides. Then $i(\Theta)$ is regular and $i(\Theta)>i(\eta)>\Theta$. Put

$$
                          d=\sup i[\Theta]<i(\Theta).
$$

Here $\operatorname{cf}d=\Theta$, by regularity of $\Theta$ and the strictly increasing cofinal enumeration, and $d\in i(C)$. In particular $i(\gamma)<\operatorname{cf}d<i(\eta)$.

The map $i$ fixes every member of $D$ since it fixes $D$ and has critical point above its order type. For each $\sigma\in D$, every stationary $S\subseteq S^\Theta_\sigma$ has $i(S)\cap d$ stationary in $d$. To see this, the map $\beta\mapsto\sup i[\beta]$ at limit arguments is continuous cofinal in $d$ and takes the value $i(\beta)$ at cofinality $\sigma$, by $i(\sigma)=\sigma$. Pull any club in $d$ back along that map to obtain a club of limit arguments in $\Theta$, which must meet $S$.

By (2) the image $i(\mathcal A_\sigma)$ is exhausted by the classes $i(a)$ of source atoms. Thus every member of $i(\vec S)$, even at coordinates outside the direct image, contains some $i(B_{\sigma,a})$ and reflects at $d$. By elementarity and the arbitrariness of $C$, the simultaneous reflection points for $\vec S$ with cofinality in $(\gamma,\eta)$ are stationary in $\Theta$.

If there were no single $\rho$ as in (3), for every eligible $\rho$ form the nonempty set of counterexample families indexed by subsets of $X$. Use the hitting-set bound $J$, filling unused ordinal indices by dummy entries as needed. The collected counterexamples can be combined into one family indexed by a subset of $J\times X$. For each eligible cofinality its simultaneous reflection points of that cofinality are nonstationary. Require also that the club filter be closed under $\eta$-indexed intersections. The union over all these cofinalities is now nonstationary, contradicting the previous paragraph. This proves (3).

## A sequence of length $\lambda$ at one regular cardinal

Take $X,\gamma$ fixed by $A$, for instance a sufficiently high fixed rank for $X$ and a fixed ordinal $\gamma>\lambda$. At sufficiently large fixed regular $\Theta$, the following recursion succeeds for every $i<\lambda$. Start with $\sigma_0=\omega$. For $i>0$ use the least regular $\rho$ above $\gamma$ and the supremum of the previous entries such that

$$
                      R(\Theta,\{\sigma_j:j<i\},X,\rho)
$$

holds, and set $\sigma_i=\rho$.

For the uniform height bound, recursively take an increasing sequence of fixed ordinal bounds through $\kappa$ steps. At each successor, for every possible set $D$ of fewer than $\kappa$ fixed regulars among the ordinals bounded at the preceding stage, bound a choice of $\eta$ and the threshold on $\Theta$ for (3), using the preceding ordinal bound plus one as the lower bound for the desired cofinality. Take the least possible bounds or use expanded Collection, then enlarge by countable iteration to an $A$-fixed bound. At limits take an $A$-fixed bound on all the previous bounds. This is a set recursion in ZFR and uses no simultaneous choice of sets. Take $\Theta$ past these bounds. Such fixed regulars exist arbitrarily high by applying the least-regular operation above fixed ordinals, using Goldberg's Theorem 2.20.

Induction now gives success through each $i<\kappa$ and $A(\sigma_i)=\sigma_i$ there, since each of these indices is fixed and the recursion is defined in the pure language with fixed parameters. If there were a first failure at any $i<\lambda$, that $i$ would itself be fixed by $A$. There is no fixed ordinal in $[\kappa,\lambda)$, giving the full assertion. The sequence of length $\lambda$ is therefore fixed **as a set**. For each $i<\lambda$, a sufficiently late $A_m$ fixes $\Theta,\sigma_i$, so the atom classes at that cofinality have cardinality $<\lambda$.

No success at the index $\lambda$ itself follows from the fixed-point argument. Nor do we obtain pointwise fixation of this entire sequence. The assertion about simultaneous reflection always has the order of quantifiers in the definition of $R$.
