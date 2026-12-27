# 152　所有有限投影共同决定高一层的作用，任意完全延长都保留同一批交换图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

继续用 [149](149-a-definable-ultrafilter-and-genuine-branches-through-every-level.md) 的 $\mathsf{RowDef}_\omega(d,D)$。记 $X_a=V_{a+\omega}$，$X_a^+=V_{a+\omega+1}$，$\mathcal G_m=(\pi_m)_*\mathcal E$。对每个 $t\in I_D$ 和每个 $m\ge2$，[145](145-all-low-maps-lift-through-the-same-row-ultrafilter.md) 得到

$$
                     T_m(t):V_{d+m+1}\prec V_{d+m+1}.
$$

以下不以各 $\mathcal G_m$ 相互独立的方式选择作用，而使用它们来自同一 $\mathcal E$ 这一点。

## 一　完整作用

令 $Y_A=Q_A^{-1}[Y]$。对 $t\in I_D$ 以

$$
                    (T(t)(Y))_A=t(Y_A)
                      \quad\text{在 }\mathcal E\text{ 几乎处处}          \tag{1}
$$

规定 $T(t)(Y)\in X_d^+$。这是可定义的局部值函数，因为 $t$ 的整张图已在 $X_d$ 中，$Y_A\in V_d$。在 $a_A\in F_t$ 的大集上，$t$ 限到 $X_{a_A}^+$ 就是该秩段的初等自图。由 149 式 (3)、(4)，

$$
                   T(t):X_d^+\prec X_d^+,\qquad
        T(t)(d)=d,\qquad T(t)\restriction V_d=t .                     \tag{2}
$$

同样得到恒等和普通复合的保持。

若 $Y\in V_{d+m+1}$，其局部值 $Y_A$ 只使用 $\pi_m(A)$。因此

$$
        T(t)\restriction V_{d+m+1}=T_m(t),\qquad
        T(t)(Y)=\bigcup_{m\ge2} T_m(t)(Y\cap V_{d+m})\quad(Y\subseteq X_d).
                                                                        \tag{3}
$$

后一式由 (2) 固定每个有限高度得到。故整张作用由各有限投影决定。若有两张不同的 $\mathcal E$ 产生同一列有限测度，得到的 (2) 仍完全一样。

更一般地，任意一个给定的 $N<\omega$，仍可用 [145](145-all-low-maps-lift-through-the-same-row-ultrafilter.md) 的单一前缀 $w$ 使

$$
                T(w\cdot t)(W_n)=W_n
                         \qquad(n\le N,\ t\in I_D),
$$

只须对 $\mathcal G_2$ 选定 $w$。各层的 $W_n$ 是同一批超滤，因为只使用第一幂集上的图。特别可以使 $T(w\cdot t)(D)=D$ 对所有 $t\in I_D$ 成立。

## 二　全域超滤看到的逐行方块

令 $\mathcal K$ 是 $\mathcal A=\mathcal A_\omega(d,D)$ 上任一可数完备超滤，全部投影等于上述 $\mathcal G_m$。在 [151](151-many-complete-lifts-of-identical-projections-but-no-multivalued-normal-one.md) 的情形有许多这样的例子。没有假定 $\mathcal K$ 在高一层有多值正规性。

对每个 $t\in I_D$，在 $\mathcal K$ 几乎处处，有

$$
 \boxed{\quad
      T(t)\circ Q_A^+
                  =Q_A^+\circ(t\restriction X_{a_A}^+).
       \quad}                                                         \tag{4}
$$

对每个 $m$ 用 145 式 (2)，再取可数交，即知几乎处处 $t(a_A)=a_A$，且对所有 $m$ 同时有

$$
       T_m(t)\circ Q_A\restriction V_{a_A+m}
            =Q_A\circ(t\restriction V_{a_A+m}).
$$

对任意 $Y\subseteq X_{a_A}$，$t(Y)\cap V_{a_A+m}=t(Y\cap V_{a_A+m})$。结合两边自然延长的截段取并，正得 (4)。

这里可以把所有局部输入 $Y$ 同时包括在一张行的方块中。不同的 $t$ 允许用不同的大集。但可要求 $t$ 落在任何一个已给的小族内，对所有成员同时成立，条件是 $\mathcal K$ 封闭于相应下标交，151 的例子满足此点。

对 $\mathcal E$ 本身，(4) 仍几乎处处成立。可直接使用 [150](150-arbitrary-finite-approximations-and-an-empty-countable-intersection.md) 第一节的多值正规性和 (1)。若整张方块失败，取全体失败输入的 $Q_A^+$ 像。这个关系可在 $X_d^+$ 中定义，因为 $T(t)\restriction X_d$ 的图属于 $X_d^+$，其自然延长就是 (3)。对该可定义非空关系取一个固定的高端输入，违反 (1) 与 150 式 (1)。

## 三　最小源模型及所有种子的额外间隙

现在取 151 的最小源 $d$ 及 $(d,L,H,p)$。有

$$
       V_L\models\mathrm{ZF}+
           \text{“有无界多处 }\mathsf{RowDef}_\omega
                    \text{，且没有任何 }\mathsf{Row}_{\omega+1}
                    \text{”}.                                        \tag{5}
$$

确实 $V_L$ 已经看到 $d$ 处的见证。各 $h\in H$ 均为 $V_L$ 的自图，把 $d$ 向上送到无界多处。若 $V_L$ 中有 $\mathsf{Row}_{\omega+1}$，最小源将被所有 $h$ 固定，故必小于 $d$，与外部最小性矛盾。这里涉及的内部正见证都真实，因为其秩检验只比目标高出有界余量。事实上 [151](151-many-complete-lifts-of-identical-projections-but-no-multivalued-normal-one.md) 的完整延长与分离现象也可在 (5) 的无界多处同时要求。又 $V_d\prec V_L$，因 $V_d\prec V_{h(d)}$ 由 $h$ 给出，而 $V_{h(d)}\prec V_L$ 由 107 的首跳初等包含给出，所以 (5) 对 $V_d$ 也成立。

151 中利用 $h\in H$ 构造全域 $\mathcal K$ 时，令 $b=h(d)$，$A_*\in h(\mathcal A)$ 是其种子。写 $c=a_{A_*}$，$B_*=B_{A_*}$，$Q_*=Q_{A_*}$。只要 $\mathcal K$ 在各有限层已有正确投影，就必有

$$
                   d<c<b,\qquad
                 h[X_d]\subseteq\operatorname{ran}Q_* .               \tag{6}
$$

后一项由每一层的细性，前者先得 $c\ge d$，因为 $V_d$ 中每个对象由 $h$ 固定，而 $\operatorname{ran}Q_*\cap b=c$。若 $c=d$，则

$$
                     r=Q_*^{-1}\circ(h\restriction X_d)
$$

是 $X_d$ 的初等自图，逐点固定 $V_d$ 且固定 $d$。按有限层的秩归纳，$r$ 恒等。从而 $Q_*=h\restriction X_d$，它的自然延长就是 $h\restriction X_d^+$。这在 $V_L$ 内提供一份 $\mathsf{Row}_{\omega+1}$，违反 (5)。

所以 (6) 中未被消掉的 $r$ 是真图

$$
         r:X_d\prec X_c,\qquad\operatorname{crit}(r)=d,\qquad
                     r(d)=c,\qquad U_r=D,\quad r(D)=B_* .             \tag{7}
$$

前几项由分解和 $Q_*$ 在 $V_c$ 上逐点恒等。最后一项因 $Q_*r(D)=h(D)=Q_*(B_*)$。这还给

$$
                    Q_*^+ r^+=h\restriction X_d^+ .
$$

复合是完全初等图，右因子的自然延长 $r^+$ 本身是否初等不能仅由复合得出。左因子 $Q_*^+$ 按 (5) 一定不完全初等。

(5) 是相对传递模型下界。整个证明没有假设低模型有一张真外图贯穿所有出现的高度。按 (4)，即使一批行图在高一层全都失去完全初等性，它们仍同时承载同一批完整的交换方块。
