# 97　一列可同时给出的低图能产生什么

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**更新。** 本篇含实际共尾选取的假设已被[第 104 篇](104-no-listed-rows.zh-CN.md)反证，以下只保留当时推导。

[第 96 篇](96-class-extension.zh-CN.md)能够把任意一个低处自图扩充为整个宇宙的自嵌入。要把临界点的像也真正推过任意给定的序数，下面只再用同一输入的一次取图。这里在无选择环境中把这个可同时取图的条件明确列出，不声称它是前提的自动推论。

## 97.1　单次取图的条件

令 $L_{\rm row}(\lambda)$ 表示 $L(\lambda)$，并且对每个 $A\subseteq V_\lambda$ 和闭无界 $C\subseteq\lambda$，能得到一个无界 $I\subseteq\lambda$ 及一张实际存在的表

$$
\langle j_i:i\in I\rangle,\qquad
j_i:(V_\lambda,\in,A)\longrightarrow(V_\lambda,\in,A),\qquad
\operatorname{crit}(j_i)=\kappa\in C,\quad j_i(\kappa)=i.
$$

表中的图都初等。只要这张表存在，不指定它与 $L$ 中某份支持的关系。也不要求它在所有输入上有统一选择函数。

## 97.2　同一临界点的像在全宇宙无界

把 $A$、$I$ 和关系 $j_i(x)=y$ 合成一个低谓词 $P\subseteq V_\lambda$，再作一次第 96 篇的延伸。于是有类 $A^*$ 和一张类关系 $U$，其定义域下标是无界序数类 $I^*$。各行是实际的类初等嵌入

$$
U_i:(V,\in,A^*)\longrightarrow(V,\in,A^*),\qquad
\operatorname{crit}(U_i)=\kappa,\quad U_i(\kappa)=i\quad (i\in I^*).
$$

验证各个公式的保持性时，每次对**全部行**写一个全称断言，随初等包含带到整个宇宙。$I^*$ 的无界性也是同样传递的单个一阶断言。

所以 $\kappa$ 是真正的 $A^*$-super Reinhardt 点。此处的标准术语见 [Cutolo，Definition 2.1.7](https://www.fedoa.unina.it/11570/1/cutolo_raffaella_29.pdf#page=14)。取 $A$ 为空即知这类超 Reinhardt 点在 $\lambda$ 内平稳。$A^*$ 并非预先给定的任意高类。

## 97.3　高处还有无界多个同类点

固定任一行 $u=U_i$。把整张类关系 $U$ 的有界截段沿 $u$ 搬运后取并，得到

$$
u^+(U)=\bigcup_{\alpha\in{\rm Ord}}u(U\cap V_\alpha).
$$

同样处理 $A^*$。则 $u$ 也是从 $(V,\in,U,A^*)$ 到 $(V,\in,u^+(U),u^+(A^*))$ 的初等嵌入。可对任一有限公式表先取反射高度，再在它的像高度读回。这些像高度在全部序数中无界，对每层的公式和子公式逐一比较即可。用到的类反射由类替换给见证秩界，无需类选择。又 $u^+(A^*)=A^*$。所以 $u^+(U)$ 见证 $i=u(\kappa)$ 本身也是 $A^*$-super Reinhardt 点。$i$ 可任意高，故得到同一 $A^*$ 下真类多个这种点。

## 97.4　同时选取所不能覆盖的范围

即使某张表在无界多个下标都有图，也不能要求每一行保持整张表。整张表已经唯一确定共同临界点 $\kappa$，而每行都移动它。也不能把各行自动解释为彼此交换，或从它们在某一秩以下的相同作用推出各自保留另一行的所有超滤。

现有结论只说在有这种同输入的表时，能得到上述更强的类嵌入。尚未证明该附加条件相容，也未证明没有它时不能通过其他方法得到相同结论。
