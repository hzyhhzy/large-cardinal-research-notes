# 两个种子的求值闭包在高部完全分离

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延续 [131](131-high-seed-separation.md)。取 $u=\mu$ 或 $u=\eta_*$，记

$$
       C_u=\{j_\infty(f)(u):f\in H,\ f:\mu\to\mu\}.
$$

由常值函数，$\mu\subseteq C_u$，由恒等函数，$u\in C_u$。则

$$
           \sup C_\mu\ \le\ \min(C_{\eta_*}\setminus\mu),
                       \qquad C_\mu\cap C_{\eta_*}=\mu .          \tag{1}
$$

这是 131 式 (5) 对一整个函数族的加强。

## 1. 被下一次移位固定

取 $f,g:\mu\to\mu$ 属 $H$，令 $j_\infty(g)(\eta_*)\ge\mu$。给充分大的 $m$，设 $j=m-1$，则 $E_j,E_m,E_{m+1}$ 都固定 $f,g$，且

$$
                   q_{m+1}(g(\eta_{m+1}))=j_\infty(g)(\eta_*)\ge\mu ,
$$

从而 $g(\eta_{m+1})\ge\beta_{m+1}$。另一方面 $E_j(\zeta_m)<\beta_{m+1}$ 按 131 式 (4)。因此

$$
                   E_j(f(\zeta_m))=f(E_j(\zeta_m))
$$

被 $E_{m+1}$ 固定。$E_{m+1}$ 在 $\mu$ 以下的不动点恰为 $\beta_{m+1}$ 以下各点，因为它把 $\beta_{m+1}$ 送到 $\eta_{m+1}$，继而移位整条共尾列。故

$$
          E_j(f(\zeta_m))<\beta_{m+1}\le g(\eta_{m+1})=E_j(g(\eta_m)).
$$

反读并用 $q_m$ 得 $j_\infty(f)(\mu)<j_\infty(g)(\eta_*)$。最后 $C_\mu$ 没有最大元，因为 $H$ 函数可逐点取后继，得 (1)。

## 2. 一对坐标的联合判据

对每个 $A\in H$，$A\subseteq\mu^2$，有

$$
 \begin{aligned}
       (\mu,\eta_*)\in j_\infty(A)
         &\iff (\forall^\infty m)(\forall n\ge m)\
                              (\zeta_m,\eta_n)\in A\\
         &\iff (\exists^\infty m)\
                       \{y<\mu:(\zeta_m,y)\in A\}\in W_{\eta_*}.   \tag{2}
 \end{aligned}
$$

给 $m$ 充分大使 $E_j$（$j=m-1$）及所有更晚的移位都固定 $A$。把 $(\zeta_m,\eta_m)$ 用 $E_j$ 送到 $(E_j\zeta_m,\eta_{m+1})$。再用 $E_{m+1}$ 迭代任意有限多次，则第一项不变，第二项可改为任意 $\eta_{n+1}$，$n\ge m$。这恰是原来 $(\zeta_m,\eta_n)$ 在 $E_j$ 下的像。因此 $(\zeta_m,\eta_m)\in A$ 当且仅当每一个这样的 $(\zeta_m,\eta_n)\in A$，并且只有全真或全假。用 $q_m$ 和最终值公式即可。

同一证明允许把第一项换成任意有限个 $\zeta_i$（$j<i\le m$），把第二项换成任意严格递增的有限个 $\eta_n$（$n\ge m$）。选择固定的充分大的 $j<m$，用第 1 节中的界控制每个第一段参数的 $E_j$ 像在 $\beta_{m+1}$ 以下，然后对第二段应用 130 第 3 节。这里只要求 $j$ 之后所有移位都固定被测试的关系。

式 (2) 左侧也可用最终的 $\zeta_m$ 对 $W_{\eta_*}$ 的截面判定集取尾值来算。这个截面判定集先在 $\mathcal L_0$ 中，未证属于 $H$，因此暂不把右端写成两个 $\mathcal B$ 上超滤子的通常 Fubini 积。
