# 127　能对实际应用封闭的最大族，以及改用别种全运算的障碍

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[126](126-the-exact-domain-of-application.zh-CN.md) 的 A、分量和应用公式

$$
               f\star g=\bigcup_{X,\ g\restriction X\in A}
                                      f(g\restriction X),
                         \qquad X\in A .
$$

称某次应用完整，意为其域等于整个 A。

## 一　只检验两次应用

**定理。** 对任意 $f:A\prec A$，下列三项等价。

1. f 固定全部共同基数。
2. $f\star f$ 完整，且 $(f\star f)\star f$ 完整。
3. 有一族包含 f 的初等自图，对其中任意两图，应用都完整且仍在该族中。

由此可见存在唯一的最大这样的族。它在普通复合与应用两种运算下正好同构于 $V_d$ 的全部初等自图。

证明取 $f=(u,F)$。若 $F=\mathrm{id}$，所有此类图组成的族由 126 有

$$
                 (u,\mathrm{id})\star(v,\mathrm{id})
                              =(u\cdot v,\mathrm{id}).
$$

故第一项推出第三项，第三项推出第二项显然。

反向设 $F\ne\mathrm{id}$。若 $u\ne\mathrm{id}$，则 $B(f)=d$，自应用的域仅使用 $F[\eta]$ 中的共同基数，已漏掉首个被移动的位置。

若 $u=\mathrm{id}$，设 i 是 F 的首动位置。只须考虑 $h=f\star f$ 已经完整的情形。由 126 式 (3)，h 的高分量 H 固定 $F(i)$ 以下的全部下标，并把 $F(i)$ 送到 $F(F(i))>F(i)$。所以 $F(i)\notin H[\eta]$。又 $H(i)=i$，因 $i<F(i)$。于是 $h\star f$ 所能使用的共同基数的位置集合为

$$
                        H[\eta]\cup[0,i],
$$

仍漏掉 $F(i)$。由 126，该应用不完整。这就证明第二项必推出第一项。

## 二　连普通复合所需的方程也未必能解

设 $\eta\ge\omega^{\omega+1}$ 或 $\eta=\infty$。即使不采用上述限制图并公式，也不可能在**全部**初等自图上给出一个全运算 $f\diamond g$，使

$$
                    (f\diamond g)\circ f=f\circ g
\tag{1}
$$

恒成立。

取[122 式 (1)](122-first-nonunique-lift-and-the-whole-order-factor.zh-CN.md) 的整块分解。令 f、g 的低分量均为恒等。它们在整块下标上的严格增映射分别为 a、b，定义为

$$
 \begin{array}{lll}
       a(0)=0,&a(1)=1,&a(n)=n+2\quad(2\le n<\omega),\\
       b(0)=0,&&b(n)=n+1\quad(1\le n<\omega).
 \end{array}
$$

在所有无限下标上均取恒等。两者都产生真正的初等自图。若 (1) 有解，读出左因子在整块下标上的严格增映射 h，就须有

$$
                  h(1)=a(b(1))=4,\qquad h(4)=a(b(2))=5 .
$$

这不可能。因而在这些高度，要求整个初等图空间都具有与普通复合相容的应用，已经有一个完全明确的反例。

第一节针对实际应用，任何含额外高分量的封闭族都排除。第二节只排除在全体图上的任意代替运算，不妨碍某些真子族另外携带满足 (1) 的抽象运算。
