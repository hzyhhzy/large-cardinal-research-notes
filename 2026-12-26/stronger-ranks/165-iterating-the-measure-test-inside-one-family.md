# 165　按族内测度递归检验回返

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZF 中用 [07](07-stationary-equations.md) 的两式。先给定一族作用于封闭高度 $\Theta$ 的图 $K$，共同临界点 $d$，首跳集 $S$ 无界。用 $D$ 表示由第一式给出的共同测度。定义

$$
 S^0=S,\qquad
 S^{\alpha+1}
   =\{i(d):i\in K,\ S^\alpha\cap i(d)\in i(D)\},\qquad
 S^\nu=\bigcap_{\alpha<\nu}S^\alpha\quad(\nu\text{ 为非零极限}).
$$

这恰是 [81](81-descent-for-positive-tests.md) 的正集算子从 $S$ 开始的迭代。每一步允许同跳点上的所有图参与。没有给每个跳点选图。

记 $R_\alpha(\Theta)$ 为每给定 $A\subseteq V_\Theta$，有上述无界族保持 $A$，并且 $S^\alpha\ne\varnothing$。于是 $R_1$ 是 [12](12-return-of-the-jump-set.md)。后续条件都是候选加强。下文给出相对下界和若干必要条件，未给出相容性证明。

## 一　局部性

算子单调，故迭代递减，且 $b\in S^\alpha$ 蕴涵 $b\ge\alpha$。若 $b=j(d)\in S^1$，则

$$
       H_j=\{i\restriction V_b:i<j\}
$$

在 $V_b$ 上满足两式，首跳集无界。其导出测度为 $D$。在每个早期跳点处，用作检验的 $i(D)$ 在限制时也完全不变。因而对每个考虑的序数

$$
                      S_{H_j}^\alpha=S^\alpha\cap b.
$$

用 $\alpha\ge b$ 时的空值约定即可。这里的上标只按族内检验计算，没把 $H_j$ 的成员返回当作条件。后者有 [79](79-no-return-of-an-entire-member.md) 的直接反证。

## 二　一张高图同时产生共同测度和任意高的整族延长

设 $b=j(d)$ 由 $j$ 见证属于 $S^{\alpha+1}$，且 $\alpha<d$。则在 $V_\Theta$ 中，对**每个** $X\subseteq V_d$ 都有 $V_d$ 上的族 $L$ 保持 $X$，满足两式，且

$$
                            S_L^\alpha\in D.                       \tag{1}
$$

更精确地，可使同一个 $L$ 在无界多个封闭 $\Gamma<\Theta$ 上有整族延长。即有 $V_\Gamma$ 上满足两式的一族，固定 $d$ 及 $X$ 这个集合，首跳小于 $d$，在 $V_d$ 上的限制组成的族恰为 $L$。还可要求这些图保持 $A\cap V_\Gamma$ 作谓词。

确实在 $b,j(X),j(D)$ 处，用 $H_j$ 证 (1)。取任何更晚的跳点 $\Gamma=k(d)$，用早于 $j$ 的原成员在 $V_\Gamma$ 上的限制证延长条件。它们由第一式固定 $b$ 及 $j(X)$。这是一条在 $(V_\Theta,\in,A)$ 里的断言，所提到的每个 $\Gamma$ 上的图及其满足关系都是该结构里的集合。沿 $j$ 拉回即得。若不在规则中加入 $A$，舍弃最后一项便是纯集合语言的结论。没有从无界多个延长拼出全高的延长。

固定 $\alpha$ 后可用输入标记 $\alpha$ 及任意指定 club，故

$$
 R_{\alpha+1}(\Theta)\ \Longrightarrow\
 V_\Theta\models\mathrm{ZF}+\text{“有无界多个 }d\text{ 满足 }
           R_\alpha(d)\text{ 及 (1) 的共同支撑版本”}.
$$

每个这样的 $d$ 上还由原 $j$ 的截段得到 [10](10-outer-measure.md) 的外图。这里是传递模型蕴涵，未断言理论间绝对严格不可逆。

## 三　可变长度

若改成每次响应有 $S^d\ne\varnothing$，在任一 $b\in S^d$ 处，对每个 $\alpha<d$ 分别取一张见证 $b\in S^{\alpha+1}$ 的 $j$ 作上面的论证。便对所有 $\alpha<d$ 得 (1)，且全用同一 $D$。族 $L$ 可能随 $\alpha$ 改变。

若有 $j$ 见证 $b=j(d)\in S^{d+1}$，则在 $H_j$ 中指数 $d$ 正是它自己的共同临界点。沿 $j$ 拉回得

$$
                    S_L^{\operatorname{crit}(L)}\in D
$$

及同样的无界多整族延长。这与把同一个常量 $d$ 放到低处的指数里有区别，后者因低处族高为 $d$ 会恒为空。

还可把 $b\in S^b$ 当作更强的单点检验。此时每一 $\alpha<b$ 各有见证，不能替换成同一张 $j$ 见证所有层。特别 [81](81-descent-for-positive-tests.md) 已使正集的最小可用第二跳在每一被认可的后继层严格增大。以下另检查这类更强候选面临的限制。
