# 有界种子底集包含不能普遍推出普通值域包含

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在原始 I0 系统用 [54](54-hull-and-local-roots.md)、[80](80-bounded-mutual-obstruction.md)、[87](87-successor-comparison.md)、[极限模型 63](../limit-models/63-finite-range-division.md)。$i=J|V_\lambda$，$i_1=i\cdot i$。本稿给出低图反例，特别是两个同方根复合的反例。不声称所构造的低图有 $N$ 内的真提升。

## 1. 起点上的反例

令 $h=i_1\cdot i$。有

$$
                h(\kappa_1)\notin i[\lambda] .                   \tag{1}
$$

按 ad 63 式 (3)，$h[\lambda]\cap i[\lambda]=i^{\circ2}[\lambda]$。又 $h\circ i_1=i^{\circ2}$，而 $\kappa_1$ 是 $i_1$ 的临界点，不在其值域，故有 (1)。

对任意足够大的 $\eta<\lambda$，可取 $w\in B(i)$ 满足

$$
       w^+:X\to X\text{ 初等},\qquad
                 w\cdot w=i_2,\qquad w|V_\eta=h|V_\eta .           \tag{2}
$$

事实上有高因子 $e:L(B(i))\to M$ 满足 $eb_i=J$，由 [60 §2](60-finite-powers.md)；它逐点固定 $B(i)$。参数 $i_2=i^+(i_1)$ 在 $B(i)$ 内，$h|V_\eta\in V_\lambda$ 也在其中。在 $M$ 里用 $h$ 见证 (2) 的初等性、临界列共尾、平方和低秩要求，暂不提 $w\in B(i)$。沿 $e$ 反映得到 $L(B(i))$ 中的见证，低图 $w\in B(i)$。它在 $B(i)$ 上的初等性传到 $X$，因为 $B(i)\prec X$，且对每个固定公式，保持该公式的要求是以 $w$ 为参数的底集一阶断言。平方和临界列在两处计算相同。

取 $\eta>\kappa_1$，令 $p=w\circ i$。由 80 式 (3)，

$$
        B(p)= B(w)\cap B(i)\subseteq B(i),\qquad
                 p(\kappa)=h(\kappa_1)\notin i[\lambda].         \tag{3}
$$

这个包含严格，因为 $w$ 在 $B(i)$ 中却不在 $B(w)$ 中。故即使 $b_p$ 在 $\nu$ 以下逐点不小于 $b_i$（由 87），也不能普遍断言存在低图 $d$ 满足 $p=i\circ d$。

还有一个基数下界。在 $M$ 中令

$$
    C=\{t(\kappa):t^+:X\to X\text{ 是 I1 见证},\
              t\cdot t=i_1,\ \operatorname{crit}t<\kappa,\
                    \kappa_1<t(\kappa)<\kappa_2\}.
$$

$J(C)$ 含 $h(\kappa_1)$，因 $h\cdot h=i_2$，$\kappa_2<h(\kappa_1)<\kappa_3$。若 $|C|<\kappa$，便有 $J(C)=J[C]$，违背 (1)。故 $|C|\ge\kappa$。相同结论可将起点换成任意 $J_n$。

## 2. 首次极限上同一平方的两个根

记 $a=x_0,b=x_1$，$k$ 暂指 $k|Y$，有

$$
                      b(a(\kappa_1))\notin a[\lambda_*].          \tag{4}
$$

在原始高度，$i_1(h(\kappa_1))$ 不在 $h[\lambda]$。否则该值在 $h[\lambda]\cap i_1[\lambda]=i^{\circ2}[\lambda]$ 中，由 ad 63 的同高度交。因 $i^{\circ2}=i_1\circ i$，消去 $i_1$，违背 (1)。将这一不属于值域的断言沿 $I_2$ 搬运，用 $I_2(h)=a,\ I_2(i_1)=b,\ I_2(\kappa_1)=\kappa_1$，即得 (4)。

由 54 §§3–4，对任意 $\eta$ 满足 $a(\kappa_1)<\eta<\lambda_*$，存在 $w\in R_\omega$ 满足

$$
                   w^+:X_*\to X_*\text{ 初等},\qquad
            w\cdot w=k,\qquad w|V_\eta^P=b|V_\eta^P .
$$

这里只需弱的初等性结论，也可直接用 [55 式 (1)](55-bounded-seed-factors.md) 的 $q_\omega:L(R_\omega)\to P$ 逐点固定 $R_\omega$，按 §1 作反射。参数 $k=I_0(i)$，$b|V_\eta^P\in Y$，故皆可用。

有 $w\in B(a)$，由 [58](58-exact-bounded-intersection.md)。于是 $p=w\circ a$ 满足

$$
 \begin{gathered}
          w\cdot w=a\cdot a=k,\qquad
                \operatorname{crit}w=\kappa_1>\kappa_0=\operatorname{crit}a,\\
           B(p)=B(w)\cap B(a)\subsetneq B(a),\qquad
                      p(\kappa_1)\notin a[\lambda_*].
 \end{gathered}                                                    \tag{5}
$$

其中 $w\notin a^+[X_*]$，否则 $w^+$ 把 $a^+[X_*]$ 送入自身。$p\cdot k=k_2$，但 $p\cdot p\ne k^{\circ2}$，否则 (5) 违反 87 式 (4)。这说明 85 的有序根组里，若只保留各根有相同平方，且复合的底集等于各个底集的交，仍不足以得到该值域判据。这里根的次序也与 85 的约定相反。

对任意 $j<l$，也有 $x_l(x_j(\kappa_l))\notin x_j[\lambda_*]$，因为可用有限删除嵌入把 (4) 的两个下标送到 $j,l$。令 $w$ 逼近 $x_l$ 即得对应的 (5)。
