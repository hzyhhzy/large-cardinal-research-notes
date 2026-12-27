# 28. Strictly increasing second critical images below the full comparison

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This is a rank-segment variant of [the earlier bounded-target calculation for I0](../main/04-minimal-forks.md). The lower point stays at a single regular $\kappa$. The upper cardinal and the least second critical image both strictly increase through the finite truncations. Their second-image supremum is strictly smaller than the corresponding image in the full comparison.

Use [27](27-simultaneous-truncations.md) with the additional requirement on maps that the supremum of the critical orbit be $\lambda$. Add this in all tests before forming the colour. It holds for true late $A_m$ and for their rivals because the latter agree on $V_\lambda$. The requirement is preserved by transport, since every relevant map fixes $\lambda$. In particular, if $t$ is a map in the tests, there are no fixed ordinals in $[\operatorname{crit}t,\lambda)$. This follows directly from the increasing critical orbit.

Use the lower point $\kappa$, the upper point $L$, and the maps $d,e$ from the full fork of 25. Put $c=\min\{\operatorname{crit}t:t\in\mathcal H_\kappa\}$. All maps in this note are required to have critical point above $\rho$ and below $\lambda$ and to satisfy the critical-orbit condition.

## Comparisons between two different ranks

For $n\in\omega\cup\{\omega\}$ put $\nu_\omega=\nu$. Define $Y_n$ to be the least $y>\kappa$ such that there are

$$
 t\in\mathcal H_\kappa,\qquad
 r:V_{G(\kappa)}\longrightarrow V_{G(y)}
$$

with $r$ elementary, $r(\kappa)=y$, $r(\Gamma\restriction\kappa)=\Gamma\restriction y$, and $r$ fixing the constant parameters $\lambda,\mu,\nu,\rho,\mathcal F$, such that

$$
                     t\restriction V_{\nu_n}=r\restriction V_{\nu_n}.
$$

Every such $y$ is regular by elementarity since the regularity test fits in the domains. The restrictions of $d,e$ show $Y_n\le L$ for all $n$. We use maps between ranks to have the entire test at a smaller $y$ available inside any $V_{G(y')}$ for $y'>y$.

Take a minimizing pair $t,r$. For any $b\in\mathcal H_\kappa$ put

$$
                         q_b=t\cdot b,\qquad p_b=r\cdot b .
$$

Then $q_b\in\mathcal H_\kappa,\ p_b\in\mathcal H_{Y_n}$ by the bounded transport argument of notes 25 and 27. They agree on $V_{\nu_n}$, since $b,\ t,\ r$ all fix $\nu_n$, and it is a limit ordinal. If $p_b(\kappa)>\kappa$, then $q_b,p_b\restriction V_{G(\kappa)}$ give a comparison with smaller target. Hence

$$
             p_b(\kappa)=\kappa,\qquad q_b(\gamma)=p_b(\gamma)=\gamma,
             \qquad\gamma=\Gamma(\kappa).                         \tag{1}
$$

The existence of $b\in\mathcal H_\kappa$ moving $\gamma$ was established by the rival argument in 25. Thus $t(\gamma)>\gamma$, since otherwise $q_b t=t b$ would contradict (1).

Moreover $\operatorname{crit}t=\operatorname{crit}r=c$. Indeed $p_b$ fixes $\kappa$ and the data defining $\mathcal H_\kappa$, which is now a set in the domain of $p_b$. Thus $p_b(c)=c$. Choose $b$ with $\operatorname{crit}b=c$. If $\operatorname{crit}r>c$, then $\operatorname{crit}p_b=r(c)=c$, impossible. The reverse bound follows because $t\in\mathcal H_\kappa$. Exactly this argument applies to the original pair $d,e$, using (2) of note 25, so its common critical point is also $c$.

## Strict increases

For $n<m\le\omega$, take a minimizing pair $t,r$ at $m$. Use the profile $C_n$ from note 27. The tag $t\restriction V_{\nu_n}$ belongs to $C_n(\kappa)$, by the closure-point argument there. Since $C_n(\kappa)\in V_{\nu_m}$ and $t$ fixes it, $r$ takes it to itself, which says $C_n(Y_m)=C_n(\kappa)$. Take a witnessing map $h\in\mathcal H_z$ with $\kappa<z<Y_m$ and $h\restriction V_{\nu_n}=t\restriction V_{\nu_n}$. It must move $\kappa$ since it moves $\gamma$. Hence $h\restriction V_{G(\kappa)}$, together with $t$, proves

$$
                                  Y_n<Y_m.                        \tag{2}
$$

Define $u_n$ as the least $r(c)$ among minimizing comparisons at $Y_n$. For $n<m$, take a comparison at $Y_m$ attaining $u_m$ and form $p_t=r\cdot t$. This selfmap at $Y_m$ has critical point $u_m$, fixes $\kappa$, and preserves every parameter needed to compute the test at level $n$. By (2), $Y_n$ and the entire calculation defining $u_n$ fit inside $V_{G(Y_m)}$. In particular their values computed there are correct. Thus $p_t$ fixes $u_n$ and we obtain

$$
                                    u_n<u_m.                      \tag{3}
$$

Likewise the selfmap $e(d\restriction V_{G(\kappa)})$ at the original upper point $L$ fixes $u_n$ for every finite $n$, by $Y_n<Y_\omega\le L$. Its critical point is $d(c)=e(c)$. As $u_\omega$ and $d(c)$ are regular uncountable critical images, we have

$$
              c<u_0<u_1<\cdots,\qquad
              \sup_{n<\omega}u_n<u_\omega\le d(c)<\lambda .        \tag{4}
$$

Similarly $\sup_n Y_n<Y_\omega$. These conclusions do not force continuity at the limit tag. Indeed (4) shows a strict gap there.

The argument used that all the maps fix each $\nu_n$. Replacing the sequence by an ordinal-indexed one as a fixed object loses pointwise fixation once the indices reach the critical point.
