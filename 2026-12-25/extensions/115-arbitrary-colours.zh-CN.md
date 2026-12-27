# 115　可以精确指定无穷多个标志各自被应用尾列移动几次

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇同时加强并简化[114](114-coloured-injections.zh-CN.md)。所有结论只需保图的一对 $p,q$，见[主线 87](../main/87-separating-subsets.zh-CN.md)。取 $h=\operatorname{crit}(p)$ 在 $q$ 的临界列上方，且 $q(h)=h$，$p$ 在封闭高度 $\Lambda$ 上保持 $q$ 作为谓词。令

$$
h_i=p^i(h),\qquad \theta=\sup_{i<\omega}h_i,\qquad
Q_l=q^l\cdot q,\qquad L_a=q^a\cdot p .
$$

上标为普通复合，点为应用。由第 87 篇取 $\eta\in[h_0,h_1)$ 为 $q$ 首次移动标准测试序数之前的最后一项。置 $\eta_i=p^i(\eta)$。于是 $q$ 固定全部 $h_i,\eta_i$，每个 $L_a$ 临界点为 $h$，且

$$
L_a(h_i)=h_{i+1},\qquad L_a(\eta_i)=\eta_{i+1}.
$$

上述所有图固定 $\theta$，后面取极限所得的新图只在 $V_\theta$ 上使用。

## 1　一处标志的计算

有

$$
\boxed{\quad
a\le l\Longrightarrow L_a\cdot Q_l=Q_l,\qquad
a>l\Longrightarrow (L_a\cdot Q_l)(\eta)>\eta .
\quad}
\tag{1}
$$

第一式用 $Q_l=q^a\cdot Q_{l-a}$，$p$ 保持每个 $Q_j$。第二式先设 $l=0$。取

$$
A=\operatorname{Fix}(q)\cap h,\qquad D=\{X\subseteq h:\eta\in p(X)\}.
$$

第 87 篇证明了 $A\in D$ 而 $A\notin q(D)$。每个 $\xi\in A$ 有 $\xi=q(\xi)\in q(A)$，所以 $A\subseteq q(A)$。于是对 $a\ge1$，

$$
A\subseteq q^{a-1}(A),\qquad q^{a-1}(A)\notin q^a(D).
$$

因为 $q^a(D)=\{X\subseteq h:\eta\in L_a(X)\}$，可知 $\eta\notin L_a(A)$，这正说明 $L_a\cdot q$ 移动 $\eta$。对一般 $a>l$，把 $L_{a-l}\cdot q$ 的结论沿 $q^l$ 应用即可，因 $q^l(\eta)=\eta$。

## 2　任意运动次数

**定理。** 任给 $X:\omega\to\omega$，有 $V_\theta$ 的初等自图 $R^X$。令 $R_l^X=(R^X)^l\cdot R^X$，则

$$
\boxed{\qquad R_l^X(\eta_i)>\eta_i\quad\Longleftrightarrow\quad l<X(i).\qquad}
\tag{2}
$$

各个 $R^X$ 都在 $V_h$ 上与 $q$ 一致。若 $\sup_i X(i)\le n<\omega$，从第 $n$ 个应用尾起整张图都与 $Q_l$ 相同。即使 $X$ 无界，在任意给定的 $\gamma<\theta$ 上仍从某一有限项起与 $Q_l\restriction V_\gamma$ 完全相同。

**证明。** 对有限字 $\sigma$ 记

$$
U_\sigma=L_{\sigma(0)}\circ\cdots\circ L_{\sigma(n-1)},\qquad n=|\sigma|.
$$

空字取恒等，$U_\sigma(h_j)=h_{j+n}$，$U_\sigma(\eta_j)=\eta_{j+n}$。对每个 $l$，$U_\sigma\cdot Q_l$ 固定 $h_n$。添加一位 $a$ 后，所得

$$
U_{\sigma a}\cdot Q_l=U_\sigma\cdot(L_a\cdot Q_l)
$$

在 $V_{h_n}$ 上不变，因为 $L_a$ 临界点为 $h$，$Q_l(h)=h$。它在 $\eta_n$ 的作用按 (1) 恰是当且仅当 $a>l$ 才有移动。再添加更多位，$\eta_n<h_{n+1}$ 上的作用已不再改变。

于是定义

$$
R_l^X=\bigcup_{n<\omega}(U_{X\restriction n}\cdot Q_l)\restriction V_{h_n}.
$$

每个有限参数列的像最终稳定，而每个有限阶段都是 $V_\theta$ 的初等自图，所以并图初等。由相同的理由，在任意低截段上，应用等式可用足够长的一份有限近似验证。具体要先让截段图本身的秩也落在稳定范围内，因像有界这可以做到。故

$$
R_0^X\cdot R_l^X=R_{l+1}^X
$$

由 $q\cdot Q_l=Q_{l+1}$ 得到。取 $R^X=R_0^X$，以上构造确实给出它的应用尾列，且有 (2)。关于共同尾列的两条结论立刻由 (1) 得出。

注意若 $X$ 无界，位标志可以逐个被保护，却不存在一个共同的有限尾项使先前所有位同时不动。这与每个单独序数最终固定相容。

## 3　同时表示所有保色注入

若 $\phi:\omega\to\omega$ 严格递增且 $Y\circ\phi=X$，则存在初等自图 $G_\phi^{X,Y}:V_\theta\to V_\theta$ 使

$$
G_\phi^{X,Y}(h_i)=h_{\phi(i)},\qquad
G_\phi^{X,Y}(\eta_i)=\eta_{\phi(i)},\qquad
G_\phi^{X,Y}\cdot R_l^X=R_l^Y\qquad(l<\omega).
$$

恒等箭头取恒等图。若 $\phi$ 非恒等，设 $m$ 为最小的移动下标，则临界点为 $h_m$。而且整个选取满足

$$
G_\psi^{Y,Z}\circ G_\phi^{X,Y}=G_{\psi\circ\phi}^{X,Z}.
$$

证明相当短。向 $X$ 的第 $i$ 位插入 $a$，用

$$
S^a_{X,i}=U_{X\restriction i}\cdot L_a .
$$

记所得串为 $I_{i,a}X$。图 $S^a_{X,i}$ 临界点为 $h_i$，把第 $j\ge i$ 个标志各向右移一位，固定先前诸位。由 $(u\cdot v)\circ u=u\circ v$，把前缀 $u$ 提到外面，在有限段上立即验证

$$
\begin{aligned}
S^a_{X,i}\cdot R_l^X&=R_l^{I_{i,a}X},\\
S^a_{X,i}\cdot S^b_{X,j}&=S^b_{I_{i,a}X,j+1}\qquad(i\le j).
\end{aligned}
$$

再由应用与复合公式，可交换两步逆序插入而不改变普通复合。按从左到右的顺序在 $\phi$ 漏掉的每个位置加上 $Y$ 规定的颜色，逐次把新图复合在外面。对每个 $i$，处理完 $\phi(i)$ 以前的空位后，$V_{h_i}$ 上的像不再改变。取逐点最终值即给出所需的图。对复合公式，在 $\psi(\phi(i))$ 前只须把两次的有限多个插入按最终位置重新排序，即得复合前后在 $V_{h_i}$ 上相同。这也可对照[114 第四、五节](114-coloured-injections.zh-CN.md)。

## 4　范围

给定高度界 $n$ 时，颜色 $0,\ldots,n$ 已给同一个第 $n$ 尾项的全部这些根。第一节至第三节甚至给出从可数着色及其保色注入到同一秩段内自图的整个作用。取 $n=1$ 就有二色版，$Q_1$ 为所有根的共同平方。

这里是从一对已经假设的高处图推出的下界结构，未证明该对图一致，也没有主张所有新图都能在 $\theta$ 以上继续提升。
