# 共尾度集合的分层和相对构造模型上的因子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [127](127-cofinality-test.md)、[128](128-high-continuity.md)。对 $j<\omega$ 置

$$
       S_j=d_j^{-1}[S],\qquad
       S=\{\alpha<\Theta:\operatorname{cf}^M\alpha\le\lambda\},
                    \qquad S_\infty=S .
$$

本稿中 $S_j$ 是共尾度集合，不是稀疏基底。

## 1. 逆像运算等于取较小下标

对所有 $j<\omega,\ m\le\omega$，有

$$
       S_0\supsetneq S_1\supsetneq\cdots,\qquad
          \bigcap_j S_j=S,\qquad d_j^{-1}[S_m]=S_{\min(j,m)} .
                                                                  \tag{1}
$$

对 $\alpha$ 记 $\rho=\operatorname{cf}^M\alpha$。由 127，

$$
               \alpha\in S_j
                  \iff\rho\le\lambda\ \text{或}\ J_j(\rho)>\rho.
$$

因为 $J_j$ 固定任一序数会使 $J_{j+1}$ 也固定它，且任一序数终被充分晚的移位固定，所以有包含和交的公式。严格性可取 $\eta_j=e_{\kappa_j}$，由 121 得 $J_j$ 移动它而 $J_{j+1}$ 固定它。

若 $\alpha\in S_j$，则 $d_j(\alpha)\in S\subseteq S_m$。若 $\alpha\notin S_j$，由 128，$\operatorname{cf}^M(d_j(\alpha))=\rho$，从而 $d_j(\alpha)\in S_m$ 恰当 $\alpha\in S_m$。因此所求逆像是 $S_j\cup S_m$，即 (1)。尤其 $d_j$ 不断取 $S$ 的逆像在第一步就保持常值。

## 2. 一层的差已足以恢复见证

令 $C_j=S_j\setminus S_{j+1}$。则

$$
                         N_j=L(X,C_j).                           \tag{2}
$$

首先 $C_j\in N_j$。用 $M$ 中严格递增枚举大于 $\lambda$ 的正则的表 $R$，只取前 $\Theta$ 项。这段存在且值均小于 $\Theta$，由 $\Theta$ 正则且是正则基数的极限。于是

$$
          R(\xi)\in C_j\iff
             J_{j+1}(\xi)=\xi\ \text{且}\ J_j(\xi)>\xi .
$$

这样的 $\xi<\Theta$ 共尾。给定任意下界，在其上取 $J_{j+1}$ 的一个不动点 $\sigma<\Theta$，则 $\sigma+\kappa_j$ 被 $J_{j+1}$ 固定，被 $J_j$ 移动。上述选点可在外部作，或在 $N_j$ 直接由序数图计算。

故从 $X,C_j$ 取得 $J_{j+1}$ 的一组共尾不动点。依 [主 01](../main/01-escape-and-stationarity.md) 的 good level 恢复，配合低码即有 $J_{j+1}|\Theta$，于是得到 $S_{j+1}$ 以及 $S_j=C_j\cup S_{j+1}$。由 127 的移位版本得 (2)。这里对给定下界的共尾不动点也可由 [14](14-shifted-nonreflection.md) 的固定点公式获得。

## 3. 去掉整套 $X$ 后的初等性

对任一 $z\in X$ 写

$$
                H_j^z=L(V_\lambda,z,S_j),\qquad
                H_\infty^z=L(V_\lambda,z,S).
$$

把所写集合及其传递闭包放入底集。存在初等映射

$$
            h_j:H_j^z\longrightarrow H_\infty^z,\qquad
                h_j(S_j)=S,\quad h_j(z)=z ,
                       \quad h_j|V_\lambda=\mathrm{id}.           \tag{3}
$$

其序数作用为 $d_j$，临界点 $\gamma_j$，且 $h_j(\gamma_j)=\beta_\infty$。

事实上扩张首次极限 $\widehat I_j:N_j\to G$ 把 $S_j$ 送到 $S$，见 127 第 2 节。$l_j:M\to\mathcal L_j$ 也把 $S$ 送到 $S$。两者都把 $V_\lambda$ 送到 $Y$，在 $z$ 上相同。故两边相对构造的像都是同一类

$$
                         L(Y,I_j(z),S).
$$

由 [104 §3](104-common-constructible-actions.md) 及其移位版本，序数上 $I_j=l_j d_j$，这里可以用全序数。因而从这些底集、其成员和有限序数给出的定义在 $l_j$ 下有相应原像。得到 $h_j=l_j^{-1}\widehat I_j$ 在所写域上成立。对底集参数 $S_j$ 的单个元素，只需用序数作为参数。临界点及其像见 120、121。

特别 $H_j^z$ 不能有长度小于 $\gamma_j$ 的共尾于 $\gamma_j$ 的列。另一方面，(3) 并非 $N_j\to M$ 上的初等性，不能加上整套 $X$ 作为基底，因为 $\widehat I_j(X)=X_*$ 而 $l_j(X)=K[[0,j)]$。
