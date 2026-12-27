# 30. Strict increase through the moving rank markers

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [28](28-critical-labels-at-successive-truncations.md). This time use $\nu=\tau+\omega\cdot(\lambda+1)$, with $\tau$ a sufficiently large initial ordinal as before. Name $\tau$ in all the tests as a fixed parameter. Put

$$
                 \alpha_i=\tau+\omega\cdot(i+1)\quad(i\le\lambda).
$$

Use a single class $\mathcal H_\kappa$, independent of $i$, and the same test for $Y_i$ as in note 28 with agreement on $V_{\alpha_i}$. Neither $t$ nor $r$ is required to fix $i$. Every level has comparisons by the original pair.

## Low agreement for self-application

For any limit $\alpha$ in the low ranks, if $t,r$ agree on $V_\alpha$, then $t\cdot t$ and $r\cdot t$ agree on $V_\alpha$. This statement does not need $t(\alpha)=\alpha$. Put $\delta=\min\{\xi\le\alpha:t(\xi)\ge\alpha\}$. For $\xi<\delta$, $t\restriction V_\xi\in V_\alpha$. If $\sup t[\delta]=\alpha$, the images of these restrictions give the claim. Otherwise $\delta<\alpha$ and $t\restriction V_\delta\in V_\alpha$ since the output ranks are bounded strictly below $\alpha$. Its two images agree and cover $V_\alpha$.

For a minimizing pair $t,r$ at level $i$, it follows that

$$
                   p=r\cdot t\in\mathcal H_{Y_i},\qquad p(\kappa)=\kappa .
                                                                    \tag{1}
$$

Indeed $t\cdot t$ would witness a smaller comparison together with $p\restriction V_{G(\kappa)}$ if $p$ moved $\kappa$.

Also $t(\gamma)>\gamma$ as in note 28, using a rival $b\in\mathcal H_\kappa$ moving $\gamma$ whose critical point is larger than $i$ when $i<\lambda$. For $i=\lambda$ the index is already fixed by all the maps. In both cases $b$ fixes $\alpha_i$. Thus the two images of its bounded restrictions by $t,r$ agree through heights cofinal in at least $\alpha_i$, even if $t(\alpha_i)>\alpha_i$. The argument of (1) in note 28 applies for this $b$. It does not automatically apply to a witness of least critical point in $\mathcal H_\kappa$.

## The range bound on the profiles

Fix $j<i$ and choose $\zeta$ with $\alpha_j<\zeta$ and $\zeta+\omega\le\alpha_i$. For example take $\zeta=\alpha_j+1$. Define $C^*_\zeta(y)$ to consist of all graphs $g$ with some domain $V_\eta$ for $\eta<\zeta$, **and range contained in $V_\zeta$**, such that for unboundedly many $z\in(\nu,y)$ there is an $h\in\mathcal H_z$ with $h\restriction V_\eta=g$. We allow an arbitrary shorter domain in this definition. We have

$$
 C^*_\zeta(\kappa)\in V_{\alpha_i},\qquad
 C^*_{t(\zeta)}(\kappa)=t(C^*_\zeta(\kappa))
                  =r(C^*_\zeta(\kappa))=C^*_{t(\zeta)}(Y_i).
$$

The tag $t\restriction V_{\alpha_j}$ belongs to the leftmost profile in the second equality chain. Its range lies in $V_{t(\alpha_j)}\subseteq V_{t(\zeta)}$, and fixed points of $t$ are cofinal in $\kappa$. Thus a higher witness $h$ on a rank indexed by some $z\in(\kappa,Y_i)$ agrees with this tag. Since it moves $\gamma$ it moves $\kappa$, proving

$$
                              Y_j<Y_i\qquad(j<i\le\lambda).         \tag{2}
$$

An earlier idea was to use $\alpha_j$ as a prescribed domain and conclude that a matching map is obtained at length $t(\alpha_j)$. This is unsafe. Without bounding the outputs the original profile need not be in $V_{\alpha_i}$. With the bound, the map $t$ itself need not take $V_{t(\alpha_j)}$ into $V_{t(\zeta)}$. In particular this calculation gives no closure of $\alpha_i$ under $t$.

## The second critical image

Use $u_i$ for the minimum of $t(\operatorname{crit}t)$ among the comparisons at $Y_i$. This definition allows the first critical point to vary. Take a comparison attaining it in (1), so $p$ has critical point $u_i$. Inside $V_{G(Y_i)}$ the ordinal $i$ is the first index with no comparison of target strictly below $Y_i$. The computations at lower targets are correct, and (2) applies. Since $p$ fixes all parameters of this definition, including $\kappa$ and $Y_i$, it fixes $i$. It follows that

$$
               i<u_i\quad(i<\lambda),\qquad
               u_j<u_i\quad(j<i<\lambda).
$$

For the second inequality $p$ fixes $j$ and the lower computation as well. At $i=\lambda$ this reasoning only gives $p(\lambda)=\lambda$, as was already required. We obtain $\sup_{i<\lambda}u_i=\lambda$ and $u_\lambda<\lambda$. The critical point of the lower map $t$ at level $i<\lambda$ has not been proved to exceed $i$.
