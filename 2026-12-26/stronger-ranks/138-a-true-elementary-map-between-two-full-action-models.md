# 138　只检验有限个公式，就有两座完整作用模型间的真初等图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[137](137-one-extra-type-and-a-transitive-model-hierarchy.md) 的新层对应只要求多送出 $D$ 这一个对象。本篇从中得到一张完整的

$$
                        j:N_D\prec N_U,\qquad j(d)=L .
$$

两端都是**传递 ZF 模型**，且各自带 [69](69-condensation-with-a-single-action.md) 的全部复合作用。$j$ 正好延长第一幂集对应 $E$，它的整个值域被提升后的所有原族成员逐点固定。此处不需预设 $U$ 由 $L$ 处的一张真外图实现。下面的证明只使用 137 的某个固定有限表 $F_m$，当然也可使用 $\mathsf{Type}_{\rm fin}$ 或 $\mathsf{Type}$。

## 一　怎样在两层余量里谈到整个模型

设 $a$ 封闭，$C$ 为 $a$ 上的非主正规 $a$ 完备超滤。记 $X_a=V_{a+1}$。照 [63 第一节](63-full-transitive-model-towers.md) 规定表 $W_\xi\subseteq V_a$，本篇只用 [130 第三节](130-pairseg-reflects-segact-and-follows-from-one-outer-map.md) 的空表公式。即在 $V_a$ 内以 $\xi$ 为参数，取

$$
              L(V_{\xi+1},\mathscr U_\xi,R_\xi)
$$

的各项。遇到不适用的输入用同一固定的非空默认项。表的成员判定在 $V_a$ 中由固定公式给出。

用 $f:a\to V_a$ 作代表，要求 $f(\xi)\in W_\xi$ 在 $C$ 几乎处处成立。合法性、几乎处处相等和几乎处处属于均由 $a,C$ 及代表给出。若商结构外延良基，记其传递坍缩为 $N_C$，代表值记为 $[f]_C$。用恒等下标就是在正规测度处的 63 第一节。

下列要求可用 $V_{a+2}$ 中**一张固定的有限公式表**检验。

1. 合法代表所得商外延良基。坍缩模型满足 ZF，含全部 $X_a$ 及 $X_a$ 本身。对 $x\subseteq V_a$ 用 $f_x(\xi)=x\cap V_\xi$ 代表 $x$，又以 $\xi\mapsto V_{\xi+1}$ 代表 $X_a$。要求 $C\notin N_C$。
2. 在商上有

$$
             \rho_C(t)([f]_C)=[t^+(f)]_C\qquad(t\in I_C),
              \quad I_C=\{t:V_a\prec V_a,\ F_t\in C\},
$$

   且 $\operatorname{Act}(a,N_C,C,\rho_C)$ 成立。
3. 给任意公式码 $n$ 和合法代表的有限列 $\vec f$，能用**同一条**一阶公式检验

$$
                            N_C\models\varphi_n([\vec f]_C).
                                                                    \tag{1}
$$

核对秩时，所有代表的图均属于 $X_a$。有限列代表和公式码可用一个 $X_a$ 元素作带标签的编码，故商的满足关系是一张 $X_a$ 上的谓词，属于 $V_{a+2}$。可直接要求它满足按公式结构的真值递归，量词跑遍合法代表，原子式用商的等价及属于关系。商的良基性用每个非空的代表子集都有极小项表达，所有这些子集也全部在 $V_{a+2}$。第一项关于各 $x$ 的要求只需逐项验证

$$
            [f]_C\in[f_x]_C\quad\Longleftrightarrow\quad
                      (\exists y\in x)\ [f]_C=[f_y]_C .
$$

先检验所列代表合法，再按成员归纳即得真实 $x$。同理检验 $X_a$，而排除 $C$ 只需说没有代表的元素恰好是各 $y\in C$ 的代表。小性由代表域部分满射自动成立。

第二项的作用图只需在代表上按公式检验，初等性用 (1)，低图族的整个集合和带谓词的满足关系同 108。这里在 $V_{a+2}$ 中谈的是**另一座由代表给出的模型**的真值，没有要求 $V_{a+2}$ 自己的真值谓词。

## 二　低端的实际见证与高端的搬运

沿用 137 的 $d,L,H,S,D,U,E$，至少检验 $F_0$。取任意 $h\in H$，写 $b=h(d)$。由 137 式 (3)，$d$ 有 10 的见证

$$
       p=h\restriction V_{d+\omega\cdot2},\qquad U_p=D.
$$

令 $W_0=L^{V_b}(X_d,\mathscr U_d,R_d)$。按 63、[129 第一节](129-one-normal-support-commuting-with-all-designated-pairs.md) 和 130，

$$
       \iota:N_D\prec W_0,\qquad
        \iota([f]_D)=h(f)(d),\qquad
        \operatorname{ran}\iota=\{h(f)(d):f:d\to V_d\}\cap W_0.
$$

$\iota$ 固定 $d,X_d$ 以及其所有成员。这给出第一节各项在低端的真值，特别 $D\notin N_D$。否则 $\iota(D)=D$，因为两端都有全部 $d$ 子集且逐项固定，与旧稿 [25 第二节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的首种子遗漏冲突。由 130 及初等性还知

$$
                      N_D\models\mathsf{PairSeg}(d)
                            +\text{“无 }d\text{ 处短外图”}.             \tag{2}
$$

让 137 的 $F_m$ 含第一节各项需要的固定公式，含合法性、两代表的相等与属于判定及 (1) 的统一检验式。这样的自然数 $m$ 存在，独立于所给 $H$。于是 $N_U,\rho_U$ 均如第一节，并有

$$
          \boxed{\qquad
                 j([f]_D)=[E(f)]_U,\qquad j:N_D\prec N_U .
                  \qquad}                                             \tag{3}
$$

$E(f)$ 是按代表图的第一幂集像。它确为从 $L$ 到 $V_L$ 的函数，由 107 的谓词对应，或由在各首跳处对函数图取兼容并看出。有限元组的标签编码也按 $E$ 正确搬运，故 (1) 的一个公式就给出 (3) 对每个公式的初等性。由 $E(f_x)=f_{E(x)}$，有

$$
         j\restriction V_{d+1}=E,\qquad
                  \operatorname{crit}(j)=d,\qquad j(d)=L .
$$

这里 $N_D$ 的第一幂集完整，高端 $N_U$ 也包含真实 $V_{L+1}$。在第二幂集，$D\notin N_D$ 且 $U\notin N_U$，因此 (3) 并未给出一张完整的 $\mathsf{Row}$ 延长。

## 三　整个值域和三种作用的方块

对 $t\in I_D$，有 $E(t)\in I_U$。因为 $F_{E(t)}=E(F_t)$，而 $Y\in D\iff E(Y)\in U$ 是 137 式 (2) 的原子检验，同样可以放入固定的有限表。由第一节的读法，

$$
                  \rho_U(E(t))\,j=j\,\rho_D(t).                        \tag{4}
$$

这里用 $E(t^+(f))=E(t)^+(E(f))$，直接沿每个有界截段上的应用公式搬运。

另取 $h\in H$。因 $F_h$ 含 $S$ 的尾段，$h\in I_U$。由 $h^+(E(f))=E(f)$ 得

$$
                              \rho_U(h)\,j=j                            \tag{5}
$$

作为两张图的等式，故每个 $\rho_U(h)$ 逐点固定 $j[N_D]$。实际上

$$
 j[N_D]=\{[g]_U:\ g\text{ 合法且能取为每个 }h\in H
                                      \text{ 都保持的谓词}\}.           \tag{6}
$$

从右向左由 107 的逆对应得这样的 $g=E(f)$，再用合法性检验的双向搬运。这里不把“每张图都保持同一个代表”和“每张图分开来看只保持等价类”混同。

还有对实际包含的方块。$N_D,\rho_D$ 及全部低端代表资料在 $V_L$ 中，故也在 $N_U$ 中。由 [131](131-finite-left-application-stabilizes-the-entire-family.md) 可取 $I_D$ 中成员的有限复合 $w$，使

$$
                    E(w\cdot t)(D)=D\qquad(t\in I_D).
$$

只需在 $V_L$ 上的 $\{E(t):t\in I_D\}$ 固定 $\rho_d(D)$。因此对 $v=w\cdot t$，$E(v)$ 固定 $d,D$ 以及由它们恢复的低端商和坍缩表，按代表求值给出

$$
          \rho_U(E(v))\restriction N_D
                    =E(v)\restriction N_D=\rho_D(v).                  \tag{7}
$$

故 $I_D$ 的整份同构副本同时对 (3) 与实际包含相容。若另需保持预给低谓词，应用 131 时先将 $I_D$ 限到保持这些谓词的部分即可。

在高端还同时有 $\rho_U(E(t))\rho_U(h)=\rho_U(h)\rho_U(E(t))$，因为 107 的 $E(t)$ 与 $h$ 在 $V_L$ 上交换，$\rho_U$ 保持普通复合。每位 $h$ 都是同一个 $I_U$ 的成员，无需另外挑选它的高图。

## 四　同一座高端传递模型的内部下界

由 (2)、(3)，$N_U$ 满足 $\mathsf{PairSeg}(L)$，且内部无临界点 $L$ 的短外图。另一方面，$N_U$ 有整个真实 $V_{L+1}$。按 09 的外码，$H\in N_U$，而且该模型正确检验 $S$ 的平稳性、两式和较低的 $P(d,D)$，因而

$$
       N_U\models\mathrm{ZF}+\mathsf{Span}(d,L,H)
                    +\mathsf{PairSeg}(L)
                    +\text{“无 }L\text{ 处短外图”}.                    \tag{8}
$$

$\mathsf{Span}$ 内的任意共同不动谓词量词也只用到完整的 $V_{L+1}$ 和 107 的等价式。

还可把 $S$ 纳入 $N_U$ 内部的某张正规作用支撑。按 129 第一节在 $W_0$ 的结论，对任意 $Y\in D$，$W_0$ 满足

$$
        \text{对每个 }z\in H^{W_0}\text{，有 }
        \operatorname{Act}(d,N',B',\rho')\text{ 且 }
                       Y\in B',\ z\in H^{N'}.
$$

这里 $H^{W_0}$ 指遗传 $X_d$ 小结构，不是原族。因 $\iota$ 固定每个 $Y$，这句话在 $N_D$ 内也成立。于是“对每个 $Y\in D$，相应的 $N_D$ 句子成立”是第一节形式的一条统一公式。把它也纳入固定的 $F_m$。沿 137 式 (2) 搬运后可在高端取 $Y=S$，得到

$$
     N_U\models
        (\forall z\in H^{N_U})(\exists N',B',\rho')\
          [\operatorname{Act}(L,N',B',\rho')\
                              \land S\in B'\land z\in H^{N'}].          \tag{9}
$$

特别可取 $z$ 含整个 $H$，因为它是 $X_L$ 的子集，加入其自身与有限标签仍可由 $X_L$ 编号。此时每个原族成员也在内部作用的 $I_{B'}$ 中。按 (5) 给予外部作用的原支撑 $U$ 则不在 $N_U$ 内。由此在同一个模型中同时看到更低的真外图、在上端的完整作用及上端真短外图的缺失。

本篇只需把一批明确用途的公式放到 137 的有限表中，不要求所有表共用一张测度。反过来，(3) 的两座模型都漏掉下一幂集的特定元素，不能用这张图倒推出该层的完全初等延长。
