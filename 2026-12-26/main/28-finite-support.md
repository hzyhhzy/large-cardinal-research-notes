# Finite support for all witnesses on the first limit base

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

In [26](26-independent-roots.md) the different $v_i:H_*\to H_*$ were independent over $M$. Here we calculate the union of the corresponding finite models in $N=N_0$. Write $F_r=\{0,\ldots,r-1\}$ and

$$
       O_r=G[v_i:i<r]=L(X_*,k|\Theta,\langle v_i:i<r\rangle).
$$

In particular $O_0=G$. For $r>0$ the $k$ parameter is redundant. The notation $O_r$ here uses the **length** of the prefix. This is $O_{F_r}$ in [迭代 15](../iterations/15-finite-lifts-and-forcing.md).

**Theorem.** In $N$, every elementary self-map of $H_*$ whose low code belongs to $X_*$ and whose critical sequence has supremum $\lambda_*$ belongs to some $O_r$. More precisely, if the code belongs to $I_r[X]$, the graph already belongs to $O_r$. Both $k|H_*$ and its ordinal restriction can be used as the generating parameter for $G$.

The requirement on the low code matters. For instance $J_j$ acting on $P$ has critical orbit with supremum $\lambda$, not $\lambda_*$. Its low code need not belong to $X_*$.

## 1. A mixed limit

Starting at $N$, skip successively the coordinates $r,r+1,r+2,\ldots$ by the maps of 26. The model at stage $b\ge r$ is

$$
             D_{F_r\cup[b,\omega)} .
$$

At the next step use the restriction of $h_b$ from 26. The ordinal system is just the tail iteration $J_r,J_{r+1},\ldots$ on $M$. Thus the direct limit is well-founded and its ground part is $P$. The argument about predecessor closure, local collapse and definability in [27 §2](27-expanded-sparse.md) works unchanged.

Let $L_r$ be this direct limit and $H_r:N\to L_r$ its elementary map, extending $I_r:M\to P$. It is crucial that $H_r(X)=X_*$, whereas $H_r(X_*)$ need not be $X_*$ even though each step fixes $X_*$. We identify $L_r$ by using the **original** generator of $N$.

Write $a_i=J_i|V_\lambda$ and $b_{r,i}=H_r(J_i|H)$ for $0\le i\le r$. This is a witness on $H_*$ of low code $I_r(a_i)$, and

$$
 \begin{aligned}
 L_r&=L(X_*,b_{r,0}),\\
 b_{r,i}\circ (I_r|H)&=(I_r|H)\circ (J_i|H),\\
 b_{r,i}\cdot b_{r,i}&=b_{r,i+1}\quad(i<r),\\
 b_{r,r}&=k|H_* .
 \end{aligned}
$$

The third line uses application, or just the low-code calculation and uniqueness. Each $b_{r,i}$ has bounded restrictions in $P$, being the union of $I_r(J_i|L_\gamma(X))$. The last line follows from the low code $i_*$.

For $i<r$ we also have

$$
                b_{r-1,i}= v_{r-1}\cdot b_{r,i}.
$$

Indeed the low code of the right side is $x_{r-1}^+(I_r(a_i))=I_{r-1}(a_i)$. Equivalently one can apply the bounded transport identity to $I_{r-1}=I_r\circ J_{r-1}$. In particular $b_{r,r-1}=v_{r-1}$.

It follows by induction that $L_r=O_r$. For $r=0$ this is the usual expanded limit. For $r>0$, $L_r$ contains $v_{r-1}$ by repeated squaring and contains $b_{r-1,0}$ by the application formula. Conversely $O_r$ has $v_{r-1}$ and $b_{r-1,0}$ by induction. It recovers $b_{r,0}$ by left division, since

$$
 b_{r-1,0}\circ v_{r-1}=v_{r-1}\circ b_{r,0}
$$

and $v_{r-1}$ is injective. This proves equality.

## 2. Reading the graph

Suppose $w$ is a witness as in the theorem with low code $y=I_r(z)$ for $z\in X$. For each $b\ge r$, $y$ is in the range of $I_b$, so $J_b(y)=y$ by [Schlutzenberg, Theorem 4.2, Claim 8](https://arxiv.org/pdf/2006.01077#page=22). By uniqueness of lifts in $N$ we get $h_b(w)=w$. In particular it belongs to every successive stage, by induction. The image $H_r(w)$ is a graph at the next height. For $\xi,\eta<\Theta$ we have

$$
     w(\xi)=\eta
     \quad\Longleftrightarrow\quad
     H_r(w)(s(\xi))=s(\eta).
$$

Here we start the comparison at a sufficiently late stage $b$ with $I_b(\xi)=s(\xi)$ and $I_b(\eta)=s(\eta)$. This uses stabilization for each individual pair without a uniform stabilization time.

In fact the same equivalence holds for any two elements of $H_*$ since $P\subseteq G$ and the same eventual-value theorem holds on all of $G$. The restriction $s|H_*$ belongs to $G$ by the internal iteration. Thus $O_r$ recovers $w$ itself. Every $y\in X_*$ belongs to some $I_r[X]$, which completes the proof.

## 3. Exact traces on the low universe

Let $C$ be the set of codes of witnesses in $N$ on the original base, as in 24. Let $C_r$ be the analogous set in $O_r$ for the first limit base, and $C_\infty$ the set of codes in $X_*$ with such witnesses in $N$. Then

$$
  C_r=I_r(C),\qquad
  C_\infty=\bigcup_{r<\omega} C_r,\qquad
  C_\infty\cap I_r[X]=I_r[C].
$$

The first identity follows by elementarity of $H_r$, the others by the theorem. The square brackets in the last identity indicate pointwise image. In particular $C_\infty\in M$ by bounded coding in $N$. The chain $C_r$ is strictly increasing since $x_r\in C_{r+1}\setminus C_r$, by 26.

The same proof of recovery applies to any set of ordinals in $N$ that is fixed as an object by every $h_b$ for $b\ge r$. Such a set belongs to $O_r$. Being pointwise fixed is insufficient here since the images of a set may have new members.
