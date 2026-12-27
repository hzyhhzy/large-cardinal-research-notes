# 61　第一幂集的固定扩张由单张图给出

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[60](60-bounded-markers-and-countable-requirements.zh-CN.md) 的所有结论都可以去掉其中的向外图 k。秩结论仍使用 [56 第四节](56-decreasing-real-supports-and-regular-gaps.zh-CN.md) 的 $R(d)$。以下先把完全不依赖 $R(d)$ 的事实分开。

## 一　临界列上的唯一扩张

设 $\Lambda$ 封闭，$j:V_\Lambda\prec V_\Lambda$ 的临界点为 d。置

$$
   d_n=j^n(d),\qquad \delta=\sup_{n<\omega}d_n<\Lambda,\qquad
   P(Y)=\bigcup_{n<\omega} j^n(Y)\quad (Y\subseteq V_d).
$$

这里的迭代都是对一个集合逐次施 j。$\delta$ 是 j 固定点。由于 $Y\subseteq j(Y)$，各项递增。对 $n\le m$ 由
$j^{m-n}(Y)\cap V_d=Y$ 沿 $j^n$ 搬运，有

$$
                    j^m(Y)\cap V_{d_n}=j^n(Y).
$$

所以

$$
             P(Y)\cap V_{d_n}=j^n(Y),\qquad j(P(Y))=P(Y).
\tag{1}
$$

后式来自 j 把整个可数列送去尾列。若 $A\subseteq V_\delta$ 被 j 固定，则
$A\cap V_{d_n}=j^n(A\cap V_d)$，故 $A=P(A\cap V_d)$。因而 P 给出 $V_{d+1}$ 与 $V_{\delta+1}$ 中 j 的不动元之间的双射。

还有

$$
               (V_d,\in,Y)\prec(V_\delta,\in,P(Y)).
\tag{2}
$$

取 $j_n=j^n(j|V_{\delta+\omega})$，则 $\operatorname{crit}j_n=d_n$，
$j_n(d_n)=d_{n+1}$，$j_n(j^n(Y))=j^{n+1}(Y)$。由 $j_n$ 搬运关于第 n 个展开秩段的满足关系，逐点固定其中的个体参数，得到相邻两段之间的初等包含。再取初等链之并。证明对任意有限个已给谓词一起成立。

不应把 P 视作 $V_{d+1}\prec V_{\delta+1}$ 的初等图。譬如 $P(d)=\delta$，后者的可数共尾列在 $V_{\delta+1}$ 中，d 的正则性则由临界点给出。(2) 的量词只跑遍低一层的个体。

## 二　有界参数回读

现在假设 d 封闭且 $R(d)$。在 60 中取 $b=\delta$，$\chi=\delta+\omega$，将全部 $k(Y)$ 换成 $P(Y)$。这里无须 b 封闭。选取同一列 $\eta_n$ 越过 $V_\chi$ 中所有参数和较早标记的失败高度，使用 $\Lambda$ 的封闭和 j 的固定点无界。记

$$
   z_n=(z,\langle\eta_i:i<n\rangle),\qquad
   \mathcal M_a(z)=\bigcap_n\mathcal R_a(z_n),\qquad
   Q_z(a,n)=\mathcal R_a(z_n)\quad(a<d),
$$

其中 $\mathcal R$ 为 [59](59-fixed-parameter-actual-rank-splitting.zh-CN.md) 的任意高自图的首项测度族，$Q_z$ 编成 $V_d$ 的子集。当 $j(z)=z$ 且 $z\in V_\chi$ 时，令

$$
 z'=(z,P(Q_z)),\qquad D_z=\bigcap_n j(Q_z)(d,n),\qquad
 m(z)=\min\{\rho_d(B):B\in\mathcal M_d(z)\}.
$$

则

$$
 \begin{gathered}
       U_j\in\mathcal M_d(z')\subseteq D_z\subseteq\mathcal M_d(z),
       \qquad m(z)<m(z')<\rho_d(U_j),\\
       \{a<d:\mathcal M_a(z')\subsetneq\mathcal M_a(z)\}\in U_j,\\
       \sup_{Y\subseteq V_d}m(P(Y))=\rho_d(U_j).
 \end{gathered}
\tag{3}
$$

并且 60 式 (4) 对每个 $W\in\mathcal M_d(z')$ 和 $X\in W$ 原样成立。

确实，若 F 临界点 d 且固定 $P(Q_z)$，则

$$
        F(Q_z)=P(Q_z)\cap V_{F(d)},\qquad
        j(Q_z)=P(Q_z)\cap V_{j(d)}.
$$

由两处首跳的封闭，d 处整行相同。若 $f:d\to d$ 的图为 Y，F 固定 $P(Y)$，就有 $F(f)(d)=j(f)(d)$。这正是 60 第二、三、五节对 k 的全部要求。第四节合并标签可由 (1) 在每一段取截面，或用下节的通法。

## 三　可以一并指定多少个不动元

有一个稍广的合并方法。给定 $I\subseteq V_d$，以及 $V_\Lambda$ 内的函数 $i\mapsto z_i$，各个 $z_i$ 被 j 固定，秩不限于 $\delta$。把这个函数的图记为 G，则 $G\subseteq j(G)$。于是

$$
                          G^*=\bigcup_n j^n(G)
$$

是 j 固定的函数，延长 G，且属于 $V_\Lambda$。任何临界点 d、固定 $G^*$ 的足够高的图 F，都对全部 $i\in I$ 有 $F(z_i)=z_i$。在第一节的特殊情形 $z_i=P(Y_i)$ 时，只需把 $i,Y_i$ 的带标关系编为 $Y\subseteq V_d$，用 $P(Y)$ 即可。各截面等式由 (1) 逐段检验。

以下给出同一条长秩列，整个构造不选取一列满射。令 $\vartheta=\Theta(V_d)$ 是从 $V_d$ 的子集部分满射能达到的序数的上确界。对每个 $\alpha<\vartheta$、每个满射 $h:I\to\alpha$，$I\subseteq V_d$，递归作 $Y^h_\xi\subseteq V_d$，$\xi\le\alpha$。在第 $\xi$ 步令 $Y^h_\xi$ 编码所有 $i\in I$ 且 $h(i)<\xi$ 处的两项

$$
         Y^h_{h(i)},\qquad Q_{P(Y^h_{h(i)})}.
$$

以空表开始。编码取带有有效下标的有标关系。固定 $P(Y^h_\xi)$ 的临界点 d 的图便固定各较早步骤的参数及其第二节的新增参数，故

$$
     m(P(Y^h_\beta))<m(P(Y^h_\xi))\quad(\beta<\xi\le\alpha).
$$

令

$$
          r_\alpha=\min_{h:I\twoheadrightarrow\alpha,\ I\subseteq V_d}
                                       m(P(Y^h_\alpha)).
$$

取达到 $r_\alpha$ 的任一 h，并将 h 限制到 $h^{-1}[\beta]$。用限制后的表重做时，到 $\beta$ 为止包括该步的编码都不变。由此

$$
       \beta<\alpha<\vartheta\quad\Longrightarrow\quad
                       r_\beta<r_\alpha<\rho_d(U_j).
\tag{4}
$$

这样可以在同一个 $\delta+1$ 秩段内，按任意给定的部分满射构造保留先前要求的参数列，取各长度最小值则得到同时长为 $\vartheta$ 的秩列。后者未断言存在与其逐项相配的参数选择列。

低临界点 $a<d$ 仍只能保证逐点固定 $V_a$ 内的标签。故 (3) 中一次回读所见的严格包含，沿任意长的合并并无处处不复用的保证。取 $\chi$ 为可数共尾的 $\delta+\omega$ 也没有一次合并任意多任意秩参数，(4) 的每步编码都重新落在 $V_{\delta+1}$ 内。
