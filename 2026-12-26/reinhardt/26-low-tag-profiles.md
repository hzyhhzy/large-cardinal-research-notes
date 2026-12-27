# 26. Low-tag profiles at the first fork

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

The observation about first occurrences of profiles is from the main series. The argument with a recursive decreasing sequence below records a failed attempt to avoid the number of profiles.

Continue [25](25-stationary-copies-of-the-endpoint.md). The arguments here do not use its club-completeness bound. Use its parameter convention, with $\nu>\mu+\omega$ a limit. Let $X'=V_{\nu+1}$. For $y>\nu$ define

$$
 B(y)=\{f\in X':\text{ for unboundedly many }z\in(\nu,y)
           \text{ some }t\in\mathcal H_z\text{ has }
                                   t\restriction V_\nu=f\}.
$$

The tag is its bounded graph. All of $B(y)$ and the sequence of previous values are definable in $V_{G(y)}$ from the named parameters and $\Gamma\restriction y$. Indeed at each $z<y$ there is room for the full collection of witnesses on $V_{G(z)}$ and satisfaction for that rank segment. Thus $d(B(\kappa))=B(\kappa)$ and $e(B(\kappa))=B(L)$.

## Necessary new profiles

For the minimal fork of note 25 the tag $f=d\restriction V_\nu$ belongs to $B(\kappa)$. Take cofinally many $z<\kappa$ fixed by $d$, using countable limits at closure points since $\kappa$ is regular. Each restriction witnesses membership.

On the other hand no $t\in\mathcal H_z$ for $\kappa<z\le L$ has this tag. If it did, then $\kappa\le t(\kappa)<z\le L$. If $t(\kappa)>\kappa$, the pair $d,t$ at $\kappa$ satisfies the conditions for a smaller upper image. Otherwise $t$ fixes $\Gamma(\kappa)$ because it fixes $\Gamma\restriction z$. This contradicts $d(\Gamma(\kappa))>\Gamma(\kappa)$ since the two maps agree on $V_\nu$. In particular

$$
                             f\in B(\kappa)\setminus B(L).         \tag{1}
$$

Enumerate the distinct values of $B$ by order of first occurrence. The index of $B(\kappa)$ in this enumeration must be $\kappa$. It is at most $\kappa$. If it were smaller, $d,e$ would give the same value there since they agree on all ordinals below $\kappa$. Their two images of the enumeration through $\kappa$ are initial segments of the same enumeration, one through $\kappa$, the other through $L$. This contradicts (1). Consequently the index of $B(L)$ is $L$ by transport as well. In particular

$$
                     L<\operatorname{Hartogs}(\mathcal P(X')).     \tag{2}
$$

The low-tag profiles yield a definable injection witnessing the relevant lower bound on that Hartogs number. The estimate only numbers a family of *subsets* of $X'$.

## The simultaneous table and the threshold issue

Introduce an extra parameter $\delta$ in every test of note 25, and form the colours $\Gamma_\delta(y)$ for every $\nu<\delta<y$ simultaneously. In the definition of $\mathcal H^\delta_z$, require preservation of the entire table

$$
            T_z=\{(\rho,y,\Gamma_\rho(y)):\nu<\rho<y<z\}
$$

and fixation of $\delta$. The modified rivals still preserve this table by the bounded tail argument of note 11. The parameter $\rho$ is now a variable in that argument. Define $B(\delta,y)$ by the same unboundedness test using $\mathcal H^\delta_z$ with $z>\delta$. Its values still lie in $\mathcal P(X')$, independently of $\delta$.

There is a common ordinal bound on the coordinates of the first occurrences of all the $B(\delta,y)$, ordering the pairs first by $y$ and then by $\delta$. This follows by Replacement with $j$ over the set of realized values. Hence we may name a $\theta$ larger than this bound and study a fork fixing $\theta$, carrying $T_x$ to the two target tables and requiring $x>\theta$. At the endpoint, $B(\theta,\kappa)$ has a representative from a pair of coordinates below $\theta$. **If** $d,e$ agree on those coordinates, then $d(B(\theta,\kappa))=e(B(\theta,\kappa))$, contradicting (1) whenever the needed cofinal fixed points of $d$ below $\kappa$ are available.

The new lower threshold invalidates the ordinary proof of agreement at all smaller ordinals. Minimality only gives agreement above $\theta$ and below $\kappa$, besides the original low rank. For instance an endpoint $\kappa=\theta+\xi$ with $\xi<\theta$ does not by itself yield agreement throughout $(\nu,\theta)$. Even the regularity proof has to be rechecked at such a threshold. Enlarging the low tag to record the action on all ordinals below $\theta$ changes the bound on possible profile values.

## A separate obstruction to closing the profiles

Consider a nonempty set $S$ of tags of maps of critical point below $\lambda$. There cannot be a witness $h$ of low tag $f$ with $f\in h(S)$ for every $f\in S$, even allowing the witness to depend on $f$. Indeed take $f$ of least critical point $c$ in $S$. Then every tag in $h(S)$ has critical point at least $h(c)>c$. In particular no nonempty family is self-supporting in the stronger sense that each tag in it can be realized by a map fixing that family as a set.

Here is where this affects a recursive variant. Take a regular $\theta>\operatorname{Hartogs}(\mathcal P(X'))$ as an extra fixed ordinal. Work at $y>\theta$. For $\alpha\le\theta$, define $B^\alpha(y)$ by requiring unboundedly high witnesses $h\in\mathcal H^\theta_z$, $z<y$, with tag $f$, such that

$$
        h(B^\beta(y))=B^{h(\beta)}(y)
                      \qquad(\beta<\alpha,\ h(\beta)<\alpha).
$$

The sets decrease, and below $\theta$ the values are eventually constant, say equal to $S$. This follows by regularity since the distinct values can be enumerated by first occurrence. But the value at $\theta$ can be smaller. Every witness at $\theta$ fixes $S$, since $\beta$ and $h(\beta)$ are both in the constant interval when $\beta$ is sufficiently large. Therefore, if $S$ is nonempty, its tags of least critical point cannot belong to $B^\theta(y)$. At earlier stages a witnessing map may send the onset of the constant interval past the stage being tested.

If $y$ is regular and admits a map in $\mathcal H^\theta_y$, its tag belongs even to $B^\theta(y)$. The recursion through $\theta$ is defined inside its own rank from the fixed parameters, and restriction at cofinally many fixed $z<y$ realizes all the required transports. Thus the final change of value is forced in this case, and cannot simply be discarded.
