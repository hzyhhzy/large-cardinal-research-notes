# 60　相容超积列的有限条件

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下用 [28](28-bounded-sequences.md) 的 $W'$ 和 [52](52-stationary-ultraproduct-reflection.md) 的 $X=V_{d+1},K,H,\mathcal C,E,H_\gamma,\mathfrak M_\xi$。记 $\mathscr U_d$ 为所有 $d$ 完备超滤，$R$ 为 28 的秩表。把 [32](32-uniform-coding.md) 中的一张 $\Pi$ 取在 $T_d$ 内，取法见 [54](54-the-fork-at-the-exact-rank.md) 第二节。用图关系表示 $E,\Pi,R$。任给 $P\in\mathcal C$，记

$$
    \mathfrak H=(H,\in,P,E,\Pi,R,X,d),
    \qquad \mathfrak H_\gamma=\mathfrak H\restriction H_\gamma .
$$

本篇先说明什么是 $W'$ 内的合格有限列，再验证外部实例。下一篇证明在 $W'$ 内可永远保留平稳多的下一层选择。

## 一　各点的秩和投影

固定一项 $Y\in D$，在**定义**下列条件时只用 $Y$，不用 $D$。对有限列 $(C_0,\ldots,C_{m-1})\in\mathscr U_d^{<\omega}$ 令

$$
                 c_0=d,\qquad c_{j+1}=R(C_j)\quad(j<m).
$$

要求 $c_0,\ldots,c_m$ 是严格递增且小于 $K$ 的正则基数。对每个 $j<m$ 要求

$$
           [\mathrm{id}]_{C_j}=c_j,\qquad o(C_j)\ge c_{j+1}.
$$

这里 $[f]_C$ 记函数 $f:d\to d$ 的商序号，$o(C)$ 是全部这种商类的序型。若 $\beta<c_{j+1}$，置

$$
                    D_\beta^{\,j}=f_*C_j
                   \quad\text{其中}\quad [f]_{C_j}=\beta .
$$

这个超滤与代表无关。要求这些定义对所有共同下标相容，故可略去上标。特别地 $C_i=D_{c_i}^{\,j}$ 对每个 $i\le j$ 成立。对 $c_i\le\beta<c_{i+1}$ 再要求

$$
                     R(D_\beta)\ge c_{i+1}.
$$

若非空，第一项 $C_0$ 还要满足 [51 第二节](51-stationary-complete-levels.md) 的全部条件，包括 $Y\in C_0$、完整前驱集和对任意 $Z\in C_0$ 有 $r_Z(C_0)=c_1$。

## 二　两类结构的超积和转移

对每个 $j<m$，取任一 $g_j:d\to d$ 使 $[g_j]_{C_j}=d$。要求

$$
           \mathfrak N_j=\prod_{\xi<d}\mathfrak M_{g_j(\xi)}/C_j
              \ \cong\ (H_{c_{j+1}},\mathcal B_j,\in).
                                                               \tag{1}
$$

如 52，两类对象均取全部代表函数，要求逐公式完整的超积真值定理，集合部分传递坍缩，类按外延读作集合部分的子集。要求 $H_{c_{j+1}}$ 传递，序数高度为 $c_{j+1}$。这里的 $g_j$ 是必要的，不能直接把第一项的低处表原封不动地沿每个 $C_j$ 取超积。下文比较时，代表函数只需在相应超滤几乎处处给出合法值。

要求 $P,E,\Pi,R$ 的限制都在相应 $\mathcal B_j$ 中。对以这些类为标记的两类结构，要求所有两类公式及一切来自 $H_{c_{j+1}}$ 的有限集合参数，在 (1) 的右边和 $(H,\mathcal C,\in)$ 中真值相同。特别有

$$
                \mathfrak H_{c_{j+1}}\prec\mathfrak H .
$$

对 $i<j<m$，取 $[k_{ij}]_{C_j}=c_i$。要求

$$
        g_i\circ k_{ij}=g_j\bmod C_j,\qquad
        k_{hi}\circ k_{ij}=k_{hj}\bmod C_j\quad(h<i).
$$

按第一节，预合成 $k_{ij}$ 给出从 $\mathfrak N_i$ 到 $\mathfrak N_j$ 的转移。要求这些转移初等，在集合部分是包含映射，在类部分保持四个标记。于是每个类的像是它的一个延伸，且按三角形相容。不要求它们在整个 $H$ 上已有指定的延伸。

## 三　同一低段的两种自图

对 $1\le j<m$，设 $c=c_j,\ b=c_{j+1}$。要求对任意

$$
        c<\eta<b,\quad \mathfrak H_\eta\prec\mathfrak H,
        \quad H_\eta\text{ 传递且序数高度为 }\eta,
$$

任意 $\zeta<d,\ \nu<b,\ x\in X$，任意有限个 $H_\eta$ 的标记 $a_0,\ldots,a_{k-1}$，均有

$$
                   u:\mathfrak H_\eta\prec\mathfrak H_\eta,\qquad
                   v:\mathfrak H_b\prec\mathfrak H_b
$$

满足下列要求。

* 两图在 $H_c$ 上相同，临界点大于 $\zeta$ 而小于 $d$，两图都固定 $x$。$u$ 还固定每个 $a_\ell$ 及每个 $C_i$ 对 $i<j$ 成立。要求这些 $C_i$ 属于 $H_\eta$。
* $u(c)=c$，而 $v(c)>\max(c,\nu)$。两图在 $[c,\eta)$ 没有等值点。
* 令 $a=u\restriction d$。则对每个 $d\le\beta<b$，有

$$
                              v(\beta)=[a]_{D_\beta}.
                                                               \tag{2}
$$

另要求可用的 $\eta$ 在 $b$ 中无界。这里只要求 $u$ 固定附加的 $a_\ell$。一般不能要求 $v$ 也固定它们，例如标记可以含 $c$。

称同时满足以上条件的列合格，空列合格。以上都可在 $W'$ 中对集合结构做一阶检验，取初段仍合格。

## 四　验证真正的有限列

回到 $V_L$，用 [57 第一节](57-exact-finite-step-bounds.md) 的 $s_i,B_i,T_\beta,D_\beta$，暂取 $P\in T_d\cap\mathcal C$。我们验证所有真前缀 $(B_i:i<m)$ 在 $W'$ 中合格。

第一节由 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 和 51 得到。确实，对 $c_i=s_i\le\beta<s_{i+1}$，

$$
                  T_\beta=T_{s_i},\qquad T_\beta\cap K=s_{i+1},
                      \qquad R(D_\beta)\ge s_{i+1}.
$$

商序在 $s_{j+1}$ 以下和真实求值重合，故对 $i\le j$ 有 $p(k_{ij})(s_j)=s_i$，约定 $k_{jj}=\mathrm{id}$。取 $p(g_j)(s_j)=d$ 后就得到全部合成等式。

对第二节，在 52 第三节的证明中改用 $T_{s_j}$ 代替 $T_d$。两者都包含每个 $X$ 成员，对在 $V_L$ 中唯一的一阶定义封闭，且 $T_d\subseteq T_{s_j}$。由 [30](30-hereditary-small-model.md) 的最小序数标签论证，

$$
       T_{s_j}\cap H=H_{s_{j+1}},\qquad
       (T_{s_j}\cap H,T_{s_j}\cap\mathcal C,\in)
              \prec(H,\mathcal C,\in).
$$

标记全在生成集中。前一集合传递，理由同 52，使用遗传小集合的覆盖图。由

$$
           p(\xi\mapsto\mathfrak M_{g_j(\xi)})(s_j)
                   =p(\xi\mapsto\mathfrak M_\xi)(d)
                   =(H,\mathcal C,\in)
$$

可把代表函数 $[f]_{C_j}$ 对应到 $p(f)(s_j)$。取类的限制就得 (1) 以及完整真值定理。预合成 $k_{ij}$ 正好对应于两个生成集之间的包含，故全部转移要求成立。所有代表函数都可在 $X$ 编码，坍缩及转移图由相应商结构在 $W'$ 中唯一读出。这一步只得到每个给定的有限段。

## 五　验证两种自图

在 $W'$ 内使 $\mathfrak H_\eta\prec\mathfrak H$、$H_\eta$ 传递且序数高度为 $\eta$ 的 $\eta$ 在 $K$ 中含闭无界集。给定一个起点，每一步包进先前各集合的传递闭包、先前高度内全部序数、以及每个公式在先前各参数上有见证时可用的首个见证层。每一步耗费小，因为 [30 第一节](30-hereditary-small-model.md) 的小并封闭性及 $E$ 的编号，再取可数上确界。可同时用 $H_\alpha\cap\mathrm{Ord}$ 的上界作闭包要求。因这些性质连同参数都在 $T_{s_j}$ 中可定义，对任一 $\alpha<b=s_{j+1}$，首个大于 $\alpha$ 的这种 $\eta$ 仍小于 $b$。若 $\eta>c=s_j$，则 $B_i$ 对 $i<j$ 均在 $H_\eta$，这是由 $R$ 和各自的同层隔离集在 $\mathfrak H_\eta$ 中读出的。

现固定第三节的输入。取 [58 第一节](58-two-cofinal-ranges.md) 的共同固定高度 $\Omega\in E^*$，高过所有结构和参数的秩，并留足余量。在该节图族中令 $t:V_\Omega\prec V_\Omega$ 固定

$$
                  d,\quad (B_i:i<j),\quad
                  x,\eta,\vec a,\quad \mathfrak H ,
$$

并固定 $\mathfrak H$ 各标记、$H$ 本身在种子 $d$ 的代表函数。所有指定对象在 $T_{s_j}$ 中，并在 $V_L$ 中可由序数及 $X$ 参数定义。因而该节的附加标记结论适用，可取

$$
             q=p(t\restriction V_d),\qquad
                          q(c)>\max(c,\nu).
$$

该图固定 $d$，与 $t$ 在 $X$ 上相同。对标记的代表 $f$，有 $q(p(f)(d))=p(t(f))(d)$，见[旧稿 24 第四节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 的截段论证。故 $q$ 保持整个 $\mathfrak H$ 上所需的标记。

由 [57 第一节](57-exact-finite-step-bounds.md)，$q[b]\subseteq b$，并有 (2)。因此由 $E$，$q[H_b]\subseteq H_b$。由 $\mathfrak H_b\prec\mathfrak H$，限制 $v=q\restriction H_b$ 对 $\mathfrak H_b$ 初等。另一方面 $t$ 固定 $\eta,\mathfrak H$，故 $u=t\restriction H_\eta$ 对 $\mathfrak H_\eta$ 初等。这些限制都在 $W'$ 内，见 30 第三节，因 $H_b,H_\eta$ 都属于 $H$。

由 $t(B_{j-1})=B_{j-1}$ 有 $t(c)=c$。对每个 $\beta<c$，写 $\beta=[f]_{B_{j-1}}=p(f)(s_{j-1})$。图 $q$ 固定 $s_{j-1}$，因为 $t$ 固定 $B_{j-1}$ 就使其低段的固定点集属于该超滤。故

$$
                t(\beta)=[t(f)]_{B_{j-1}}
                         =p(t(f))(s_{j-1})=q(\beta).
$$

由 $E$ 得两图在 $H_c$ 上相同。若它们在某个 $\beta\in(c,\eta)$ 上相同，用 $\pi_\beta$ 的一个 $X$ 输入读出 $c$，便与 $u(c)\ne v(c)$ 矛盾。这验证第三节，证毕。

这里把 $P$ 暂限在 $T_d$。下一篇会在建立内在的延伸条件后去掉这一限制。
