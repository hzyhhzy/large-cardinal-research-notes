# 117　所有共同基数同时不可分，并在每个低模型中给出完整反射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[115](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md) 的假设。写

$$
        \mathfrak L_d=\bigcup_{\beta<d}L(V_\beta),\qquad
        \mathcal C_d=\{t\ge d:t\text{ 在每个 } L(V_\beta),\
                                      \beta<d\text{ 中都是基数}\}.
$$

所有关于真类结构的初等性均按公式逐一表述。特别地，下面的结论不要求为整个外部宇宙给出一张真值表。

## 一　单张图的临界点列

先只给一张非平凡 $q:V_d\prec V_d$。用[114](114-the-finite-support-construction-at-all-external-lengths.zh-CN.md) 的 $c_\xi,N_\xi$。设 $\beta<c_0$，令 $L^*=L(V_\beta)$。则

$$
             \boxed{\quad V_{c_\xi}^{L^*}\prec L^*
                         \quad(\xi\in\mathrm{Ord}).\quad}
\tag{1}
$$

而且 $c_\xi$ 在 $L^*$ 中封闭。后者因为任意可能的无界函数反例的秩低于 $c_{\xi+1}$，按[116 式 (2)](116-tail-iterations-and-the-next-common-closed-ordinal.zh-CN.md) 属于 $N_\xi$，而在那里 $c_\xi$ 封闭。

由 116 式 (2)，$N_\xi$ 内部从 $V_\beta$ 出发的构造层在其高度以内准确。因此对 $\xi<\eta$，将 $i_{\xi\eta}$ 限制到 $V_{c_\xi}^{L^*}$，就是

$$
                        V_{c_\xi}^{L^*}\prec V_{c_\eta}^{L^*}
$$

的逐点包含。其值不变用 114 式 (1)，目标秩正确用 $i_{\xi\eta}(c_\xi)=c_\eta$。各段的并为整个 $L^*$，由初等链定理即得 (1)。

再取任意严格递增下标 $\xi_0<\cdots<\xi_{m-1}<\eta$。有限下标作用 $J_f:N_m\prec N_\eta$，$f(i)=\xi_i$，把 $c_i$ 送到 $c_{\xi_i}$，还把 $c_m$ 送到 $c_\eta$，因为最后一项由空支持表示。它固定 $V_{c_0}$ 的全部元素，这可先看有限层的有限复合，再用 114 式 (1)。限制到 $V_{c_m}^{L^*}$，目标即为 $V_{c_\eta}^{L^*}$。由 (1) 得整条 $c_\xi$ 在 $L^*$ 中对 $V_{c_0}\cap L^*$ 的任意有限参数组序不可分。

这说明的是各秩段和序数类型的性质，没有假设这些序数生成了整个 $L^*$。

## 二　与起始图无关的共同类

对 $\xi<d$ 有 $h_d(\xi)=d$。若 $t\in\mathcal C_d$，由[116 式 (4)](116-tail-iterations-and-the-next-common-closed-ordinal.zh-CN.md)，对每个 $\xi<t$ 都有 $h_d(\xi)\le t$。故对任一非平凡 q，

$$
                  c_\xi(q)<t\quad(\xi<t),\qquad c_t(q)=t.
\tag{2}
$$

第二式用连续性和 $c_\xi\ge\xi$。反过来，若 $t\ge d$ 对一批临界点在 d 中无界的 q 都满足 $c_t(q)=t$，则由第一节，t 在每个 $L(V_\beta)$ 中封闭，因而属于 $\mathcal C_d$。

于是 $\mathcal C_d$ 是一个闭无界真类，恰好由所有上述临界点列的共同不动点构成。任一给定的无界临界点族都够用。它还满足

$$
         t\in\mathcal C_d\quad\Longrightarrow\quad
            V_t^{L(V_\beta)}\prec L(V_\beta)\qquad(\beta<d).
\tag{3}
$$

给定有限多个起点 $\beta$ 和任意有限个秩低于 d 的公共参数，选一张临界点同时超过它们的 q。由第一节与 (2)，$\mathcal C_d$ 在这些较低的可构造模型中同时序不可分，参数在所讨论的相应模型内使用。特别地，(3) 对共同基数类的极限点也成立。

## 三　在共同后继下方识别足够多的切点

对 $r\in\mathcal C_d$，令 $t=h_d(r)$，这是它的共同后继。写

$$
                      b_\alpha=(r^+)^{L(V_\alpha)}
                                   \qquad(\alpha<d).
$$

它们不降且在 t 中共尾，每个都严格低于 t。对任意固定的一张 q，有

$$
           \boxed{\quad c_{b_\alpha}(q)=b_\alpha
                          \quad\text{对所有充分大的 }\alpha<d.\quad}
\tag{4}
$$

证明时取 114 第三节那张表示 $i_{0\xi}(c_0)=c_\xi$ 的低表 F，整张表只涉及可数多个有限下标类型，与 $\xi$ 无关。只要 $\alpha$ 足够大，$L(V_\alpha)$ 含 F。对于 $\xi<b_\alpha$，该模型可用 $\xi$ 的有限子集及 d 以下的序数作为标签计算 $c_\xi$ 的预良序，且结果与外部相同。因 $b_\alpha$ 在该模型中是严格大于 r 的基数，而 $d\le r$，所得序型必低于 $b_\alpha$。再用连续性即得 (4)。

下一篇用 (4) 在没有共同基数共尾列的后继高度作无参数的一阶检验。不可把 (4) 换成一条关于所有 q 同时成立的统一尾界。

事实上若有任一 $b_\alpha$ 对一批临界点无界的 q 均满足 (4)，则第二节使 $b_\alpha$ 成为严格介于 r 与 t 之间的共同基数，已与后继性矛盾。
