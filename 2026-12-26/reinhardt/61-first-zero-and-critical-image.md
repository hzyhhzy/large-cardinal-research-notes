# 61. The first zero and a common critical image

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

Work with [49](49-paired-seeds-and-true-tables.md) in the pure version of [51](51-independent-descriptions.md). This note gives a necessary simultaneous first-zero pattern. It does not prove that the pattern is impossible.

## 1. The maps used in the recursion

Use the genuine upper witnesses of 49 with fixed $x,y,\lambda,\mathcal F,\eta,\Pi,c$, and require the dictionary predictions of 49. Write $D=\mathrm{OD}_{\mathcal F}$. Extra predictions of a prescribed low format are normalized uniformly, so $s_e=e(M)(x)$ for a fixed source function $M\in D$. Let

$$
   \kappa=e(c),\quad h=e(d),\quad
   t_e=H_e|V_{\rho_e},\quad T_e=H_e(t_e),
$$

where the lower $d$ has domain $V_{G(x)}$ and $\rho_e$ is the first covering rank. The map $h$ acts on a rank far above $V_{\lambda+\omega}$, fixes $\lambda$, has critical point $\kappa$, and fixes every member of $V_\kappa$, including $t_e,T_e$. It fixes $s_e$ as well. Indeed $d$ fixes $t_x$ of 49, $h(x)=x$, so $h$ fixes the ordinal code $e(t_x)(x)$. Decode using the fixed parameters. Equivalently require $h(s_e)=s_e$ as a separate qualification and use these correctly decoded genuine predictions to obtain every prescribed $s\in D$. Also

$$
                 h(\kappa)=e(d(c))=e(\kappa),
$$

since $d,e$ agree below $\lambda$.

A true shorter prefix $b$ with $H_e(b)=T_e$ lies in $V_{\rho_e}$. Its rank is strictly below that of $t_e$. Tests at $t_e$ transfer to $b$ with variables $s_e,\kappa$, and individually any ordinal constant $e(\xi)$ for $\xi<\lambda$. In particular $h(\kappa)$ is available by taking $\xi=\kappa$ for that application. A test uses the corresponding source data $M(v),c,\xi$ and is a $D$-subset of the common base. One cannot infer that $\kappa$ is fixed by $e$.

A bounding observation will be useful. For $p\in V_\lambda$ and $\alpha<\lambda$, a partial map $V_\alpha\to\lambda$ in $\mathrm{OD}_{\mathcal F,p}$ has bounded range. Choose a late shift fixing the ordinal parameters of its definition, $\mathcal F$ and $p$, with critical point above $\alpha$. Each output is fixed, hence below that critical point. This applies to definable bounds for families indexed by arbitrary low sets, without any well-ordering of those sets.

## 2. An elementary first attempt

Take a prediction $s_e(v)\subseteq\lambda$ for every $v\in V_\lambda$. Define $Q(t)\subseteq\lambda$ by recursion on $(\operatorname{rank}t,z)$ in lexicographic order. At $(t,z)$ require a witness $e$ with

$$
 \begin{split}
 &t_e=t,\quad \kappa\le z,\quad
   s_e(v)=Q(v)\quad(\operatorname{rank}v<\operatorname{rank}t),\\
 &s_e(t)\cap z=Q(t)\cap z .
 \end{split}                                                     \tag{1}
$$

These are qualifications on a fixed definable class of witnesses with a set of low descriptions. The recursion defines $Q\in D$. A predictor of $Q$ makes $Q(t_e)$ contain $[\kappa,\lambda)$.

Choose $t$ of least rank with $Q(t)$ containing a tail and write $a$ for the least start of such a tail. No witness at $t$ has $s_e(t)$ containing a tail. Otherwise transfer of the tail assertion to $b$ gives a tail of $s_e(b)=Q(b)$, contradicting minimality.

For $z>a$, each witness satisfies $\kappa=a$. Indeed $\kappa<a$ would give the same witness at all positions in $[\kappa,z]$. If $\kappa>a$, $h$ fixes $a$ and $s_e(t)$ contains $[a,\kappa)$. Iteration gives a tail since the critical orbit is cofinal in $\lambda$. At $\kappa=a$, zeros are cofinal below $a$ by the minimality of $a$, a limit ordinal. Hence they are cofinal below $h(a)$ in $s_e(t)$ and $h(a)>z$. This case is not a contradiction.

## 3. Moving the first zero

Use a fresh recursion. For a set $X\subseteq\lambda$, write $g_X(u)=\min([\ u,\lambda)\setminus X)$ when this is defined. Require (1) and the additional condition

$$
 s_e(t)\text{ contains a tail}\quad\lor\quad
 z=h(\beta),\qquad \beta=g_{s_e(t)}(\kappa).                         \tag{2}
$$

The right disjunct includes existence of the indicated zero. If $s_e=Q$ and its row has no tail, that disjunct puts $h(\beta)$ in $Q(t_e)$, whereas $h$ fixes the row, making $h(\beta)$ a zero. A row containing a tail therefore exists.

Choose $t,a$ as in §2 for this recursion. For every $z\ge a$, any witness satisfies

$$
 \boxed{\quad \kappa\le\beta=g_{Q(t)}(\kappa)<a=h(\kappa)=e(\kappa),
                       \qquad h(\beta)=z .\quad}                   \tag{3}
$$

The first disjunct is again excluded by transfer to a shorter prefix. Since $\kappa\le\beta<h(\beta)=z$, matching below $z$ gives the equality for $\beta$ and the bound $\beta<a$. By elementarity $z$ is the **first** zero of the predicted row at or above $h(\kappa)$. Thus $h(\kappa)\ge a$, since a smaller starting point has a zero before $a$. The zeros below $\kappa$ must be cofinal in $\kappa$, since otherwise their image below $h(\kappa)$ is exactly the same bounded set, contradicting the zero $\beta\in[\kappa,a)$. Consequently the zeros below $h(\kappa)$ are cofinal there. As $[a,z)$ is positive, $h(\kappa)=a$.

In particular $a$ is an uncountable regular cardinal. With $X=Q(t)\cap a$ we have $h(X\cap\kappa)=X$. For **every** $\delta<a$, use $z=a+\delta$, obtaining

$$
              \delta<\kappa<a,\qquad \beta=\kappa+\delta .
$$

Indeed $h(\beta)=a+\delta<a+a$ gives $\beta=\kappa+\delta'$ for $\delta'<\kappa$, fixed by $h$. For each $\delta$ the set

$$
 S_\delta=\{u<a: u\text{ is an uncountable regular cardinal},
               \ \delta<u,\ g_X(u)=u+\delta\}
$$

is stationary in $a$. Here the zero can be computed entirely below $a$. The defining condition transfers $S_\delta\cap\kappa$ to $S_\delta$, and $\kappa\in S_\delta$. Any club of $\kappa$ maps to a club containing $\kappa$, so $S_\delta\cap\kappa$ is stationary, and transfer gives the assertion. These disjoint stationary sets are a necessary consequence, not by themselves a contradiction.

By the bound of §1 some one $\kappa<a$ occurs for cofinally many $z$, using the least bounds as a partial function of $\kappa$ if all were bounded. Thus for a fixed $\beta<a$ the $h(\beta)$ can be unbounded in $\lambda$ even with $h(\kappa)=a$. This last statement refers to the resulting family of maps, not to one ordinal action.

One can replace $h$ in (2) by $h^n$ for any fixed $0<n<\omega$. The same proof gives $h^n(\kappa)=a$ and $h^n(\beta)=z$. In the proof, the bounded set of zeros below $\kappa$, if present, would be fixed pointwise and as a whole by the composite. Different choices of $n$ give different recursions.

## 4. Separating the terminal values

Take rows $Q(t,T)\subseteq\lambda$ for $T\subseteq\eta$. Require $T=T_e$ in (1), lower matching on **all** rows of smaller rank, and matching below $z$ for **all** rows at $t$. Apply (2) to the one row $s_e(t,T)$. Since $h$ fixes $T_e$, prediction again gives a tail row. Choose $t$ of least rank with such a row. No witness at $t$ can have a tail in any predicted row there, since the assertion that some row has a tail transfers to the shorter prefix. Formula (3) now holds separately for each tail row with its own first tail point $a$.

Let $s_t^*$ be the list, in order of first appearance, of the different $t(p)$ on true rank restrictions $p$ of $t$ belonging to its domain, as in [58 §3](58-orders-of-readings.md). A row with any positive entry has its $T$ on this list. Take one tail row and its start $a$; among all rows containing $[a,\lambda)$, take the earliest on this list, say $T_0$. For simplicity take the original $a$ least among all tail starts at $t$. Every preceding row has a first zero from $a$, with a common bound $B<\lambda$ by §1. For any $z>B$ in the chosen row,

$$
      g_{s_e(t,T_0)}(a)=z,\qquad
      g_{s_e(t,U)}(a)=g_{Q(t,U)}(a)<B
                     \quad(U\text{ earlier than }T_0).
$$

Here $T_0$ is fixed, as is the shortest prefix $b$ whose value in $t$ is $T_0$.

If there were a bound $B'\in[B,z]$ readable at the **first seed alone** in such a witness, this would be impossible. At $t$ take the first entry $U$ of the list with first zero from $a$ at least $B'$. The parameter $a=e(\kappa)$ is allowed. The existence of the entry transfers to $b$, and individual bit tests give the same $U=T_0$. But $T_0$ has not yet occurred on the list of $b$, by its choice. Thus for such witnesses

$$
                        e[\lambda]\cap[B,z]=\varnothing.
$$

This is a restriction on the maps. An external bound $B$ on the early gaps does not suffice on its own. In particular, neither membership of $B$ in $D$ with extra parameters nor $B\le z$ implies $e(B)\le z$.
