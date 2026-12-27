# 交换推前等价于有限根图上的不变量

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [94](94-one-factor-equivalence.md) 的问题中，有限次 Fubini 积允许任意目标集合。这里给出一个不再量化超滤子推前和任意目标的等价问题。只需考察 [迭代 24](../iterations/24-ternary-projection.md) 给出的三元运算，同时允许一整列共用两端。

用 $G=P[k]$ 的种子测度 $Q$，写 $q=\widehat k$，$a=k|W$，$k_1=k\cdot k$，$Q_1=q(Q)$。$Z$ 是 [14](14-prikry-commutation.md) 的低图大集，在其上要求 $z\cdot z=a$，写 $z\cdot y=z^+(y)$。合法有限列使用该稿的 $\prec$。可把条件 $\operatorname{crit}z<\operatorname{crit}y,\ z\in\operatorname{ran}y^+$ 同时加进 $z\prec y$。对每个固定 $z$ 它们都是 $Q$ 大要求，代入种子即见。

## 1　同一组的左右两端

固定 $m\ge1$。对 $\vec y\in X_*^m$ 定义

$$
      L(z,\vec y,w)=\big((w^+)^{-1}(z^+(y_j)):j<m\big).          \tag{1}
$$

无法定义时补一个固定值，以下只用定义成功的情形。对每个 $B\subseteq X_*^m$ 属于 $G$，都有

$$
 (Qz)(Q^m\vec y)(Qw)\quad L(z,\vec y,w)\in B
                        \quad\Longleftrightarrow\quad B\in Q^m.  \tag{2}
$$

确实先用末变量 $w$ 的种子 $a$，对固定的 $z,\vec y$ 有

$$
       q(L)(k(z),k(\vec y),a)=z^+\circ\vec y
$$

且逆算成功，因为 $a^+=k|X_*$。这里及下文 $z^+\circ\vec y$ 表示逐项作用。左边遂化为

$$
                   (Qz)(Q^m\vec y)\quad z^+\circ\vec y\in k(B).
$$

再用首变量 $z$ 的种子，得到 $(Q_1^m\vec y)\ k(\vec y)\in k(k(B))$，即 $k(B)\in Q_1^m$。因此 (2) 成立。两次代入之间有一个标记为 $Q^m$ 的有序积，没有交换量词。

## 2　交换的等式判据

设 $f:X_*^m\to T$ 在 $P$，其中 $T=\operatorname{ran}f$。写 $U=f_*Q^m$。有

$$
 \boxed{\quad
 Q\text{ 与 }U\text{ 交换}
 \ \Longleftrightarrow\
 (Qz)(Q^m\vec y)(Qw)\quad
                  f(L(z,\vec y,w))=f(\vec y).
       \quad}                                                     \tag{3}
$$

任意在 $G$ 给出的推前，可以先按 [59 §3](59-commuting-quotients.md) 正规化为这样的 $f$。右端只涉及函数值相等的等价关系，正规化不改变这个检验。

令 $e=k|T$，由满射 $f$ 及 $k(f),a$ 在 $P$ 中作成 $e$。同一公式给 $q(e)=k_1|k(T)$，因为 $q(a)=k_1|W$ 且 $k(k(f))=k_1(k(f))$。按第 1 节次序代入，(3) 右端依次化为

$$
 \begin{aligned}
   &(Qz)(Q^m\vec y)\quad
                 k(f)(z^+\circ\vec y)=e(f(\vec y)),\\
   &(Q_1^m\vec y)\quad
          k\big(k(f)(\vec y)\big)=k_1\big(k(f)(\vec y)\big).
 \end{aligned}
$$

第二行左式是 $k(k(f))(k(\vec y))$。由 [迭代 17 §1](../iterations/17-ordinal-root-test.md) 的等化子，第二行就是

$$
                (Q_1^m\vec y)\quad k(f)(\vec y)\in k[T].
$$

换言之 $k[T]\in q(U)$，这和交换等价，见 14 §2。此处不要求 $U\in P$，亦未用 95 的下降定理。

## 3　只剩一个连通问题

取任意 $D\in Q$。在 $X_*^m$ 上画无向图，边为

$$
            \vec y\quad\text{与}\quad L(z,\vec y,w),               \tag{4}
$$

其中 $(z,\vec y,w)$ 是全部落在 $D$ 内的合法元组，且逆算成功。记这张图的有限路径连通关系为 $E_{m,D}$，允许长度零。因为 $D,\prec$ 都是低集合，图和等价类映射都可在 $P$ 中定义。这里没有对图中的顶点选任何代表。若要求 (4) 右端也为落在 $D$ 的合法元组，以下等价同样成立，理由是 (2) 保证这一要求在积下几乎处处满足。

则 94 的 $\mathsf C$ 等价于

$$
      (\forall m\ge1)(\forall D\in Q)\quad
          \text{某个 } E_{m,D}\text{ 类属于 }Q^m.                \tag{5}
$$

若 $\mathsf C$ 成立，取 $f(\vec y)=[\vec y]_{E_{m,D}}$。按定义它满足 (3) 右端，故推前为主，得 (5)。反之若有一个交换非主推前，把 (3) 用于其正规化。用 14 §3 的对角同质化，取 $D\in Q$，使 (3) 的等式在全部这样的合法元组上成立。故 $f$ 在每条边上相等，进而在每个连通分量上常值，没有分量能属于 $Q^m$。

按 [71 式 (1)](71-shifted-measures.md)，对给定 $m,D$，(5) 中这一项也等价于：对所有充分晚的 $i$，

$$
     (x_i,\ldots,x_{i+m-1})\ E_{m,D}\
                      (x_{i+m},\ldots,x_{i+2m-1}).                \tag{6}
$$

只须把该式视为 $2m$ 个位置上的旧关系。若它在有序积下为真，取一个第一元组使右侧诸元组形成积大集，得到 (5)。相反若有一个积大连通分量，两个元组都落在其中是积大条件。实际上只要在 $D,E_{m,D}$ 已出现的阶段之后，有一对严格分离的实际元组相连，就够判定本项。

## 4　若每次都连通，路径长度有一个统一上界

固定 $m$，假设 (5) 对这个 $m$ 和每个 $D\in Q$ 成立。两组有序积随机元组之间的最短路径长度几乎处处有限，由可数完备性，几乎处处等于某个固定自然数 $n(D)$。有

$$
                   D'\subseteq D\ \Longrightarrow\ n(D')\ge n(D).
$$

故这些数有上界。否则在 $G$ 中用可数选择取每个长度的见证，交仍属 $Q$，产生一个有限数大于等于全部自然数。因此能固定 $D_0$ 以及 $n$，使每个 $Q$ 大子集 $D\subseteq D_0$ 都有 $n(D)=n$。

还有 $n\ge2$。由 iterate 24 的临界点计算及同质化，可先缩小 $D_0$，保证每条合格边中新端各项的临界点都大于 $w$ 的临界点。并且可以保证

$$
                  y_0\notin L(z,\vec y,w)_0^+[X_*].              \tag{7}
$$

这里给出验证。在三次积的标准种子上，用 [主 32 §2–4](../main/32-linear-support.md) 的有限项，旧点是 $E_1^3$，新点是 $W_{\{0,1,2\}}^3$，共同应用平方是 $K=J_3$。本次若以 $Q$ 为起点，则这些式中的 $J$ 全部改用 $k$。缩写两点为 $y,v$。若 $y\in v^+[X_*]$，则 $v\cdot y=K\cdot y$。但在主 32 的线性模型中

$$
        n_v(P_y)=(n_0+n_1-n_2)(P_1)=2,\qquad
   P_{v\cdot y}-P_{K\cdot y}
             =(P_K-P_v)(1+n_v(P_y))\ne0.
$$

按该稿所用的 Laver 自由性，两纯项不等。这给三次积下几乎处处的 (7)，插入中间其余坐标后仍成立。再作一次同质化。

因此两个充分晚且严格分离的实际元组不能相同，也不能由某一条边连接，因为由临界点必是较早元组作左端，而其首项属于较晚元组首项的正值域，与 (7) 不合。这排除了 $n=0,1$。目前保留的未决问题是 (5) 的真值。
