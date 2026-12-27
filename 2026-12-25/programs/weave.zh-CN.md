# 可见性按各位，封闭条件按首个差异

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[程序](weave.py) · [小图核验](example_weave.py) · [旧版代码](facet.py) · [旧条件失效的原因](listed-boundary.zh-CN.md)

在 [Facet](facet.zh-CN.md) 的两个地方，本来都用第一个有差异的位置决定先后。现在只在临界点及像界检查里保留这个条件。至于能读出哪些旧箭头，必须每个位置都相同或有边。

本文只给出条件推导。没有证明相容或无条件停机。尤其不排除其他方式从局部谓词构造高图表。

## 1. 两条比较

输入 $n$ 使用词宽 $k$，默认 $k=n$。对行号 $\mathbf a,\mathbf h$ 用以下两条比较。

* $\mathbf h\triangleleft\mathbf a$ 表示最左不同位置 $i$ 满足 $h_i\in E[a_i]$。若无不同位置则为假。
* $\mathbf h\sqsubset\mathbf a$ 表示 $\mathbf h\ne\mathbf a$，且每一位都满足 $h_i=a_i$ 或 $h_i\in E[a_i]$。

第一条用于首移点检查。设 $c=u_{\mathbf a}$ 是第 $\mathbf a$ 行箭头第一次移动的点。对较早的旧行 $\mathbf h\triangleleft\mathbf a$，当 $\max\mathbf h<c$，仍要求

$$
u_{\mathbf h}<c,\qquad
x<c\text{ 为旧点}\quad\Longrightarrow\quad f(\mathbf h,x)<c.
$$

第二条用于局部着色。表 $P^{\mathbf a}$ 只有在 $\mathbf h\sqsubset\mathbf a$ 时才能显示第 $\mathbf h$ 行的箭头。其余规则及所有有限集合记号照 [Facet 第 2 节](facet.zh-CN.md)。

## 2. 对应理论

固定正整数 $k$。在带 $k+2$ 元谓词 $J$ 的 ZF 中允许 $J$ 用于分离和替代。$J(\mathbf a,x,y)$ 表示 $j_{\mathbf a}(x)=y$，索引必须是长 $k$ 的序数词，非法索引处取假。对序数词，$\triangleleft$ 为通常字典序，$\sqsubset$ 为逐位不大于且至少一位严格较小。用 $J_{\sqsubset\mathbf a}$ 表示只取满足第二条的行。公理 $T_k$ 要求

1. $j_{\mathbf a}$ 是 $(V,\in,J_{\sqsubset\mathbf a})$ 非平凡初等自图，按每个固定公式给一个公理模式。
2. 临界点 $\kappa_{\mathbf a}>\max\mathbf a$。
3. 若 $\mathbf h\triangleleft\mathbf a$ 且 $\max\mathbf h<\kappa_{\mathbf a}$，则

   $$
   \kappa_{\mathbf h}<\kappa_{\mathbf a},\qquad
   j_{\mathbf h}[\kappa_{\mathbf a}]\subseteq\kappa_{\mathbf a}.
   $$

$T_1$ 就是 [Prism](prism.zh-CN.md) 的理论。令 $T_*$ 同时含所有固定标准宽度的版本，要求 $J^{k+1}(0,\mathbf a,x,y)$ 与 $J^k(\mathbf a,x,y)$ 一致。允许混用有限多个谓词的分离和替代。

每行 $\mathbf a$ 能看见的序数词集合包含在 $\prod_{i<k}(a_i+1)$ 中。按第三条，这些词的临界点都在 $\kappa_{\mathbf a}$ 之下。由 [Prism 第 6 节](prism.zh-CN.md) 的封闭性，它们甚至有共同的严格小于该点的界。以 $\mathbf a=(1,0)$ 为例，能看见的序数词只有 $(0,0)$。公理仍要求每个 $\alpha<\kappa_{(1,0)}$ 满足 $j_{(0,\alpha)}$ 对这个高度的像界。这样的像界本身没有把整段 $\alpha$ 的图变成 $j_{(1,0)}$ 要保持的谓词。

## 3. 从公理到图，再从图读回

正向取样仍把真集合组成的行号 $\mathbf a$ 解释为秩词 $\rho(\mathbf a)$，取 $F(\mathbf a,x)=j_{\rho(\mathbf a)}(x)$。最左差异是一条成员边时，秩词在字典序中严格提前，公理 3 保证所需像界。当每一位都相等或向下连边，至少一位有边时，秩词逐位不大于且至少一位严格较小。这恰好给出公理 1 要求的局部箭头可定义性。参数 $a_i$ 的秩均在相应临界点之下，会被逐个固定。局部真色因而逐轮保持。按 [Facet 第 3 节](facet.zh-CN.md) 的取样，各次只涉及有限个端点及记录，首见证和行高条件不变。

反向从无界多个输入恢复 $W$。全图表、首位、逐槽替换运算和对角线复制与原规则完全相同。这些部分不使用旧理论的相容性。它们直接给出含箭头谓词的分离和替代。对一个固定旧词，局部颜色仍允许逐槽替换，对其可见的箭头谓词给出完整初等性。将行号限制为序数词，得到的恰好是 $J_{\sqsubset\mathbf a}$。首移点的序数行等式得到临界点，第一条比较逐行给出公理 3。故 $W\models T_k$。

当词宽随输入增加，补前导零不改变两条比较。对固定 $k$，只用最后 $k+2$ 个槽的记录，任何中点均可按整条记录换成首个见证，仍满足年龄界。对角线保留所有前导零数目的颜色，故可直接做该固定宽度所需的有界复制。这样的回读对所有标准宽度相容，给出 $W\models T_*$。详见 [Facet 第 4 节](facet.zh-CN.md)。

令 $D_k(n)$ 为固定宽度的最小图长，$D(n)=D_n(n)$，由[有限停机记录](vault.zh-CN.md)有

$$
\begin{aligned}
D_k\text{ 处处有定义}&\iff T_k\text{ 对具体停机断言可靠},\\
D\text{ 处处有定义}&\iff T_*\text{ 对具体停机断言可靠}.
\end{aligned}
$$

有无界多个输入有解即可。此时相应函数最终严格超过对应理论加上全部真 $\Pi^0_1$ 句可证全的每个确定性程序。

## 4. 每多一位得到前一版的传递模型

在 $T_{k+1}$ 中取 $\mathbf a=(1,0,\ldots,0)$ 以及 $\theta=\kappa_{\mathbf a}$。对所有来自 $\theta^k$ 的词 $\mathbf h$，有 $(0,\mathbf h)\triangleleft\mathbf a$，故由公理 3

$$
\kappa_{(0,\mathbf h)}<\theta,\qquad j_{(0,\mathbf h)}[V_\theta]\subseteq V_\theta.
$$

在 $V_\theta$ 中解释 $J'(\mathbf h,x,y)=J(0,\mathbf h,x,y)$。对这些行，$\sqsubset$ 的所有前驱也都以 0 起头，删除首位后就是原宽度较早的可见词。对每个内部公式码的初等性按 [Prism 第 6 节](prism.zh-CN.md) 验证。具体地，对每条行、每个公式码，可在 $\theta$ 下找任意高的不动高度，将其带可见谓词的满足关系同时正确反射到这个高度。用到的公式码及所有子公式都在集合结构里处理。前面各图在 $\theta$ 下的像界保证了这个构造在 $\theta$ 内完成。由此

$$
(V_\theta,\in,J')\models T_k .
$$

此处只使用了 $j_{\mathbf a}$ 临界点的封闭性。关于第 $(0,\mathbf h)$ 行初等性的论证用那一行自己保持的谓词即可，无须 $j_{\mathbf a}$ 保持整个 $J'$。这是读回无界多图的联合表时的关键区别。$T_{k+1}$ 能在这个模型上完成 $D_k$ 的任意有限取样，所以证明 $D_k$ 总停机。故若对应的高版搜索总停机，$D_{k+1}$ 最终严格超过 $D_k$，默认版 $D$ 最终严格超过每个固定宽度。

## 5. 小图

固定宽度的第一项仍是 $2^k+3$。 [Facet 第 6 节](facet.zh-CN.md) 的下界只用首移点次序及对角线覆盖。前者仍按第一条比较，后者未改。给出的样本在每个旧点均原地不动，所以对局部表可见性没有额外要求。 [小图脚本](example_weave.py) 检查 $k=1,2$ 的原样本和各一个负例。
