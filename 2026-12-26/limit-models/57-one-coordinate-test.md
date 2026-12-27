# 一处相邻相等和一个根的值域决定整条尾部

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍取原始 I0 的 $M=L(X),P=L(X_*),G=P[k]$ 及 $W=V_{\lambda_*}^P$。所用的是 [迭代 03](../iterations/03-prikry-presentation.md)、[05](../iterations/05-sparse-iteration.md)、[17](../iterations/17-ordinal-root-test.md) 和 [14](14-prikry-commutation.md)。$v_c$ 为 $x_c$ 在首次极限的真提升，$I_c:M\to P$ 为从 $c$ 开始的极限图。

## 1　结论

取 $c<\omega$。分别令 $E=\Theta$ 或 $E=X_*$，相应令 $E^-=\Theta$ 或 $E^-=X$。则

$$
 \boxed{\quad
 I_c[E^-]=\{u\in E:u\in v_c[E],\ J_c(u)=J_{c+1}(u)\}
         =v_c[E]\cap\operatorname{ran}J_c\cap E .
 \quad}                                                         \tag{1}
$$

这里 $\operatorname{ran}J_c$ 取在全 $M$ 上。因 $J_{c+1}J_c=J_cJ_c$，且 $J_c$ 逐点固定 $I_c[E^-]\subseteq v_c[E]$，只需证明中间集合包含于左边。序数情形用 [迭代 14](../iterations/14-shifted-nonreflection.md) 的
$\operatorname{Fix}J_c\cap\Theta=I_c[\Theta]$。

在基底情形还能把中间集合放到任何 [迭代 09](../iterations/09-first-limit-enlargement.md) 的 $W_S$ 上。对无限 $S\subseteq\omega$，

$$
      \{z\in W_S:z\in x_c^+[W_S],\ J_c(z)=J_{c+1}(z)\}
                                      =I_c[X].                   \tag{2}
$$

因此，对任意 $A\subseteq\omega$，

$$
             S\not\subseteq^* A \quad\Longrightarrow\quad
                          W_S\cap M_A=X_* .                      \tag{3}
$$

这里只要求有无穷多个 $S$ 的下标不在 $A$ 中。

## 2　有序域上的推前

在 $G$ 内，取 [14 §1](14-prikry-commutation.md) 的 $Q$ 及 $q:G\to G_1$，以 $a=k|W$ 为种子。写
$Q^m$ 为从左到右的有限 Fubini 积。若 $T$ 在 $G$ 可线性排序，$f:Z^m\to T$ 在 $G$，则

$$
                Q\text{ 与 }f_*Q^m\text{ 交换}
               \quad\Longrightarrow\quad f_*Q^m\text{ 是主超滤子}.
                                                                    \tag{4}
$$

确实，写 $U=f_*Q^m$，把 $U$ 的量词依次移过 $m$ 个 $Q$，得 $U$ 与 $Q^m$ 交换。对第二边作 $f$ 的推前，得 $U$ 与自身交换。若 $U$ 非主，则对角线在两次序下均为零，严格小于和严格大于关系各应与自己的转置同值，矛盾。这里无需良序。

另由 [14 §3](14-prikry-commutation.md) 对角同质化，任意 $G$ 内的 $B\subseteq Z^m$ 满足

$$
    B\in Q^m\quad\Longleftrightarrow\quad
       (\forall^\infty i)\ (x_i,\ldots,x_{i+m-1})\in B.           \tag{5}
$$

对 $B$ 或其补作同质化，原列的所有充分晚合法元组都落到同一边即可。

## 3　一套同时供全部晚根使用的函数

给定 (1) 中间的 $u$。取 $r>c$ 和 $b\in E^-$ 使
$u=I_r(b)$，记 $w=I_c(b)$。由 $v_i I_{i+1}=I_i$，

$$
                 w=(v_c\circ\cdots\circ v_{r-1})(u).              \tag{6}
$$

各中间值是 $I_j(b)$。我们在 $G$ 给出线性可排的域 $T$ 和一族部分单射 $l_z:T\rightharpoonup T$，$z\in Z$。写 $H(z)=\operatorname{ran}l_z$。要求 $T,w,\langle l_z:z\in Z\rangle$ 都被 $J_c$ 固定，并且

$$
 \begin{split}
      u,w,I_j(b)&\in T\qquad(c\le j\le r),\\
     l_{x_i}&=v_i\cap(T\times T),\qquad H(x_i)=v_i[E]\cap T
                                                        \quad(i\ge c),\\
                        q(H)(a)&=q[T].
 \end{split}                                                       \tag{7}
$$

右下是逐点像，不是 $q(T)$。

* $E=X_*$ 时取 $T=X_*$，$l_z=z^+$。集合 $W$ 在 $P$ 可良序，故 $X_*$ 用子集的字典序即可。最后一式即 $a^+[X_*]=k[X_*]$。
* $E=\Theta$ 时取一个 $\delta$ 使 $b<\delta<\Theta$，在 $M$ 取满射 $p:X\to\delta$。置 $\beta=I_c(\delta),T=\beta,\varphi=I_c(p)$。则 $I_j(b)\le I_c(b)<\beta$。对所有 $i\ge c$ 有 $\varphi\in\operatorname{ran}I_i$，从而 $v_i(\varphi)=k(\varphi)$。在 $G$ 中用下面的图作定义，先检验其为单射，再将值限制到 $\beta$，检验失败则用空图：

$$
        \{(\varphi(t),\, k(\varphi)(z^+(t))):t\in X_*\}.
$$

  对 $z=x_i$ 所得未截断图正是 $v_i|\beta$。其所有小于 $\beta$ 的值原像也小于 $\beta$，故得到所需的 $H(x_i)$。在 $q$ 的像中代入 $z=a$，未截断图成为

$$
       \{(k(\varphi)(t),\,k(k(\varphi))(k(t))):t\in X_*\}
                                =k|k(\beta).
$$

  于是截断到 $k(\beta)$ 后值域是 $k[\beta]$。这证明 (7) 的末式。参数 $\varphi,k(\varphi)=I_c(J_c(p)),\beta$ 都在 $I_c$ 值域内。

这里 $Z,X_*,a$ 被 $J_c$ 固定，见 iterate 05，故两种定义都满足固定参数的要求。第二种只使用了 $\varphi$ 与 $k(\varphi)$ 两个实际参数，未假设整个 $v_i$ 在 $G$。

## 4　读回固定点

写 $m=r-c$。在 $G$ 中令 $f(z_0,\ldots,z_{m-1})$ 为 $w$ 在 $l_{z_0}\circ\cdots\circ l_{z_{m-1}}$ 下的唯一原像，无原像时用 $w$ 代替。由 (6)、(7) 和 $J_c$ 的移位公式，

$$
       u_i=J_c^{\circ(i-c)}(u)=f(x_i,\ldots,x_{i+m-1})
                                                      \quad(i\ge c).
$$

又 $u\in H(x_c)$，$J_{c+1}$ 固定 $x_c$ 和 $H$，因为这些参数的定义所用的 $I_c$ 值域包含于 $I_{c+1}$ 值域，且 $x_c\in I_{c+1}[X]$。故

$$
             u_{c+1}=J_c(u)=J_{c+1}(u)\in H(x_c).
$$

连续施 $J_c$，得 $u_{i+1}\in H(x_i)$ 对每个 $i\ge c$ 成立。对这条关系用 (5)，得

$$
      (Qz)\ H(z)\in U,\qquad U=f_*Q^m .
$$

故 $q[T]=q(H)(a)\in q(U)$。由 [14 §2](14-prikry-commutation.md) 的种子判据，$Q$ 与 $U$ 交换。按 (4)、(5)，$u_i$ 最终常值。由 $J_c$ 单射即得 $J_c(u)=u$。序数情形至此证毕。对于 $u\in X_*$，连续施 $J_c$ 将 $u\in H(x_c)$ 推到全部 $i\ge c$，由 [主 36](../main/36-absolute-tail-ranges.md) 的有限值域交及共尾截断，得 $u\in I_c[X]$。这证明了 (1)。

## 5　共同低部

取 (2) 左边的 $z$。对每个 $n\ge 1$，令

$$
                 z_n=z\cap V_{\lambda_n}^P,\qquad
                 \lambda_n=k^{\circ n}(\lambda).
$$

由 iterate 09，$z_n\in W$。若 $z=x_c^+(y)$ 且 $y\in W_S$，则 $z_n=x_c(y\cap V_{\lambda_{n-1}}^P)$。因 $J_c,J_{c+1}$ 固定 $W,\lambda_n$，有 $J_c(z_n)=J_{c+1}(z_n)$。由 (1)，$J_c$ 逐点固定这列的各项。沿 $\omega$ 取并即得 $J_c(z)=z$。

为避免各次重编号会把 $W_S$ 送到不同底集，直接在 $I_c[X]$ 中拼接。每个 $z_n\in I_c[X]$，由秩界及 $I_c(\kappa_{c+n})=\lambda_n$ 知其原像是 $V_{\kappa_{c+n}}$ 的子集。令

$$
                   y_0=\{t\in V_\lambda:I_c(t)\in z\}.
$$

则 $y_0\in X$，且 $y_0\cap V_{\kappa_{c+n}}$ 正是 $z_n$ 的原像。所以 $I_c(y_0)=z$。反向由 $I_c[X]\subseteq X_*\subseteq W_S$ 和 (1) 的直接方向，得 (2)。

最后若 $z\in W_S\cap M_A$，由 [迭代 11](../iterations/11-equalizers.md) 得在所有充分晚的 $c\notin A$ 有 $J_c(z)=J_{c+1}(z)$。由 [迭代 46 式 (5)](../iterations/46-pullback-bases.md) 得在每个充分晚的 $c\in S$ 有 $z\in x_c^+[W_S]$。取一个同时满足两条的 $c$，即由 (2) 得 $z\in X_*$，从而 (3) 成立。

第 2 节中线性可排的条件不可在证明中略去。特别，虽有 $X_*$ 到任意给定的 $L_\beta(X_*)$（适当的 $\beta<\Theta$）的满射，不能从此直接把 (1) 的证明用于全体 $H_*$ 成员。
