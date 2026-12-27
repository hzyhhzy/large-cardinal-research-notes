# The tail-call game, with a complexity gap

> Working draft · [Series index](README.md) · [Results and scope](../README.md)
>
> **Incomplete argument.** The first bound is missing. See [the remaining obstruction](03-variable-labels.md) and [the audit](../main/05-game-obstruction.md).

A candidate argument, under independent checking. There is a serious timing gap at the last step.

Work in ZFC. Fix a singular strong limit cardinal $\lambda$ of countable cofinality and write $B=V_{\lambda+1}$. A self-map $j:B\to B$ is coded by $i=j|V_\lambda\in B$, with action on subsets of $V_\lambda$ given by

$$
 j(x)=\bigcup_{\xi<\lambda}i(x\cap V_\xi).
$$

For each fixed natural $n$, the property $E_n(i)$ that this codes a $\Sigma_n$-elementary self-map of $B$ with critical point $\kappa<\lambda$ and $j(\lambda)=\lambda$ can be expressed by a single formula over $B$. Include explicitly that $i$ is an elementary self-map of $V_\lambda$ with critical sequence cofinal in $\lambda$. This last requirement is expressible over $B$ because $V_\lambda$ is an element there and satisfaction for it can be coded by subsets of it. All $E_n$ hold for an I1 witness with $\lambda$ the supremum of its critical sequence.

## Moves

At any infinite cardinal $\kappa<\lambda$ consider the following game. Choose natural numbers $N_m$ increasing as specified below. Player I plays successively longer traces

$$
 e_m=r|V_{\kappa_m+\omega},\qquad \kappa_0=\kappa,\quad \kappa_{\ell+1}=r(\kappa_\ell).
$$

Legality at move $m$ requires $e_m$ to extend all preceding traces and to be the indicated trace of some witness $r$ for $E_{N_m}$ at $\kappa$. A new witness may be chosen at every move. Write $s_m=(e_0,\ldots,e_m)$. Then $s_m\in V_{\kappa_{m+1}+\omega\cdot 2}$. Critical points and their finite images are inaccessible.

After seeing $s_m$, player II chooses a code $g_m\in V_{\kappa_{m+1}+\omega\cdot 2}$. After I plays $e_{m+1}$, the response is read as

$$
 \xi_m=\operatorname{Eval}(g_m,e_{m+1}).
$$

The output must be an ordinal less than $\kappa_m^+$. Starting at $m=1$, require also

$$
 \xi_m<Q_{m-1}(\xi_{m-1}),\qquad Q_i=r^i\cdot r,
$$

where $r^i$ denotes ordinary composition and the dot is application. Here $Q_i$ is obtained from any witness for the most recent trace. A player's first illegal move loses. On legal I moves, first check II's preceding reply before asking for another. If all moves are legal forever then II wins. This is an open game for I and is determined even with arbitrary set-sized move spaces.

### The interpreter

A terminal code $(0,\xi)$ outputs $\xi$ if this is an ordinal. A forwarding code $(1,\Sigma,s_m)$ means to compute

$$
 h=e_{m+1}^{m+2}(\Sigma)(s_m)
$$

as successive evaluations of the partial map $e_{m+1}$ on the set $\Sigma$, followed by reading the resulting function at the finite trace node $s_m$. Then replace the current code by $h$ and keep exactly the same input $e_{m+1}$. Malformed cases give output 0. If the process never terminates, its output is 0. Formally a nonzero output is certified by a finite computation ending in a terminal code, and otherwise the output is 0. This is a first-order definition over $B$. Every finite such computation on inputs in $V_\lambda$ belongs to $V_\lambda$.

The only identity needed is

$$
 \operatorname{Eval}((1,\Sigma,s_m),e_{m+1})=\operatorname{Eval}(h,e_{m+1})
$$

whenever the indicated function evaluation is defined. This includes infinite loops. No program may inspect, negate or otherwise modify its forwarded output.

## The upper witness

If $r$ is an I1 embedding then I can play its actual traces forever. If II can stay legal forever this gives a descending sequence along the direct limit of the finite iteration

$$
 V_\lambda\xrightarrow{Q_0}V_\lambda\xrightarrow{Q_1}V_\lambda\xrightarrow{Q_2}\cdots .
$$

Here $Q_0=r$, $Q_{n+1}=Q_n\cdot Q_n$, and $Q_n=r^n\cdot r$. This direct limit is well-founded for I1. See [Andretta and Dimonte](https://arxiv.org/pdf/1712.03877), §3. Thus I wins.

## Reflection of lower counterstrategies

Suppose $\kappa$ is least at which I wins. For each infinite cardinal $b<\kappa$, II has a winning strategy in its game. Record all these in the single function $\Sigma$ on legal I nodes $s_m$ starting at any such $b$ whose last image $b_{m+1}$ is less than $\kappa$. Use the reply at $s_m$ obtained by following the chosen strategy on the I moves specifying that node. This reply is well defined since II wins against every legal I play, including every legal finite sequence. The starting critical point is read from the first trace. Then $\Sigma\subseteq V_\kappa$.

For each fixed $m$ the following statement $C_m(\lambda,\kappa,\Sigma)$ holds in $B$. On every legal I node through move $m$ bounded as above, $\Sigma$ is defined with a reply code of the required rank. All responses from this node's proper nonempty prefixes evaluate legally at the next move, including all applicable strict comparisons. The test quantifies over only this finite sequence, with legality expressed by the individual formulas $E_{N_0},\ldots,E_{N_m}$. This is a finite first-order formula over $B$. Choose $N_0$ large and then $N_{m+1}$ large enough that $E_{N_{m+1}}$ guarantees preservation of $C_m$.

Play against the supposed upper winning strategy of I. After $s_m$, II always plays

$$
 g_m=(1,\Sigma,s_m).
$$

It has the required rank. For each legal subsequent I move $e_{m+1}$ define

$$
 h_m=e_{m+1}^{m+2}(\Sigma)(s_m).
$$

Let $r$ be a full witness for this latest trace. The finite power $r^{m+2}$ preserves $C_m$ and sends $\kappa$ to $\kappa_{m+2}$. Since $\Sigma\subseteq V_\kappa$, the successive images through the input of the last application lie in $V_{\kappa_{m+1}+\omega}$ and agree with the displayed partial-map computation. By the transported $C_m$, $h_m$ exists and has rank less than $\kappa_{m+1}+\omega\cdot 2$.

More generally, after I reaches any later move $j>m+1$ take a witness $r$ for that latest trace. Then

$$
 r^{j+1}(\Sigma)(s_m)=h_m .
$$

Indeed $r^{m+2}(\Sigma)(s_m)=h_m$ by trace extension, and every further step is obtained by postcomposing the earlier power with $Q_{m+2},Q_{m+3},\ldots$ by the application law. Each of these maps fixes both $s_m$ and $h_m$ by its critical point.

## Gap

If I ever reaches $e_{m+2}$ legally, then $C_{m+1}$ is transported, so the previous reply at $s_m$ was legal. But if I wins immediately at $e_{m+1}$ by failure of $\xi_m$, we cannot assume there exists a legal $e_{m+2}$. We may still form $r^{m+3}$ using the full witness for $e_{m+1}$. The exact problem is that $C_{m+1}$ includes a test for the existence of a witness to $E_{N_{m+1}}$ itself, and $E_{N_{m+1}}$ does not appear to imply preservation of that full statement.
