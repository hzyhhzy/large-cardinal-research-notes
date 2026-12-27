# 129　同一正规支撑下的一整族低图，同时与两张分歧图交换

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇仍以 $\mathsf{Span}$ 为上界，使用其中的完整 $P(d,D)$。把 [128](128-two-internal-actions-on-a-club-of-countable-limits.md) 放回 [69](69-condensation-with-a-single-action.md) 的复合作用中。下面的支撑 $B$ 在低图响应前选定。它使一整族满足 07 两式的低图在同一批模型上作用，并且可以与预先标记的分歧图逐张交换。

## 一　空表模型里可以使用规范的复合作用

在本条线使用的 $W_\varnothing=L(X,\mathscr U_d,R_d)$ 中，任取 $z\in H,\ Y\in D$。存在正规非主 $d$ 完备超滤 $B$，含 $Y$，以及

$$
           \operatorname{Act}(d,N_B,B,\rho_B),\qquad z\in H^{N_B}.
                                                                    \tag{1}
$$

可同时要求

$$
              \kappa=\Theta^{N_B}(X)\text{ 在 }W_\varnothing
                        \text{ 中正则},\qquad
              (V_{\kappa+\omega}^{N_B},\in,d,\kappa,z)
                        \equiv (V_{K+\omega}^{W_\varnothing},\in,d,K,z).
                                                                    \tag{2}
$$

尤其空表模型满足 [70](70-iterated-model-lower-bound.md) 的 $\mathsf{SegAct}(d)$。这里还要求 63、73 中的代表读法。每个 $w\in N_B$ 有一个以 $V_d$ 子集编码的函数 $f:d\to V_d$ 代表，且

$$
                       \rho_B(t)([f]_B)=[t^+(f)]_B
                               \qquad(t\in I_B).                       \tag{3}
$$

方括号含传递坍缩，低处的合法代表由 [63 第一节](63-full-transitive-model-towers.md) 的表决定。这些要求都是对集合及集合真值的检验。

核对从 63、69、70 到这里的参数变更。选 $\mathsf{Span}$ 的一张原图在 $V_{d+\omega\cdot2}$ 上的限制 $p$，首跳 $b$，故 $p(d)=b,\ U_p=D,\ V_b\prec V_L$。在 $V_b$ 中用同一 $d$ 定义空表模型，恰得 $W_\varnothing\cap V_b\prec W_\varnothing$。可让 $b$ 高于要计算的秩段。空表模型的参数 $X,\mathscr U_d,R_d$ 都在 $V_b$ 中由 $d$ 定义。按 63 第一节在 $V_d$ 对每个 $\alpha<d$ 用相应空表公式定义低处表项。沿 $p$ 在 $d$ 代入即为空表模型。这里不使用最小目标，也不需要 28 的额外初始参数。

因此 63 第二节、69 第三节的实种子证明适用于

$$
                          T=\{p(f)(d):f:d\to V_d\}.
$$

商按 $D$ 坍缩得 $N_D$，反向坍缩初等到空表模型，值域为 $T$ 与该模型的交。理由是 $T$ 对唯一定义封闭，含 $X$ 的每个成员，而空表模型有按序数标签和 $X$ 输入给出的可定义部分满射。低图 $t\in I_D$ 的 $p(t)$ 固定 $d$，故保持由 $d$ 定义的空表模型，并按 (3) 在商上作用。对商中的任一标记取一个代表函数，$P(d,D)$ 保持函数码的响应给出 69 的整族作用。该族由 09 外码带回去，整个商、作用及读法也由低代表在空表模型内计算。

当 $z\in T\cap H$ 时，反向坍缩在该处固定 $z$ 及其传递闭包，因存在一张 $X$ 编号的满射也在 $T$ 中。因此具有 $z\in H^{N_D}$。由旧稿 25 的第一种子结论，反向坍缩把正则的 $\kappa=T\cap K$ 送到 $K$。限制到相应的两个完整秩段得到 (2)。若对于某个给定 $Y\in D$ 有不符合 (1) 至 (3) 的 $z$，在 $V_b$ 内找反例时只把 $Y$ 作为参数，不提 $D$。按空表模型中的最小序数标签及一个 $X$ 输入，可将反例取到 $T$ 内，立即矛盾。于是 $W_\varnothing\cap V_b$ 中对给定 $Y$ 成立，再沿实际初等包含得第一节结论。

## 二　整个有界系统只需一个低谓词

取 $h<K$，将 [126](126-the-successor-of-each-club-cut-is-an-exact-ultrapower.md) 中到 $h$ 为止的整批切点、传递模型、下标、初始参数、转移、相对测度和 127 的各张 $e_a$ 合成一个对象 $Z_h\in H$。允许再加入任意一个 $H$ 中的附加表。取

$$
                   T_h=\operatorname{tc}(\{Z_h\}),\qquad
                   \pi:X\twoheadrightarrow T_h ,
$$

把 $Z_h,T_h,\pi$ 一并作为第一节的 $z$。于是 $B,N_B,\rho_B$ 在附加标记指定前已选定。以 $A\in X$ 编码 $z$ 的一个代表函数，令

$$
                   I_{B,A}=\{t:V_d\prec V_d:
                              F_t\in B,\quad t^+(A)=A\}.
$$

由 (3)，每个 $t\in I_{B,A}$ 都使 $\rho_B(t)$ 固定 $z$。故这些图全部按照

$$
               Q_t(\pi(x))=\pi(t^+(x))\qquad(x\in X)                   \tag{4}
$$

在整张表的传递闭包上作用，复合相容。若一层 $a$ 被送到 $b$，就在 $\bar R_a$ 上给出到 $\bar R_b$ 的初等图。所有模型间的包含、箭头、测度成员判定按同一规则搬运。要逐点固定下标 $J\subseteq\tau$ 时再把临界点下界取高于 $\tau$。这里一般需要保留低谓词 $A$。完整的 $I_B$ 在上层 $N_B$ 上已有复合作用，只有经过 $A$ 检验的部分才要求保持下层整张系统。

对于 $s,t,s\cdot t\in I_{B,A}$，$Q_t\in N_B$，而且

$$
             \rho_B(s)(Q_t)=Q_{s\cdot t},\qquad
             Q_s Q_t=Q_{s\cdot t}Q_s.                                 \tag{5}
$$

第一式用 (4) 在 $N_B$ 内的定义，$\rho_B(s)$ 固定 $\pi$ 且把 $t$ 映到 $s^+(t)$。第二式直接在 $T_h$ 的每个成员处求值。这里 $Q_t$ 是外部集合图，不需要在单座模型内定义任意自图的应用。

## 三　先后标记与一整族响应

任给 $x\in X,\ \nu<d,\ I\in V_d$，及一张 $y:I\to T_h$。可以同时给出一族满足 07 两式的低图 $J_0\subseteq I_{B,A}$，有同一临界点 $c>\nu,\tau$，且

$$
               S=\{t(c):t\in J_0\}\in B,\qquad
               t^+(x)=x,\qquad Q_t(y(i))=y(i)
                                      \quad(t\in J_0,\ i\in I).
$$

给定的 $y$ 可由外部提供。按 122 第二节的纤维命中证明，利用 $\pi$ 和一个低码即可在 $N_B$ 中恢复整张 $y$。在 $\operatorname{Act}$ 中同时固定 $A,x,y,\nu,\tau,\operatorname{rank}(I)$ 及 $z$。因首跳无界，临界点必严格超过所给的各个小序数界。于是全部 $i$ 都逐点固定，得到所需结论。整个响应在共同的 $H$ 中可见，低图族的表由 09 编码，(4) 又统一给出作用图。

对该族用复合和应用写出的全部有限项仍属于 $I_{B,A}$。每张原图固定 $S$ 的一条尾段，两个图都固定的点也被它们的复合和应用固定，低谓词同样保留。因而 (5) 对全部项成立，且由 (4) 或归纳可知每个项的作用仍固定前段标记。特别对 $i<j<l$ 在 $J_0$ 中有

$$
                           \rho_B(j\cdot l)(Q_i)=Q_i .
$$

这是保持整个有界系统上既有作用图的等式。

## 四　把分歧图一并加入，并让两种作用交换

在选 $B$ 前，还可把以下资料放入 $Z_h$。对所有 [128](128-two-internal-actions-on-a-club-of-countable-limits.md) 所用的 $\lambda\le h$，放入按 128 第三、四节得到的**全部合格路径输出**。这批图仍然遗传小。具体来说，一条路径只包含一个 $t\in X$、自然数及一条值不超过 $h$ 的可数序数列，另有低下标 $a,x,\xi$。所有这样的可数列都可用 $\mathcal P(\omega\times(h+1))^W$ 编码，后者由 32 的 $\Pi$ 小，因为 $\omega\times(h+1)$ 可由某个小于 $K$ 的序数编号。各项自图的传递闭包也小，遂可用小并封闭性。这里只放入输出及必要的有界资料，不要求放入 $K$ 上的整个删除递归。

于是可以在选 $B$ **之后**，指定任意一张以 $I\in V_d$ 编号的合格图对 $(u_i,v_i)$，允许作用在不同的 $\bar R_{\lambda_i}$ 上。以它们和各自的 $\lambda_i$ 为第三节标记，得到同一族 $J_0$。对于 $t\in J_0$，写 $Q=Q_t\restriction\bar R_{\lambda_i}$。则

$$
                              Q u_i=u_i Q,\qquad Q v_i=v_i Q.           \tag{6}
$$

因为 $\rho_B(t)$ 固定两张图和各自的定义域。对对应的全部下标模型也有同样的等式。每个首次分歧 $k_i$、其较高像 $\ell_i$ 以及按两图取较大值迭代所得的整列切点都被固定。这些点由被固定的图及给定的 $\lambda_i$ 唯一定义。因而同一族还在这些切点上的全部模型间按 (4) 至 (6) 交换。

若先给图对再选 $B$，还可使其全部低迹 $b_i=u_i\restriction V_d=v_i\restriction V_d$ 都属于 $I_B$。按 128 的标记选择，各 $u_i$ 都固定 $D$。每层确有原 $D$，因为初始标记包含它而 $X$ 逐点由反向坍缩固定。故 $F_{b_i}\in D$，见 74 第一节的对角计算。用真实的 $D=U_p$ 对低秩下标交的封闭性，取 $Y=\bigcap_i F_{b_i}\in D$，在第一节要求 $Y\in B$。于是 $S\cap F_{b_i}\ne\varnothing$。由 (6) 取一个 $t(c)\in F_{b_i}$，得 $t(b_i(c))=t(c)$，故 $b_i(c)=c$，再用 (6) 得

$$
                               S\subseteq\bigcap_i F_{b_i}.
$$

这项逐点固定整个首跳集的加强采用了后一种先后次序，并未强求预先选好的单张 $B$ 已包含所有可能的 $F_{b_i}$。
