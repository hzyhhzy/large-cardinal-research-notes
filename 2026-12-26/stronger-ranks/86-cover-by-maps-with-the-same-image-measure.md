# 86　从上端提出公理，让每张入射图都送来同一张支撑测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇给出一条以入射图为核心的候选原则。它在一个高度上规定正规支撑与所有小批参数的共同原像，不要求从这个高度再向外给图。下界是含有无界多个 [10](10-outer-measure.md) 高度的传递模型。相对上界是 10 的长图再多一个后继层。下一篇说明同一个系统如何把全部低段作用送到完整的高处秩段。

## 一　规则

在 ZF 中令 $\theta=\omega\cdot2$。对封闭高度 $L$ 和 [19 第一节](19-separating-the-support-from-the-outer-map.md) 的 $P(L,U)$，考虑所有

$$
              t:V_{a+\theta}\prec V_{L+\theta},\qquad
              \operatorname{crit}(t)=a,\quad t(a)=L,\qquad
                         \boxed{\,t(U_t)=U\,},
                                                               \tag{1}
$$

其中 $U_t=\{Y\subseteq a:a\in t(Y)\}$。记这批图为 $\mathcal T$。$P(L,U)$ 已要求 $U$ 非主、正规、$L$ 完备，而且每个 $A\subseteq V_L$ 都有 07 两式族，首跳集属于同一张 $U$。

称 $\mathsf{Cover}(L,U)$ 成立，若有上述 $P(L,U)$ 且

$$
   \forall I\in V_L\quad\forall f:I\to V_{L+\theta}\qquad
        \{a<L:\exists t\in\mathcal T\
           [\operatorname{crit}(t)=a,\ f[I]\subseteq\operatorname{ran}t]\}
                     \in U .
                                                               \tag{2}
$$

这里 $f$ 的值秩可以在 $L+\theta$ 共尾。式 (1) 要求上端的共同支撑就是每张图从自己的临界点测度送来的测度。式 (2) 要在同一个支撑下看到一张图同时包含指定的整批像。

## 二　相对上界，只多一个后继层

用 $10^+(d)$ 表示仍用原来的支撑要求，外图换成

$$
            p^+:V_{d+\theta+1}\prec V_{L+\theta+1},
                   \qquad \operatorname{crit}(p^+)=d,\quad p^+(d)=L .
$$

记 $p=p^+\restriction V_{d+\theta}$、$D=U_p$。则

$$
                        \mathsf{Cover}(d,D)
                  \quad\text{和}\quad
                        \mathsf{Cover}(L,p(D))
                                                               \tag{3}
$$

均成立。

先核对秩。在 $V_{d+\theta+1}$ 内，$V_{d+\theta}$ 是集合。指向该段的函数图只要定义域在 $V_d$，就可编码为 $V_{d+\theta}$ 的子集，因为 $\theta$ 是极限，任何有限配对仍在其内。入射图的图形同样如此。$V_{d+\theta}$ 的真值表按公式码和有限参数元组编码，也只需 $V_{d+\theta}$ 的一个子集。可直接用分支递归等式验证表，不必在该段上再存一列更高秩的表。因此 (1)、(2) 以及 $P$ 在这个多一个后继的结构中都可统一且正确地表示。目标侧同理。

在高度 $d$ 取任意 $I\in V_d$ 和 $f:I\to V_{d+\theta}$。写 $Z_f\subseteq d$ 为 (2) 中的好点集，支撑用 $D$。则 $d\in p^+(Z_f)$，因为 $p$ 本身是目标侧所需的入射图，满足 $p(U_p)=p(D)$，又

$$
                       p^+(f)[I]=p[f[I]]\subseteq\operatorname{ran}p .
$$

所以 $Z_f\in D$，证得第一项。沿 $p^+$ 搬运即得第二项。

此外，$V_L\models\mathrm{ZF}+\mathsf{Cover}(d,D)$，因为第一项的全部秩检验都远低于 $L$。故 $10^+$ 给出含有 $\mathsf{Cover}$ 的实际传递集合模型。由 $V_d\prec V_L$ 还得 $V_d$ 里面有无界多个较低的高度满足 $\mathsf{Cover}$。这个推导没有提供 $10^+$ 本身的相容性。

## 三　从全体图得到有向系统

现在只假定 $\mathsf{Cover}(L,U)$。若 $t,s\in\mathcal T$ 的临界点分别为 $a,b$，令

$$
                t<s\iff a<b\text{ 且 }
                                 \operatorname{ran}t\subseteq\operatorname{ran}s .
$$

另加自反性。每个由 $V_L$ 中的集合编号的既有图族均有严格共同上界，且这种上界的临界点集属于 $U$。事实上给定图族 $t_i$，其临界点有共同界 $<L$，由 $L$ 的封闭性。所有像可由 $(i,x)$ 编号，其中 $x$ 属于相应的源秩段，故编号集在 $V_L$ 中。将整批一起代入 (2)，再去掉有界多个可能的临界点即可。

对于 $t<s$，有真正的初等转移

$$
              r_{ts}=s^{-1}t:V_{a+\theta}\prec V_{b+\theta},
                     \quad \operatorname{crit}(r_{ts})=a,\quad r_{ts}(a)=b .
$$

因为 $s$ 逐点固定 $V_b$，有 $U_{r_{ts}}=U_t$。又 $s(r_{ts}(U_t))=U=s(U_s)$，所以

$$
                      r_{ts}(U_t)=U_s,\qquad
                      r_{su}r_{ts}=r_{tu}\quad(t<s<u).
                                                               \tag{4}
$$

由 (2) 对单项的覆盖，值域之并就是整个 $V_{L+\theta}$。因此这些转移的初等直极限良基，恰为 $V_{L+\theta}$。同一临界点上允许许多图，未选取按高度编号的单列。

还有一项重要的重复种子性质。对 $Y\subseteq a$，

$$
                  b\in t(Y)\iff r_{ts}(Y)\in U_s\iff Y\in U_t .
                                                               \tag{5}
$$

第一步是 $U_s$ 的定义，第二步由 (4)。故 $b$ 与 $a$ 在 $t$ 下给出相同的源测度。特别对 $F_i\in U_t$ 的低图 $i$，$t(i)$ 固定每个这样的 $b$，同时固定 $a$。

## 四　传递模型下界

从 $P(L,U)$ 沿 $t$ 拉回即有 $P(a,U_t)$，因为 $t(U_t)=U$，且检验只需有限秩余量。再取 $s>t$，则 $r_{ts}\in V_L$，在 $a$ 处正好实现 $U_t$。因而

$$
                          \{a<L:V_L\models 10(a)\}\in U .
                                                               \tag{6}
$$

这里 (2) 的空输入已保证 $\mathcal T$ 的临界点集属于 $U$，对每一张这样的图都能施行上述分解。进一步，每个 $a$ 对应的 $U_t$ 在 $V_L$ 中可以由无界多个目标实现。

原来 $P(L,U)$ 的**每一族** $K$ 的共同临界点 $\lambda$ 也都满足 $V_L\models 10(\lambda)$。因为其跳点集与 (6) 相交，对一个跳到交集中的成员 $i$ 沿 $i:V_L\prec V_L$ 拉回 $10(i(\lambda))$ 即得。

还有一层同样由 (6) 得出。对每个 $t\in\mathcal T$，在 $V_L$ 中已经有无界多个 10 高度，且 $t\restriction V_a:V_a\prec V_L$，所以

$$
                       V_a\models\mathrm{ZF}+
                                      \text{“无界多个高度满足 10”}.
$$

从而 $V_L$ 中有无界多个这样的完整传递秩段。

综上，有以下相对强度夹逼，每一箭头表示给出右边理论的传递集合模型：

$$
                   10^+\quad\Longrightarrow\quad
                  \mathsf{Cover}\quad\Longrightarrow\quad 10 .
$$

这里按存在相应高度理解。中间原则由入射图的值域覆盖和同一测度转移组成，未要求从上端再给一张向外图。不能把 85 对所有真初段的分解直接当成全长的 (2)。
