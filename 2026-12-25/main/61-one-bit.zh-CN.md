# 61　用一次二色判断给出新的强度跳跃

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

前篇用大宇宙的真值关系。本篇的新增规则只有一个任意的二色函数。这个改变能给出[第 60 篇](60-ambient-truth.zh-CN.md)整条候选公理的传递秩模型。

## 一　规则

对封闭高度 $L$，任意给

$$
c:\{(v,X): v<L,\ X\subseteq V_v\}\longrightarrow\{0,1\}.
$$

采用[第 56 篇](56-many-dictionaries.zh-CN.md)的多行作用表，每行对带 $c$ 和全部先前记录的结构初等。各行的高度列 $r^\xi$ 在 $L$ 共尾，首项大于行号 $\xi$，$D_\xi=\{i:r_i^\xi=i\}$ 平稳。要求对这份 $c$ 可以找到这样一张表和 $\lambda\in D_0$，满足

$$
\boxed{
\forall X\subseteq V_\lambda\ \forall\xi<\lambda\
\exists\alpha\in D_\xi\cap\lambda\quad
c(\lambda,X)=c(\alpha,X\cap V_\alpha).
}
$$

各行可选不同的 $\alpha$，同一行对不同的 $X$ 也可用不同的 $\alpha$。没有要求对所有 $c$ 同时给出一张选择表。将这条性质记为 $B(L)$。

## 二　颜色容纳任意大宇宙谓词

给定 $Q\subseteq V_L$。在大宇宙 $(V_L,\in,Q)$ 中把[第 60 篇](60-ambient-truth.zh-CN.md)的普通测试换成带 $Q$ 的测试，使用对应的真实满足关系 $\mathrm{Tr}^Q$。$B(L)$ 给出这一版的整张表。

具体做法是把 $\varphi_m(v,X,Q)$ 的代码 $m$ 和任意 $X\subseteq V_v$ 按两种标记打包成 $Y\subseteq V_v$。例如在 $v$ 为不可数极限时取

$$
Y=\{\langle 0,m\rangle\}\ \cup\
\{\langle 1,x\rangle:x\in X\}.
$$

颜色 $c(v,Y)=1$ 当且仅当对应的 $\varphi_m(v,X,Q)$ 在 $(V_L,\in,Q)$ 中为真。所有无效输入可填零。打包与截断到任一封闭高度相容。故方框给出第 60 篇需要的整套反射。

$Q$ 与 $\mathrm{Tr}^Q$ 在 $(V_L,\in,c)$ 中都可定义。要读取指定公式和一组赋值，取足够大的极限高度，把赋值打包为可恢复的单点输入，用一个忽略高度的测试公式询问即可。代码转换是固定的语法操作。因此作用图在扩展语言里也初等。反向只要令 $Q$ 编码给定的 $c$，测试二色值为 0 或 1 的相应公式即可。两种写法等价。

## 三　得到上一整条公理

令 $A_{60}(a)$ 表示第 60 篇在高度 $a$ 的完整条件。给定任意 $R\subseteq V_L$，使用第二节，令 $Q$ 同时编码 $R$ 和 $(V_L,\in,R)$ 的真值关系。所获各行在带 $\mathrm{Tr}^R$ 的语言中初等。不动下标集为 $D_\xi$，所取高度为 $\lambda$。

记 $E^{L,R}(v,S)$ 表示第 60 篇的 $E^L$ 允许测试包含 $R$ 的公式。现在这是 $(V_L,\in,Q)$ 的**一个**普通公式。令 $\mathcal D=(D_\xi\cap\lambda:\xi<\lambda)$。应用第二节同色反射到以下真句

$$
\forall\xi<\lambda\quad E^{L,R}(\lambda,\mathcal D_\xi).
$$

联合记录可以在 $V_\lambda$ 用带行号的谓词表示。取第零行，得到 $\mu\in D_0\cap\lambda$，使得对所有 $\xi<\mu$，

$$
E^{L,R}(\mu,D_\xi\cap\mu).
$$


把各行截到 $\lambda$。精确地说，对 $\xi<\lambda$ 及 $f\in\operatorname{Inc}(\lambda)$，把 $f$ 从 $\lambda$ 起延长为恒等，再将原作用图限制到 $V_\lambda$。因 $D_\xi\cap\lambda$ 无界，$r^\xi[\lambda]$ 包含在 $\lambda$ 中且共尾。故新图的值仍落在 $V_\lambda$。它不一定固定序数 $\lambda$，但 $V_\lambda$ 是各 $V_{r^\xi_i}$（$i<\lambda$）的共尾并。按[第 54 篇第二节](54-single-dictionary.zh-CN.md)，这些秩段在带 $Q$ 和先前记录的结构中都初等，故 $V_\lambda$ 也初等。先前各行的[有界记录](15-bounded-support.zh-CN.md)直接截断即可，因为任意低处查表只涉及一个小于 $\lambda$ 的下标初段。

由初等性，$\mathrm{Tr}^R\cap V_\lambda$ 是 $(V_\lambda,\in,R\cap V_\lambda)$ 的真实满足关系。对 $\mu$ 及任意 $X\subseteq V_\mu$ 和 $\alpha<\mu$，在 $V_L$ 测试 $\mu,X$ 和 $\alpha,X\cap V_\alpha$ 的带 $R$ 公式，答案都与在 $V_\lambda$ 中相同。因此 $\mu$ 是截短后第 60 篇所需的反射高度。原来 $D_\xi\cap\lambda$ 的平稳性也保留下来。这就证明了

$$
A_{60}^{R\cap V_\lambda}(\lambda).
$$

还可以指定任意闭无界集 $C\subseteq L$，将它一并记在 $Q$ 里。第一行的 $V_{r^0_0}\prec(V_L,\in,Q)$ 保证 $C$ 在 $r^0_0$ 以下无界，故 $r^0_0\in C$。第一行能把 $r^0_0$ 送到 $\lambda$，且保留 $C$，故 $\lambda\in C$。这里所用的 $\lambda$ 及整张表可以随 $R,C$ 改变。特别有

$$
\boxed{ B(L)\ \Longrightarrow\
V_L\models\mathrm{ZF}+\text{“满足 }A_{60}\text{ 的高度无界”}. }
$$

从外面看，甚至给定任意 $R\subseteq V_L$，其截断满足带参数版本的高度也平稳。

## 四　界限

两层实际真值关系由不同的谓词提供。没有在同一层里定义本层带真值谓词的真值。这一模型下降严格比较候选理论的要求，却没有给出 $B$ 本身的相容性。尤其不能从“每种颜色分别有解”改为“有函数同时给每种颜色挑出一项解”，[第 36 篇](36-UR-no.zh-CN.md)所用的选择障碍对这种改写仍有效。
