# 114　给任意二进串配根，给保色的严格递增函数配初等图

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[113](113-perfect-roots.zh-CN.md)的加强，仍只需同一对 $p,q$。下方的无限复合全部取在

$$
\theta=\sup_i h_i
$$

以下。$p_i=p^i\cdot p$，$P_i=q\cdot p_i$，$Q=q\cdot q$。以下把图及 $q,Q$ 都默认限制到 $V_\theta$。第 113 篇里一律从 $P_1$ 开始，这里从 $P_0$ 开始，把串的下标从零算起。

## 1　结论

对每个二进串 $X:\omega\to 2$ 有一张非平凡初等自图 $r_X:V_\theta\to V_\theta$，且

$$
r_X\cdot r_X=Q,\qquad r_X\cdot Q=Q\cdot Q,\qquad
r_X(\eta_i)>\eta_i\ \Longleftrightarrow\ X(i)=1 .
$$

其中 $\eta_i\in[h_i,h_{i+1})$ 是第 113 篇的标志。因此每一位独立，两次移动之间不必间隔空位。

对每个严格递增的 $\phi:\omega\to\omega$ 和每组 $X,Y$ 满足 $Y\circ\phi=X$，有一张初等自图 $G_\phi^{X,Y}:V_\theta\to V_\theta$，满足

$$
\begin{aligned}
G_\phi^{X,Y}(h_i)&=h_{\phi(i)},&
G_\phi^{X,Y}(\eta_i)&=\eta_{\phi(i)},\\
G_\phi^{X,Y}\cdot Q&=Q,&
G_\phi^{X,Y}\cdot r_X&=r_Y .
\end{aligned}
$$

非恒等时临界点恰是 $h_m$，$m$ 为 $\phi$ 移动的最小下标。恒等箭头给恒等图，合成严格满足

$$
G_\psi^{Y,Z}\circ G_\phi^{X,Y}=G_{\psi\circ\phi}^{X,Z}.
$$

特别地，$X=Y$ 时每个自保色的递增注入都产生一张保同一根的图。对一般箭头不能略去源串和目标串，只用 $\phi$ 来决定作用。

## 2　有限串的复合约定

把 $G_i^0=p_i,\ G_i^1=P_i$ 暂作两个生成元的简写。对 $i\le j$ 有

$$
p_i\cdot G_j^a=G_{j+1}^a,\qquad P_i\cdot P_j=P_{j+1},\qquad
G_i^a\cdot Q=Q .
\tag{1}
$$

第一式由 $p_i\cdot p_j=p_{j+1}$ 和 $p_i\cdot q=q$，第二式由把第一式中 $p_i\cdot p_j=p_{j+1}$ 沿 $q$ 应用。这些都只用左分配和尾项恒等式。没有用 $P_i\cdot p_j=p_{j+1}$。

定义 $z(\sigma)$ 为二进串有限字 $\sigma$ 中 0 的数目，递归取

$$
u_\varnothing=\mathrm{id},\qquad
u_{\sigma0}=u_\sigma,\qquad
u_{\sigma1}=u_\sigma\circ P_{z(\sigma)}.
$$

设 $n=|\sigma|,\ d=z(\sigma)$。$u_\sigma$ 的每个因子均为 $P_i$ 且 $i\le d$。对每个 $j\ge d$，

$$
u_\sigma(h_j)=h_{j+n-d},\quad
u_\sigma(\eta_j)=\eta_{j+n-d},\quad
u_\sigma\cdot P_j=P_{j+n-d}.
\tag{2}
$$

前两式按第 113 篇的移位计算，第三式按 (1)。取 $r_\sigma=u_\sigma\cdot q$。它固定 $h_n,\eta_n$，平方为 $Q$。$r_{\sigma1}$ 等于 $u_\sigma\cdot(P_d\cdot q)$，在 $V_{h_n}$ 以下与 $r_\sigma$ 一样而移动 $\eta_n$。$r_{\sigma0}$ 则不移动 $\eta_n$。两子节点都固定 $h_{n+1}$，更深的节点已不能改变 $\eta_n$ 的像。

沿 $X$ 把 $r_{X\restriction n}\restriction V_{h_n}$ 取并。和第 113 篇一样，由有限段稳定得到初等自图 $r_X$，满足所述应用等式和位标志。这里当 $X$ 全为 1 时，有限复合是 $P_0^n$，没有要求这些复合自身在 $V_\theta$ 上逐点稳定。

## 3　插入一位

记 $I_{i,b}X$ 为在第 $i$ 位插入 $b$ 的串。令 $\sigma=X\restriction i,\ d=z(\sigma)$。定义

$$
S^b_{X,i}=u_\sigma\cdot G_d^b.
\tag{3}
$$

对 $b=1$，(2) 给出 $S^1_{X,i}=P_i$。对 $b=0$，一般要保留前缀依赖。该图的临界点为 $h_i$，固定 $h_j,\eta_j$ 对 $j<i$，将 $h_j,\eta_j$ 各向右移一位对 $j\ge i$，并保持 $Q$。这分别由 (1)、(2) 和临界点搬运给出。

证明

$$
S^b_{X,i}\cdot r_X=r_{I_{i,b}X}.
\tag{4}
$$

先在有限字 $\sigma\tau$ 上计算。$u_{\sigma\tau}=u_\sigma\circ v$，其中 $v$ 是把 $\tau$ 的递归从初始零计数 $d$ 而非零开始所得的复合。其全部因子下标至少为 $d$。插入 1 的情形由

$$
(u_\sigma\cdot P_d)\cdot\big(u_\sigma\cdot(v\cdot q)\big)
  =u_\sigma\cdot\big((P_d\circ v)\cdot q\big)
$$

给出。插入 0 时把 $P_d$ 换作 $p_d$，由 (1) 作用于 $v$ 把每个下标加一，且 $p_d$ 保持 $q$，这正是零计数加一后的递归。取并得 (4)。

## 4　两次插入的次序

若 $i\le j$，则

$$
S^b_{X,i}\cdot S^a_{X,j}=S^a_{I_{i,b}X,j+1}.
\tag{5}
$$

按上节将 $X\restriction j$ 分为长 $i$ 的 $\sigma$ 和其余的 $\tau$。在上节的等式中把最末的 $q$ 换成 $G_e^a$，其中 $e=z(X\restriction j)$。插入 0 时 $p_d\cdot G_e^a=G_{e+1}^a$，插入 1 时 $e$ 不变，得到 (5)。

由应用与复合的恒等式 $s\circ t=(s\cdot t)\circ s$，有

$$
S^b_{I_{j,a}X,i}\circ S^a_{X,j}
=S^a_{I_{i,b}X,j+1}\circ S^b_{X,i}.
$$

左边第一因子的下标是 $i\le j$，其前缀计算仍与 $X$ 的相同。故有限多个插入可按最终位置由小到大作规范排序，交换相邻逆序不会改变图，且相同的有序插入产生同一张图。

## 5　无穷次插入不需要选择

给定 $\phi,X,Y$，按从小到大的顺序在 $\omega\setminus\operatorname{rng}\phi$ 的各位置 $j$ 插入颜色 $Y(j)$，每一次用当时的串按 (3) 计算新图，按普通复合把新图加在最外面。每步都保持 $Q$，按 (4) 搬运根。

处理完成 $\phi(i)$ 以前的全部空位后，$h_i$ 已经送到 $h_{\phi(i)}$。以后各步的临界点都严格超过 $h_{\phi(i)}$。因此连同 $V_{h_i}$ 上的全部值和 $\eta_i$ 的像都不再变化。逐点取这些最终值定义 $G_\phi^{X,Y}$，即得初等性和规定的标志移动。每项应用等式也可逐个检查任意低限制，因相应图像的秩最终稳定，且最终串的一切有限前缀都稳定。首次遗漏的位置 $m$ 的那一步第一次把 $h_m$ 向上移动，所以临界点断言也成立。

最后对两个箭头和任意 $i$，只须保留第一次插入至 $\phi(i)$ 以前、第二次插入至 $\psi(\phi(i))$ 以前的有限多步，把它们按第四节规范排序。在 $\psi(\phi(i))$ 以下正好是复合箭头的所有空位，颜色取自 $Z$。因此在 $V_{h_i}$ 上的作用相同。取遍 $i$ 即得复合公式。

这个构造在一个真实的奇异高度给出全部彩色注入。它不自动给出改变无穷多个位置后在 $V_{\theta+1}$ 上的初等性，更未给出从一个封闭高度出发的同类族。
