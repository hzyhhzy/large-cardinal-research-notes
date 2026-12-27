# No ground-preserving original witness in a coinfinite support model

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

We work in the proper I0 setting of [25](25-mixed-ultrapowers.md)–[30](30-ordinal-support.md). Let $H=L_\Theta(X)$, $Y=V_{\lambda_*}^P$, $H_*=L_\Theta(X_*)^P$. In the formulas about elementarity on $M$, take the proper extension of the witness.

**Theorem.** Suppose $u\in N$ is an elementary witness on $H$ with critical sequence cofinal in $\lambda$, and

$$
                u(X_*)=X_*,\qquad u(k|\Theta)=k|\Theta.
                \tag{1}
$$

If $u\in D_A=M[\langle v_i:i\in A\rangle]$, then $\omega\setminus A$ is finite. No HOD hypothesis or restriction to finite terms is needed.

This discharges the ground-preserving case left in [29](29-support-of-lifts.md). It does not say that every original-base witness preserves these particular first-limit parameters.

Write

$$
  E_A=Y_A\cap\lambda_*=
       \bigcap_{a\in A}\operatorname{ran}(x_a|\lambda_*),
 \qquad g_F=\mathop{\bigcirc}_{a\in F}v_a,
 \qquad p_i=g_{A\cap i}.
$$

An empty intersection is taken in $\lambda_*$, and the least index in a composition is outermost. $E_A$ is a set of ordinals in $M$, constructed from the low codes alone. By [30 §2](30-ordinal-support.md), $u$ fixes every member of $Y_A$, hence

$$
                           E_A\subseteq u(E_A).
                           \tag{2}
$$

The key will be that **only a fixed finite number of the range tests are needed to recover $E_A$ from $u(E_A)$**.

## 1. Low generators for the intersection

For $i\notin A$, let

$$
                           d_i=p_i(x_i)\in X_* .
$$

Thus $d_i\in v_a[H_*]$ for every $a\in A$. For $a<i$ this uses the finite range identity in [迭代 23](../iterations/23-iterated-root-support.md). For $a>i$ all the low codes involved are in $I_a[X]\subseteq v_a[H_*]$ and we use the definable low actions.

Every $\xi\in E_A$ is obtained by evaluation from $I_0[H]$ and finitely many of these $d_i$. Here are the details to ensure that this statement also works for infinite $A$. Choose $m$ with $\xi\in I_m[V_\lambda]$ and let $F=A\cap m$, $D=m\setminus F$. By the finite range identity, $\xi=g_F(\eta)$. Since $x_j\in I_m[X]$ for $j<m$, the preimage $\eta$ is in $I_m[V_\lambda]$ by taking unique preimages of low maps there. Write $\eta=I_m(b)$.

On the original base put

$$
      e_j=(J_{m-1}\circ\cdots\circ J_{j+1})\cdot J_j,\qquad
      B_F=\mathop{\bigcirc}_{j\in F}e_j,\qquad
      L_D=\mathop{\bigcirc}_{j\in D\ \mathrm{decreasing}}J_j .
$$

With $a_i=J_i|V_\lambda$ and $L_{D_{>i}}$ denoting the analogous product for indices $>i$, the finite identities of [迭代 28 §1](../iterations/28-seed-hulls.md) read

$$
      J^m=B_F\circ L_D,\qquad
      I_m(B_F(L_{D_{>i}}(a_i)))=p_i(x_i)\quad(i\in D).
$$

Here $J^m$ is ordinary composition. The identities follow by moving the factors in $F$ to the left in increasing order, using the application identity at each crossing. Also $g_F\circ I_m=I_m\circ B_F$ on the levels in use. By proper ultrapower generation, $b$ has a representation

$$
                   b=L_D(f)\big(\langle L_{D_{>i}}(a_i):i\in D\rangle\big)
$$

for some $f\in H$. Indeed each one-step seed represents all elements, and successive evaluations combine into a function of the tuple. Since $b\in V_\lambda$ its output may be restricted to $V_\lambda$ by a default, and the graph has a bounded code over $X$. Therefore

$$
                   \xi=I_0(f)(\langle d_i:i\in D\rangle).
                   \tag{3}
$$

The empty tuple is allowed. This is a set-level assertion in $N$ with the indicated iteration parameters.

## 2. A uniform bound

Let $\widehat u:N\to T$ be the mixed ultrapower. By [极限模型 24 §1](../limit-models/24-finite-factorization.md) there is a finite $r$ such that

$$
                    \widehat u(I_0)[H]\subseteq I_r[H].
                    \tag{4}
$$

Here $\widehat u(I_0)$ denotes the transformed iteration on the bounded levels. The input $H$ is unchanged because the target still contains $M$ with the same $X,\Theta$. The proof of (4) uses the single proper seed and does not assume that $u$ is a standard shift.

Increase $r$ if necessary for the following fixed parameter. Choose a bijection $b:\lambda\to V_\lambda$ coded in $X$ and set $b_0=I_0(b)$, an enumeration of $Y$ in $P$. Arrange $u(b_0)\in I_r[H]$, since its flat code belongs to $X_*$. For $i\notin A$ put

$$
       c_i=\langle b_0^{-1}(d_i\cap V_{\lambda_n}^P):n<\omega\rangle,
                  \qquad \lambda_n=k^n(\lambda).
$$

The code $d_i$, the enumeration $b_0$ and the whole sequence of cuts $\langle\lambda_n\rangle=I_0(\langle\kappa_n\rangle)$ are in every $v_a[H_*]$ for $a\in A$. Hence so is $c_i$, and each entry belongs to $E_A$. Thus $u(c_i)=c_i$ and $u$ fixes the cut sequence. Now $u(d_i)$ is the union over $n$ of $u(b_0)(c_i(n))$. For every $a\in A$ with $a\ge r$ these arguments and the enumeration are in $v_a[H_*]$, so

$$
                         u(d_i)\in v_a[H_*].
                         \tag{5}
$$

All uses of low graph codes here can take place in $H_*$, which has the required bounded rank segments, sequences and decoding operations in $P$.

Apply $\widehat u$ to the generation statement (3). Its output covers every member of $u(E_A)$, and its generators are in the range of $v_a$ for each $a\in A$ with $a\ge r$, by (4)–(5). The natural indices do not change. Closure under finite evaluation and (2) give

$$
       E_A\subseteq u(E_A)\subseteq E_{A\setminus r},
       \qquad
       E_A=u(E_A)\cap E_{A\cap r}.
       \tag{6}
$$

## 3. A contradiction at each sufficiently late omitted index

Set $L_i=\widehat u(J_i)$ on $H$. Its critical point is $\eta_i=u(\kappa_i)$. Under (1) the sequence of $L_i$ is the finite iteration of $\widehat u(J)$ with the same first-limit ground $G$. Consequently each fixed member of $G$ is fixed by all sufficiently late $L_i$, by the stabilization used in [迭代 05](../iterations/05-sparse-iteration.md), applied inside $T$. In particular this holds for the fixed finite test $E_{A\cap r}\in P$.

When $i\notin A$ the action of $J_i$ and $J_{i+1}$ on $E_A$ is the same: their two increasing reindexings of the $x_j$ agree away from $i$. Applying $\widehat u$ gives

$$
                   L_i(u(E_A))=L_{i+1}(u(E_A)).
$$

By (6), $L_i(E_A)=L_{i+1}(E_A)$ for all sufficiently late omitted $i$.

On the other hand the member of $E_A$ of zero-based index $\kappa_i$ is exactly

$$
                              z_i=p_i(\kappa_i).
$$

In fact $E_A\subseteq p_i[\lambda_*]$ and $p_i(\alpha)\in E_A$ for every $\alpha\le\kappa_i$. For $a\in A$ above $i$, the preimage calculation is immediate since $v_a$ fixes $\alpha$ and $x_j\in v_a[H_*]$ for $j<i$. All the indicated values are below $\lambda_*$. This works also for an empty prefix. By (2) and the pointwise fixation from 30, $u(z_i)=z_i$.

Take $i$ so large that $\kappa_i>\operatorname{crit}(u)$. Since $u$ has critical orbit cofinal in $\lambda$, we have $\kappa_i<\eta_i<\eta_{i+1}$. Both $L_i$ and $L_{i+1}$ fix the index $\kappa_i$, so the identical image of the ordered set $E_A$ gives $L_i(z_i)=L_{i+1}(z_i)$. But

$$
 \begin{aligned}
   L_i(z_i)&=u(J_i(z_i))=u(p_i(\kappa_{i+1})),\\
   L_{i+1}(z_i)&=u(J_{i+1}(z_i))=u(p_i(\kappa_i)).
 \end{aligned}
$$

These are different by injectivity. Here evaluations of $p_i$ on small ordinals use only the low maps, which are fixed by both original shifts at indices $<i$. This proves the theorem.

Equivalently, the last contradiction can be read as the impossibility of predicting $z_i$ using the fixed finite correction (6), as in [极限模型 23](../limit-models/23-retained-submodel.md). The argument just given avoids forcing names.

**Stronger conclusion.** In fact $u\notin D_{\omega\setminus\{i\}}$ for all sufficiently large $i$. The bound $r$ in §2 is independent of $A$. Apply the proof to $A_i=\omega\setminus\{i\}$ for each $i\ge r$ separately. The finite correction $E_{A_i\cap r}=E_{[0,r)}$ is the very same element of $P$ in every one of those applications. Thus the stabilization time in §3 is independent of $i$ as well. This needs no intersection theorem for the models $D_A$.
