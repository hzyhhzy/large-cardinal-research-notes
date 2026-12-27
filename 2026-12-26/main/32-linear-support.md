# Exact supports from a linear model of left distributivity

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

This settles the right-half question of [31](31-many-factors.md). The low-rank HOD assumption can be avoided completely in this calculation.

**Theorem.** For the genuine roots $w_S$ of 31, and any $A\subseteq\omega$,

$$
                   w_S\in D_A\quad\Longleftrightarrow\quad S\subseteq A .
                   \tag{1}
$$

In particular, $w_{\{a,b,c\}}$ cannot be constructed in the full-base model having all $v_i$ except $v_c$, even though $v_c\cdot w_{\{a,b,c\}}=v_a\cdot v_b$ is in that model. Here $D_A=L(X,\langle v_i:i\in A\rangle)$ contains $M$, hence **all** the low codes.

## 1. Finite terms are separated by the action on all ordinals below $\lambda$

Let $j=J_0|V_\lambda$. Use composition $\circ$ and application $\cdot$. Every finite term $p$ satisfies

$$
              p\circ j^n=j^{n+d(p)}\quad\text{for all sufficiently large }n,
              \tag{2}
$$

where $d(j)=1$, $d(p\circ q)=d(p)+d(q)$, and $d(p\cdot q)=d(q)$. This follows by structural induction. In the application case write $j^n=p\circ j^{n-d(p)}$ and use $(p\cdot q)\circ p=p\circ q$.

If two such terms agree on $\lambda$, they first have the same $d$ by applying (2) to $\kappa_0$. Choose any bijection $e:\kappa_0\to V_{\kappa_0}$ in $V_\lambda$, which exists by inaccessibility and ambient choice. For all sufficiently large $n$ the two images of $j^n(e)$ are identical by (2). The latter is an enumeration of $V_{\kappa_n}$ by $\kappa_n$. Agreement on ordinal inputs gives agreement on $V_{\kappa_n}$ and hence on $V_\lambda$. This argument uses the full ordinal action, without asserting anything about equality on the countable set of critical points alone.

## 2. Pulling the support question down to finite terms

Fix $r>\max S$. Use the notation

$$
 E_i=E_i^r=(J_{r-1}\circ\cdots\circ J_{i+1})\cdot J_i
 \quad(i<r),\qquad K=J_r,\qquad
 B_F=\mathop{\bigcirc}_{i\in F}E_i\quad(F\subseteq[0,r)),
$$

with the smallest index outermost, and the empty composition the identity. We use these terms on $H$ or on $V_\lambda$ as appropriate. The $E_i$ are pure application terms since $(p\circ q)\cdot t=p\cdot(q\cdot t)$. They satisfy $E_i\cdot E_i=K$. Under the mixed limit $H_r$ of [28](28-finite-support.md) they become the $v_i$, since their low codes are exactly the iterated seeds of [迭代 20](../iterations/20-rk-root-correspondence.md). Likewise $K$ becomes $k$.

There is a pure term $W=W_S^r$ with $H_r(W)=w_S$. For a singleton use $E_i^r$. Otherwise write $S=\{a\}\cup D\cup\{c\}$ in the order of 31. If $c<r-1$, use $J_{r-1}\cdot W_S^{r-1}$. When $c=r-1$, use

$$
                   W_S^r=E_a^{r-1}\cdot W_D^{r-1}.
$$

Indeed $E_i^r=J_{r-1}\cdot E_i^{r-1}$ for $i<r-1$. Left distributivity gives, in both cases,

$$
                   E_c^r\cdot W_S^r=E_a^r\cdot W_D^r ,
                   \qquad W_S^r\cdot W_S^r=J_r .
                   \tag{3}
$$

For the square in the second case use $E_a^{r-1}\cdot J_{r-1}=J_r$ by squaring its own square. The first equation and left cancellation on low codes identify the image by 31.

Suppose $w_S\in D_A$. Set $F=A\cap[0,r)$. Its low code belongs to $I_r[X]$, so [迭代 17 §§3–4](../iterations/17-ordinal-root-test.md) gives $w_S\in O_F$ and $w_S\circ g_F=k\circ g_F$ on ordinals below $\Theta$. By elementarity of $H_r$, $W\circ B_F$ and $K\circ B_F$ agree on the original ordinals below $\Theta$. Section 1 implies

$$
                      W\circ B_F=K\circ B_F\quad\text{on }V_\lambda .
                      \tag{4}
$$

Conversely (4) would suffice for membership, by uniqueness of the lifts to $H$ in $N$ ([Schlutzenberg, Theorem 5.6](https://arxiv.org/pdf/2006.01077#page=29)) and the same ordinal test. We only use necessity below.

## 3. A linear left-distributive algebra

Work over the rational vector space $V$ with basis $(b_i:i<\omega)$, each vector of finite support. An element $p$ is a pair $(P_p,L_p)$ in which $L_p:V\to V$ is injective and $V=\mathbb Q P_p\oplus L_p[V]$. Let $n_p$ be the unique linear functional with $n_p(P_p)=1$ and $n_p L_p=0$. Define $u=p\cdot q$ by

$$
        P_u=-P_p+L_p P_q,\qquad L_uP_p=2P_p,\qquad
        L_u L_p=L_p L_q.
        \tag{5}
$$

This uniquely defines the result and gives another such pair. Indeed the image of $L_u$ is $\mathbb Q P_p\oplus L_p L_q[V]$. In particular

$$
               n_{p\cdot q}P_p=0,\qquad n_{p\cdot q}L_p=n_q .
               \tag{6}
$$

This operation satisfies left distributivity. The vectors on the two sides of $p\cdot(q\cdot z)=(p\cdot q)\cdot(p\cdot z)$ are both $-P_p-L_p P_q+L_p L_q P_z$. For the operators, the left side doubles $P_p$ and $L_pP_q$, and sends $L_p L_q v$ to $L_p L_q L_z v$. On the right substitute $u=p\cdot q$. The operator doubles $P_u$ and also doubles $P_p$ since $P_p=L_u(P_p/2)$ and $L_{p\cdot z}$ doubles $P_p$. Hence it doubles $L_pP_q=P_u+P_p$. It has the prescribed value on $L_p L_q v=L_u L_p v$ by (5). These arguments cover a spanning set.

Interpret $j$ by $P_j=b_0,\ L_j b_i=b_{i+1}$. For a composition of pure terms let its $L$ be the ordinary product of their operators. We claim that (4) implies

$$
                       (L_W-L_K)L_{B_F}=0.
                       \tag{7}
$$

For each $m$, apply the two sides of (4) to the bounded restrictions of $J_m$ and take unions. This gives equality of pure terms, upon expanding the action of a composition as iterated application. By [Laver's freeness theorem](https://arxiv.org/pdf/math/9204204#page=1) all these equalities hold in our left-distributive algebra. The effect on the $P$ vector of applying a pure term $p$ is $v\mapsto-P_p+L_pv$. Thus the two composite affine maps agree on all

$$
            P_{J_m}=b_m-\sum_{i<m}b_i ,
$$

as follows from (5), or from $J_m=j^m\cdot j$. Subtraction for consecutive $m$ gives (7) on $2b_m-b_{m+1}$. Both products have equal action on sufficiently late basis vectors, since a generator is a shift, each pure term is still a shift on a tail by (5), and the two products have equal lengths. Descending induction gives (7) everywhere. This use of freeness only requires the pure application algebra.

## 4. Detecting each omitted coordinate

In this section index $i$ on $P_i,L_i,n_i$ means $E_i^r$. One has

$$
 \begin{gathered}
 L_K b_h=\begin{cases}2b_h&h<r,\\ b_{h+1}&h\ge r,\end{cases}
 \qquad P_i\in [b_0,\ldots,b_{r-1}],\qquad n_i(b_h)=0\ (h\ge r),\\
 n_i(P_j)=
   \begin{cases}0&i<j,\\1&i=j,\\-1&i>j.\end{cases}
 \tag{8}
 \end{gathered}
$$

For $L_K$, the recurrence for the square in (5) gives twice the identity on $P_{J_{r-1}}$ and agrees with $L_{J_{r-1}}$ on its range. This gives the formula by induction. When the length increases by one the old terms become $K\cdot E_i$, and the last term is $K$. Equations (5) and (6) preserve the old pairings and give respectively $0$ and $-1$ for the new cross pairings. They also preserve the asserted support bounds at the new length. The base case $r=1$ is immediate. In particular the $n_i$ are linearly independent.

For any $p$ with $p\cdot p=K$, (5) gives

$$
          n_p(P_K)=-1,\qquad L_p-L_K=(P_K-P_p)n_p.
          \tag{9}
$$

Indeed the operator difference vanishes on the range of $L_p$ and has the indicated value on $P_p$. In particular $P_K-P_p\ne0$. Equations (8)–(9) now give

$$
 n_i L_j=\begin{cases}
       2 n_i-n_j&i<j,\\
       0&i=j,\\
       2 n_i&i>j.
     \end{cases}
 \qquad
 n_{E_i\cdot E_j}=(n_i+n_j)/2\quad(i<j).
 \tag{10}
$$

For the last identity evaluate the proposed functional on $P_i$ and on $L_i[V]$ and use (6).

If $S=\{s_1<\cdots<s_{2m-1}\}$, then

$$
          n_W=\sum_{i=1}^{m} n_{s_i}
                   -\sum_{i=m+1}^{2m-1}n_{s_i}.
          \tag{11}
$$

The singleton case is clear. For $W_D$ the sum of the coefficients in (11) is one. The rule (6) is linear in the right functional, so (10) gives $n_{E_a\cdot W_D}=(n_a+n_{W_D})/2$. By (3) and (6), $n_W=n_{E_a\cdot W_D}L_c$. All the indices in this half-sum are strictly below $c$, so (10) yields $n_W=n_a+n_{W_D}-n_c$ as desired.

Finally $L_{B_F}[V]=\bigcap_{i\in F}\ker n_i$. Indeed every such functional vanishes on the product by (10), reading operators from the left, and both sides have codimension $|F|$. By (7) and (9) this intersection is contained in $\ker n_W$. Hence $n_W$ belongs to the span of the $n_i$ for $i\in F$. Independence and (11) force $S\subseteq F$. This proves the required direction of (1). The reverse is $w_S\in O_S\subseteq D_A$ from 31.

The linear model is only a test for inequality. No completeness of this representation for the free algebra is required or asserted.
