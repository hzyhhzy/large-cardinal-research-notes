# 133　一族平稳两式给出任意高一层谓词的传递模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇回到真正秩段，和[128](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md) 的并结构应用反例不同。只假设封闭高度 $\Lambda$ 上有一个 [07](../stronger-ranks/07-stationary-equations.md) 两式族 K，共同临界点 d，首跳集 S 平稳。用 U 表示其共同正规测度。令

$$
       X=V_{d+1},\qquad
       \mathscr W_d=\{B:B\text{ 是 d 上的超滤，且 }
                             {}^dd/B\text{ 按模 B 比较为良序}\}.
$$

全部在 $V_\Lambda$ 中计算。U 属于 $\mathscr W_d$，因为其函数商按种子求值嵌入序数。记

$$
                       W=(\operatorname{HOD}_{X\cup\mathscr W_d})^{V_\Lambda}.
$$

下标的确切含义在第一节说明。

**定理。** W 是高度 $\Lambda$ 的传递 ZF 集合模型，含实际的 X、$\mathscr W_d$ 和 U。它满足以下规则。

给定任意 $D\subseteq X$、任意 $Y\in U$，存在一整个 $V_d$ 上的两式族 R，共同临界点 a，首跳集 T，满足

1. $\{a\}\cup T\subseteq Y$，且 T 在 d 中无界。令 $T_0=T$，$T_{\alpha+1}=T\cap\operatorname{Lim}(T_\alpha)$，极限处取交，则所有 $\alpha<d$ 的 $T_\alpha$ 都无界。
2. 每个 $u\in R$ 的不动序数集 $F_u=\{\xi<d:u(\xi)=\xi\}$ 都在 U 中。
3. 对每个 $u\in R$，其自然延长

$$
                         u^+(Z)=\bigcup_{\alpha<d}u(Z\cap V_\alpha)
                                       \qquad(Z\in X)
$$

满足 $\boxed{\quad u^+:(X,\in,D)\prec(X,\in,D).\quad}$

这里 D 可为 W 中任意一个比原来 $V_d$ 的谓词高一层的谓词。第一项没有说同一个 T 平稳。首跳的全部导数无界、任给大集后可选不同的 R，与单族平稳须分开。

## 一　模型和参数

在 $V_\Lambda$ 中允许从有限个序数及 $X\cup\mathscr W_d$ 中有限多个元素作定义，并取遗传地能如此定义的对象。这个类在 $V_\Lambda$ 内从 d 可定义。具体地，检验在某一 $V_\xi$ 中由给定有限参数唯一刻画即可。按反射，整个 $V_\Lambda$ 中的唯一定义在某一层也成立。反向将层号作为额外序数参数即可。

$X\cup\mathscr W_d$ 传递，因为 $\mathscr W_d$ 的每个成员都是由 d 的子集组成的。故这些允许的元素都在 W 中。两个集合 $X,\mathscr W_d$ 本身又从 d 唯一定义，故也在 W 中。W 满足 ZF 的通常相对 HOD 论证在这里不涉及良序允许的低参数。给定 W 的有限个参数，相对 W 定义的分离集、替换像以及某个集合在 W 内的幂集，先在 $V_\Lambda$ 中由这些参数及 d 得到，因其成员都已遗传地合格，仍属 W。其他集合公理同理，且 W 含全部低于 $\Lambda$ 的序数。实际的 d 封闭性、U 的正规性和完备性在 W 中保留。

## 二　使整批较早图固定高处的额外谓词

取一个首跳 $b=h(d)$，其中 h 属于 K，并且 S 的各阶导数在 b 以下都无界，只要求导数下标低于 b。这样的 b 存在，见 [07 的对角交论证](../stronger-ranks/07-stationary-equations.md)。具体地，每级导数为 S 与此前指定的各个聚点 club 的交，取这些明确给出的 club 的对角交即可。没有为每个平稳集挑选一个 club。

固定 $D\subseteq X$ 属于 W。其在 $V_\Lambda$ 的定义只用了有限个 $x\in X$、$B\in\mathscr W_d$ 及序数。要使较早图固定 $h(D)$，分别处理这些参数。

* 对 $i<h$，有 $i(h(x))=h(x)$，也有 $i(b)=b$，均由第一式。
* 对每个所用 B，把 $h(\rho_d(B))$ 加入待固定序数列。这里 $\rho$ 为[原秩比较引理](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) 第三节的超滤秩。若一张 $V_\Lambda$ 自图固定 b 并固定此序数，它就固定 $h(B)$，因为移动这样的超滤会严格提高其秩。
* 将原定义的所有序数参数的 h 像也加入同一有限列。

较早图族可由 $V_\Lambda$ 中某个低秩域编号。事实上[09 第一节](../stronger-ranks/09-external-coding.md) 的下一跳标签 $(c,i\restriction V_c)$ 全在 $V_b$ 中，因为 b 是 S 的聚点。由[131 第二节](../stronger-ranks/131-finite-left-application-stabilizes-the-entire-family.md)，有一个较早图的有限普通复合 w，允许恒等，使每张

$$
                              q_i=w\cdot i\qquad(i<h)
$$

都固定所给有限序数。它们仍然固定 b 和各 $h(x)$，因为 i 和 w 都固定这些对象，且 $q_iw=wi$。因此它们都固定 $h(D)$。这里仅要求固定给定谓词的一套有限定义参数，并未选取所有 D 的定义表。

## 三　保持首跳、支撑和两式

这些 $q_i$ 的共同临界点为 $w(d)<b$，首跳为 $w(i(d))$。由于 w 的每个字母固定所有更晚的原首跳，新首跳集包含 $S\cap b$ 的某个尾部。故各阶导数在 b 中仍无界。第一式沿 w 搬运原先图的有界限制即可，第二式由左自分配得到。这些结论也都适用于限制到 $V_b$ 的图族，因为各图固定 b。它们在 $V_{b+1}$ 上的限制正是其 $V_b$ 限制的自然延长，这由 b 以下的序数像共尾及逐段取并可见。

对 $Y\in U$，有 $d\in h(Y)$。各 $i<h$ 固定 $h(Y)$，故 $w(d)$ 和全部 $w(i(d))$ 都在 $h(Y)$。又每个 $i<h$ 都有 $F_i\cap b\in h(U)$，证明见[76 第三节](76-one-measure-on-all-responding-families.zh-CN.md)。w 的有限个字母及 i 的公共不动点仍为 $q_i$ 的不动点，故 $F_{q_i}\cap b\in h(U)$。于是高处结论对 $b,h(D),h(Y),h(U)$ 全部成立。沿 h 反射得 $V_\Lambda$ 中关于 $d,D,Y,U$ 的所需族 R。

## 四　把整族放入 W

不能只因单张低图在 W 中，就直接断言整个族在 W 中。这里第二式给出了关键编码。按 09，对 $u\in R$ 取其首跳之后的下一个首跳 c。标签 $(c,u\restriction V_c)$ 唯一决定 u，因为从 c 到更迟首跳的转移保持 u 作谓词。把所有标签及它们在 $V_d$ 上的求值关系用有限标签合并为一个 $V_d$ 的子集。此码属于 $X\subset W$。在 W 内由码逐个复原各张图，取值域得到原来的整个 R。无需选择每个跳点的一个代表。

W 含全部实际 $V_{d+1}$，又含 D，故 $u^+$ 的定义、其在带谓词结构上的初等性及低图的两式检验都绝对。各阶导数和不动序数集的检验也绝对。于是 W 确实满足开头的统一规则。
