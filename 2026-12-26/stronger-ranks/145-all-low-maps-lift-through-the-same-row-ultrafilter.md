# 145　整行超滤使全部低图同时延长，而且与几乎每张行图交换

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的 $\mathsf{RowU}_m(d,D)$，见证为 $\mathcal G$。这里没有预设 $d$ 上有真外图。写

$$
        I_D=\{t:V_d\prec V_d:F_t\in D\},\qquad
        M_A=\operatorname{ran}Q_A .
$$

以下作用全部由同一 $\mathcal G$ 构造，不给每个 $t$ 另选延长。

## 一　全层作用

**定理一。** 有规范作用

$$
            t\longmapsto\widehat t:V_{d+m+1}\prec V_{d+m+1}
                  \qquad(t\in I_D)                                    \tag{1}
$$

延长每个 $t$，固定 $d$，保持恒等与普通复合。对每个 $t$，在 $\mathcal G$ 几乎每个 $A$ 上有

$$
 \boxed{\qquad
       \widehat t\circ Q_A=Q_A\circ (t\restriction V_{a_A+m}),
       \qquad t=Q_A(t\restriction V_{a_A}).
        \qquad}                                                       \tag{2}
$$

第一式是整张图在全部输入上的同时相等。第二式里 $t$ 与限制图用图形作低阶谓词。

令 $Y_A=Q_A^{-1}[Y]$ 对 $Y\in V_{d+m+1}$。投影条件给 $t(a_A)=a_A$ 在几乎处处成立。在这些地方，$t$ 限到 $V_{a_A+m+1}$ 是初等自图。以 [142 式 (5)](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的函数商同构定义

$$
                (\widehat t(Y))_A=t(Y_A)
                    \qquad\text{在 }\mathcal G\text{ 几乎处处}.          \tag{3}
$$

存在性、唯一性由同构，初等性由 142 式 (6) 对每条公式与局部初等性得到。对 $Y\in V_d$，取 $a_A$ 高于 $Y,t(Y)$ 所需秩，便有 $\widehat t(Y)=t(Y)$。对 $Y=d$，表示元为 $a_A$，故 $\widehat t(d)=d$。复合关系由 (3) 直接验证。特别 $\widehat t$ 在 $V_{d+1}$ 上就是 $t^+$，因为对每个 $X\subseteq V_d$，$\widehat t(X)$ 在所有 $V_{t(\xi)}$ 上的截段是 $t(X\cap V_\xi)$，而 $t[d]$ 共尾。

对每个固定 $Y\in V_{d+m}$，由细性，可令 $Y,\widehat t(Y)\in M_A$，此时 (3) 是

$$
              \widehat t(Y)=Q_A(t(Q_A^{-1}(Y))).
$$

这里 $Q_A^{-1}(Y)$ 表示唯一原像点。若整张图 (2) 的第一式在大集上失败，每处取**全体**失败的 $Y\in M_A$，再用 142 式 (4) 的多值正规性，便有一个固定 $Y$ 在大集上失败，矛盾。第二式只需用细性使 $t\in M_A$，其原像必为 $t\restriction V_{a_A}$，因 $Q_A$ 固定 $V_{a_A}$ 的每个元素。

类似地，对每个 $t\in I_D$，几乎每个 $A$ 还满足 $t\restriction V_{a_A}\in I_{B_A}$，这由第二式与 $Q_A(B_A)=D$ 得到。由 [107](107-fixed-predicates-with-internal-responses.md)，此时

$$
                         h\cdot t=t,\qquad ht=th\quad(h\in G_A).       \tag{4}
$$

所以 (2) 的方块以及整行里每张自图的方块都由同一批 $t$ 给出。

## 二　同一张有限前缀保护所有低图

用 [144](144-no-fiberwise-probability-even-with-an-actual-joint-ultrafilter.md) 的检验列与联合分布。记 $W_n$ 为 $W_*$ 的第 $n$ 个坐标投影，自 $0$ 计数。由 144 式 (7)，

$$
           Q_A(U_n^A)=W_n\quad(n<\omega)
                       \quad\text{在同一个大集上},\qquad W_0=D .
$$

**定理二。** 给定 $N<\omega$，有一个 $w\in I_D$，使对所有 $t\in I_D$ 同时成立

$$
       v=w\cdot t\in I_D,\qquad
       \widehat v(W_n)=W_n\quad(0\le n\le N).                           \tag{5}
$$

可先规定任意 $X\subseteq V_d,\ \xi<d$，要求 $w$ 落在保持 $X$ 且逐点固定 $V_{\xi+1}$ 的子幺半群中，此时 (5) 也把 $t$ 限于该子幺半群。

对每个 $A$，在 $V_d$ 的自图中取小族

$$
                 \mathscr F_A=\{Q_A(u):u\in I_{B_A}\}.
$$

其下标可取自 $V_{a_A+1}$，每张图都固定 $a_A$。由 [131](131-finite-left-application-stabilizes-the-entire-family.md) 可取该族的一个有限普通复合 $Q_A(w_A)$，使对每个 $u\in I_{B_A}$，$Q_A(w_A\cdot u)$ 固定序数 $s_{n+1}^A$ 对 $n\le N$ 全成立。由旧稿 63 的同秩固定，故它也固定这些 $U_n^A$。保持 $X$ 的版本先用细性使 $X\in M_A$，在低段以 $X\cap V_{a_A}$ 和 $\xi$ 作标记即可。应用与复合均由初等性正确搬运。

把所有可行的 $Q_A(w_A)$ 当作 $M_A$ 的非空子集。由多值正规性，存在固定的 $w$，在大集上是可行者。这样的 $w\in I_D$，亦满足所给标记。给任意 $t\in I_D$，用第一节在大集上写成 $t=Q_A(u)$。就有

$$
         (w\cdot t)(U_n^A)=U_n^A \qquad(0\le n\le N)
                    \quad\text{在 }\mathcal G\text{ 几乎处处}.
$$

由 (3) 得 (5)。选 $w$ 时局部条件已包含全部 $u$，故所给 $w$ 不随 $t$ 改变。允许几乎处处的集合随 $t$ 变化。

$t\mapsto w\cdot t$ 保持普通复合且是单射，后者由 $(w\cdot t)w=wt$ 即得。在有标记的版本，非平凡图仍存在，因 $P(d,D)$ 可要求保留这些标记并使临界点充分高。

## 三　有限层可保留而整个可数列不能保留

没有非平凡 $t\in I_D$ 能使

$$
                         \widehat t(W_n)=W_n
                               \quad\text{对所有 }n<\omega .
$$

否则用 (3)、144 式 (7) 及 $\mathcal G$ 的可数完备性，在同一个 $a_A>\operatorname{crit}(t)$ 处得到 $t(a_A)=a_A$ 和 $t(U_n^A)=U_n^A$ 对所有 $n$ 成立。这与旧稿 63 冲突。实际上更强地，任意非平凡 $t:V_d\prec V_d$ 都满足

$$
                         \exists n\qquad F_t\notin W_n .             \tag{6}
$$

否则 $n=0$ 已给 $t\in I_D$，而由 144 式 (6)，各 $s_n^A$ 几乎处处由 $t$ 固定，取交后违背 144 式 (4)。

反过来，当 (5) 成立时，$\widehat v$ 固定 $d$ 及 $W_n$，故 $F_v\in W_n$。这一步甚至可直接用 144 第一节递归的 $f:d\to\omega$。递归调用 $v(f\restriction\xi)$，画像计算用 $\widehat v(f)$，仍得所有正整数 $k$ 的尾层集依次映到下一层。因 $W_n$ 可数完备，第一层移动点集不大。

所以 (6) 的每个有限前缀都容纳同构的整份 $I_D$ 作用，而全部可数层的共同作用只剩恒等。整个结论在 $d$ 处只假设了整行超滤，无需先指定 $d$ 处更高的外图。

## 四　若已知来自一个种子

若 $\mathcal G$ 来自 142 式 (3) 的 $p:V_{d+m+1}\prec V_{L+m+1}$，则

$$
                         \widehat t=p(t)\restriction V_{d+m+1}.
$$

此时 $p(t)$ 是 $V_L$ 上固定 $d$ 的自图。只须在种子 $A_*$ 上读 (3)，$p(Y)$ 拉回为 $Y$，$p(\widehat t(Y))$ 拉回为 $\widehat t(Y)$。这个核对也说明由整行超滤构造出的作用确实能恢复给定真外图所提供的有界作用。
