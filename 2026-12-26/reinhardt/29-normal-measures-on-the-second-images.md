# 29. A single bounded comparison problem supports many second images

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Use [28](28-critical-labels-at-successive-truncations.md). The strict gap in (4) of that note persists in the presence of a normal ultrafilter concentrating on earlier second images. The result does not combine the witnesses for different finite tags.

Take a comparison $t,r$ attaining $u=u_\omega$ at $Y=Y_\omega$. Put

$$
                  p=r\cdot t:V_{G(Y)}\to V_{G(Y)}.
$$

We know that $p$ fixes $\kappa,Y,\nu,\rho,\gamma,\lambda,\mu,\mathcal F,\Gamma\restriction Y$ and $c$, and that $\operatorname{crit}p=u=r(c)=t(c)$. Its critical orbit is cofinal in $\lambda$. The derived ultrafilter

$$
                       U=\{S\subseteq u:u\in p(S)\}
$$

is nonprincipal, $u$-complete and normal by the critical-point calculation. For instance, for a regressive function on a set in $U$, its image at $u$ is some $\xi<u$ fixed by $p$, so the fibre at $\xi$ is in $U$. Since $r$ carries $t$ to $p$ by bounded transport, this is also $r(U_t)$, where $U_t$ is the analogous ultrafilter on $c$ derived from $t$.

## Fixing the height and the upper bound

Apply note 27 with $t,r,Y$ in place of $d,e,L$. The transport of the profiles $C_n$ works for maps between ranks and does not need full-height selfmaps. There are club-many $z<Y$ satisfying the simultaneous implication for cofinality $\rho$. Take such a $z>\kappa$ of cofinality $\rho$, also a closure point of $p$. Since $\rho<\operatorname{crit}p$, $p(z)=z$. We have

$$
       \forall n<\omega\ \exists h\in\mathcal H_z\quad
                   h\restriction V_{\nu_n}=t\restriction V_{\nu_n}.
$$

Each such $h$ moves $\kappa$ since $t$ moves $\gamma$. The supremum of the least possible $h(\kappa)+1$ for all $n$ is below $z$ by cofinality. Take $\beta<z$ above this supremum with $p(\beta)=\beta$, possible by iterating $p$ countably often below $z$.

Define $R\subseteq\lambda$ to consist of all $v$ for which there is a $b\in\mathcal H_\kappa$ such that

$$
\begin{gathered}
         \operatorname{crit}b=c,\qquad b(c)=v,\qquad b(\gamma)>\gamma,\\
         \forall n<\omega\ \exists h\in\mathcal H_z\quad
           h\restriction V_{\nu_n}=b\restriction V_{\nu_n},\qquad
                                  \kappa<h(\kappa)<\beta .
\end{gathered}
$$

The witnesses range over sets inside $V_{G(Y)}$. All parameters of this definition are fixed by $p$, so $p(R)=R$. We just proved $u\in R$. It follows that

$$
                            R\cap u\in U.                          \tag{1}
$$

Indeed $u\in R\cap p(u)=p(R\cap u)$.

There are cofinally many $v<\lambda$ carrying normal $v$-complete nonprincipal ultrafilters concentrating on $R\cap v$. Take $v=p^i(u)$ with the ultrafilter $p^i(U)$, for $i<\omega$. Each such $v$ itself belongs to $R$. All these conclusions are for the **same** $\kappa,z,\beta$ and the same original critical point $c$.

## An extra lower bound

Every $v\in R$ is strictly larger than $c$. Moreover, if $\bar u$ denotes the least member of $R$, then

$$
                                  c<\bar u<u .
$$

The bound follows from (1), or because $p$ fixes $\bar u$ and has no fixed points on $[u,\lambda)$. This comparison is with all finite approximations at a common height. It is separate from the comparison with the least upper images $Y_n$ in note 28.

The conditional implication that would suffice here is a lifting theorem turning all the witnesses for one $v\in R$ into one map on $V_{G(z)}$ with full tag $b\restriction V_\nu$. Such a map would move $\kappa$, contradicting minimality of $Y$. Normality in (1) concerns variation of $v$, and by itself supplies no such lifting theorem.
