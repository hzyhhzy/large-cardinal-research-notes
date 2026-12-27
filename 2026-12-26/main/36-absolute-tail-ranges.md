# Reading a smaller first-limit base from seeds acting on the larger base

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

Use the proper I0 setting of [25](25-mixed-ultrapowers.md), and the comparison in [极限模型 25](../limit-models/25-iterated-comparison.md)–[极限模型 27](../limit-models/27-incomparable-grounds.md). This is a consequence of the comparison, independent of how one proves strictness of the base inclusion. It explains why an elementary comparison of grounds need not lift to an identical forcing extension.

Let $W=V_{\lambda_*}^P$, $X_*=(V_{\lambda_*+1})^P$, $X=V_{\lambda+1}$. Put $P'=L(B)$ for a second first limit, and let $F:P'\to P$ carry $B$ to $X_*$, with $F$ the identity on $W$, on every member of $B$, and on ordinals through $\lambda_*$. In particular $B$ and $X_*$ are families of subsets of **the same** $W$. Write $e_n$ for the second system's stage maps and $C_n=F\circ e_n$ on $X$ and below it. Assume the usual critical sequence of the second system is cofinal in $\lambda$.

The second system's actual Prikry seeds, read on the large side, are

$$
 b_n=F\big(e_{n+1}(u_n|V_\lambda)\big),
$$

where $u_n$ is the second system's stage-$n$ embedding. These are elements of $B$. They need not be the auxiliary codes $u^{\circ n}(x_0)$ used to compute the comparison. Write $v_n=b_n^+$ for natural extension to **all** of $X_*$. Each $v_n$ is elementary on $X_*$ by set elementarity of $F$; on $W$ use $b_n$ itself. For $m>n$ let $g_{n,m}=v_n\circ\cdots\circ v_{m-1}$. Finite iteration gives

$$
 C_n=g_{n,m}C_m,\qquad b_i\in\operatorname{ran}v_j\quad(i<j).
$$

The second statement is obtained from the earlier seed's membership in the later stage range, as in [迭代 03](../iterations/03-prikry-presentation.md).

## 1. Absolute intersections

Even with preimages allowed from the larger base,

$$
 \boxed{\displaystyle
       \bigcap_{i\ge n}\operatorname{ran}v_i=C_n[X],\qquad
       \bigcup_n\bigcap_{i\ge n}\operatorname{ran}v_i=B.}             \tag{1}
$$

The easy inclusion uses the commuting factorizations and $b_i\in\operatorname{ran}v_j$ for $i<j$. For a finite interval the intersection is exactly the range of $g_{n,m}$. In detail, if $x=v_n(z)$ belongs to the range of a later $v_j$, the parameter $b_n$ also belongs to that range. The unique preimage $z$ is definable from $b_n,x$ over $X_*$, so $z$ belongs to that range as well. Conversely the later range is closed under evaluation of $b_n^+$ on its members. Induct on the number of factors.

Take $x$ in the intersection on the left. Set

$$
 r=\{a\in V_\lambda:C_n(a)\in x\}.
$$

This is a member of $X$, working in the outer universe with its full $V_{\lambda+1}$. It is not necessary to suppose $x\in B$. Given $\eta<\lambda$, choose $m>n$ so late that $C_m$ fixes $V_{\eta+1}$ pointwise. Write $x=g_{n,m}(z_m)$ using the finite intersection, with $z_m\in X_*$. Then

$$
 z_m\cap V_\eta=r\cap V_\eta
$$

by membership reflection and $C_m(a)=a$ on this rank. Since $g_{n,m}(\eta)=C_n(\eta)$,

$$
 x\cap V_{C_n(\eta)}^P
       =g_{n,m}(z_m\cap V_\eta)
       =C_n(r\cap V_\eta)
       =C_n(r)\cap V_{C_n(\eta)}^P.
$$

The $C_n(\eta)$ are cofinal in $\lambda_*$ as $\eta$ increases to $\lambda$: the image of the original countable critical sequence of the second system witnesses this, using the appropriate tail at stage $n$. Thus $x=C_n(r)$. Finally the union of the $C_n[X]$ is $F[B]=B$ by the direct limit representation of each member.

The proof uses bounded ranks to identify the entire preimage. Just invoking the usual finite-stage representation for $x\in X_*$ would be circular, because the second system a priori represents only the elements of $B$.

## 2. An explicit obstruction to lifting the generic

Suppose the comparison extends to the expanded grounds, with second limit operator sent to $\ell$ on the large side. Write $U_\ell$ for the seed measure there. For each $x\in X_*$ the set

$$
                 A_x=\{b\in Z_\ell:x\in\operatorname{ran}b^+\}
$$

is $U_\ell$-large. Indeed the measure seed $\ell|W$ has $\ell(x)$ in the range of its natural action, as witnessed by $x$. The set $Z_\ell$ is the measure-one set of legal low maps as in iterate 03. The sets $A_x$ are available already in $P$ using the low operator code.

Equation (1) proves exactly

$$
                  x\in B\quad\Longleftrightarrow\quad
                  \forall^\infty n\ (b_n\in A_x).
$$

If $B\ne X_*$ the sequence is not generic on the large side, even though every term is a legitimate point and the whole sequence is generic over the smaller ground for its own measure. In single-tail Prikry forcing, shrinking a tail to $A_x$ is dense. In tree forcing, intersect all subsequent successor sets with $A_x$. Either operation forces eventual membership. This obstruction survives finite changes to the sequence.

In particular take $p=(J_1\cdot J)\circ J$ from [极限模型 26](../limit-models/26-different-grounds.md). The missing element $x_0\in X_*\setminus B_p$ gives one specific failed dense requirement. The family in [极限模型 28](../limit-models/28-subbase-antichain.md) gives many examples with the same ambient base. No failure of elementarity of $F$ follows. One cannot transport genericity merely by checking every condition and every dense set in its pointwise range.

## 3. Prefix-closed tests on omitted parameters

For every $x\in X_*$ and each $n$, the tail assertion $x\in C_n[X]$ in (1) is equivalent to membership in every $A_x$ from position $n$ onward. Thus one may reconstruct $B$ and all the nested $C_n[X]$ inside any transitive ZF model containing $X_*$ and the sequence of low codes. In particular if $B$ is missing from a ground containing $X_*$, that ground cannot contain the whole sequence. No choice of preimages, wellordering of $X_*$ or uniform family of deciding forcing conditions is used.
