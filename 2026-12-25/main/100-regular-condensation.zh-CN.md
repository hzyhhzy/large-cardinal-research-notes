# 100　正则 Berkeley 已经够用，临界点不必落在凝聚用的闭无界集中

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

在 $T^-$（去掉幂集而保留完整收集的 ZF）内，设 $\lambda$ 是正则 Berkeley，且 $V_\lambda$ 存在。即使 $\mathcal P(\lambda)$ 本身未必是集合，对于每一份 $A\subseteq V_\lambda$ 仍有

$$
\exists Y\subseteq\lambda\quad Y\notin L(V_\lambda,A).
$$

这里 $L(V_\lambda,A)$ 按[第 97 篇](97-constructible-tail.zh-CN.md)从传递底集 $V_\lambda$ 出发，以 $A$ 作谓词。这个结论不需要把正则 Berkeley 提升到 club Berkeley。

## 1. 两个可以分开的高度

首先 $B(\lambda)$ 成立。若一个秩低于 $\lambda$ 的集合共尾映到 $\lambda$，由正则性，用像中每项的序号就能得到到 $\lambda$ 的满射。令自图固定该满射并令临界点高于其定义域的秩，按[第 92 篇](92-bounded-witnesses.zh-CN.md)的方法保持有关的秩函数。每个输入不动，迫使 $\lambda$ 逐点不动，矛盾。

在传递集上用一次 Berkeley，固定 $\lambda,V_\lambda,A$ 后限制，得非平凡初等 $q:V_\lambda\to V_\lambda$ 且 $q^+(A)=A$。对应用尾项 $Q_n=q^n\cdot q$ 定义

$$
Y=\{\langle n,\alpha\rangle:n<\omega,\ \alpha<\lambda,\ Q_n(\alpha)=\alpha\}.
$$

按最大坐标再按字典序配对。每个不可数初始序数都对这种配对与解码封闭。

反设 $Y\in L(V_\lambda,A)$。固定一个足够高的构造层，并**固定一份 $Y$ 的具体有限定义树**，其中的低参数合为 $x\in V_\lambda$，阶段号等另记为有限多个序数。存在这样的有限树可按阶段归纳证明。每个后继定义只能用有限多个已经有树的参数，有限次合并即可。

按[第 97 篇第二节](97-constructible-tail.zh-CN.md)的见证层号和见证输入秩取界，得到无界多个 $c<\lambda$，满足

$$
Y\cap c\in L_\xi(V_c,A\cap V_c)\qquad(\xi<\lambda).
$$

在构造子结构时，把刚才的有限树及其全部参数作为指定常量加入。由第 97 篇第三节的塌缩，给 $Y\cap c$ 的定义仍是同一棵树，其序数参数变为若干低于 $\lambda$ 的序数，而低参数仍是 $x$，只要 $x\in V_c$。这里选 $c$ 只需 $B(\lambda)$ 及 $V_\lambda$ 存在。

另取保持 $q$ 作为谓词的 $p:V_\lambda\to V_\lambda$，使

$$
h=\operatorname{crit}(p)>
 \max\{\operatorname{rank}(x)+\omega,\ \sup_n q^n(\operatorname{crit}(q))\}.
$$

这只须再用一次 Berkeley 固定 $q,\lambda,V_\lambda$ 等。取上段一个 $c>h$。因此在 $V_\lambda$ 中，$Y\cap h$ 可由 $x$、$A\cap V_c$ 和有限多个小于 $\lambda$ 的序数（包括 $h,c$）唯一定义。构造层和计算都在 $V_\lambda$ 内，因为 $B(\lambda)$ 保证 $V_\lambda\models\mathrm{ZF}$，且 $c,\xi<\lambda$。两处分别用 $h$ 和 $c$，不需要 $h$ 对构造层作凝聚，也不需要 $q[h]\subseteq h$。

## 2. 一项尾图已足够

取充分大的 $m$ 使 $Q_m$ 固定上述序数，应用尾列最终固定每个序数见[第 83 篇](83-synchronous-tails.zh-CN.md)。$Q_m$ 保持 $A$ 作谓词，故固定 $A\cap V_c$。$p$ 仍保持 $Q_m$，并且 $\operatorname{crit}(Q_m)<h$。在 $V_\lambda$ 中把上节的定义做成 $V_h$ 上的函数，输入任意低参数，无唯一解处填空。该函数被 $Q_m$ 固定。代入 $x$，再读第 $m$ 行，给出

$$
\operatorname{Fix}(Q_m)\cap h
 \in \{Q_m(f)(z): f\in V_\lambda,\ z\in V_h,\
                       Q_m(f)(z)\text{ 有定义}\}.
$$

这里用到这个集合对唯一可定义运算封闭，见[第 96 篇第一节](96-escaping-graphs.zh-CN.md)。由[第 87 篇](87-separating-subsets.zh-CN.md)应用于 $Q_m,p$ 得到矛盾。

同一证明表明每张这样的 $q$ 所给的 $Y$ 都满足结论。额外的 club 假设在原证明中还能产生**平稳多个**局部非可定义性见证，本篇只需要无界多个。

## 3. 对第一处幂集失败的含义

对于普通 Berkeley，只要有 $\mathcal P(\lambda)$，[第 99 篇](99-powers-of-ordinals.zh-CN.md)已给出更一般的名单结论。本篇特别涵盖 $\lambda$ 正则、$V_\lambda$ 为集合、但 $\lambda$ 本身已是没有幂集的第一个序数的情形。两项证明都没有导出这些弱公理加 Berkeley 的矛盾。
