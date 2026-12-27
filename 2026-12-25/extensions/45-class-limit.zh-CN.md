# 45　有向覆盖在奇异高度上产生的类

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 43 篇](43-directed-cover.zh-CN.md)的裸覆盖。这里先不加稳定子条件。记各副本为 $M$，逆坍缩为 $e_M:V_\delta\to V_\rho$，过渡图为 $g_{MN}:V_\delta\to V_\delta$。

## 45.1　赋予类的两条相反约束

不能允许 $\rho$ 处的**任意**谓词和所有副本相容。取一个共尾函数 $f:\delta\to\rho$，以函数图作谓词。若有副本 $M$ 使带该谓词的结构仍初等，则在 $M$ 内，每个序数都被某个 $f(\xi)$ 超过，且 $\xi\in M\cap\delta=d_M$。由 $M\cap\rho$ 共尾，推出 $f[d_M]$ 共尾，违反 $\operatorname{cf}\rho=\delta$。

另一方面，低处的每个类都可以沿每个副本延伸。若 $q:V_a\to V_b$ 是共尾初等图，两侧高度均为极限序数，对 $A\subseteq V_a$ 定义

$$
q^+(A)=\bigcup_{\alpha<a}q(A\cap V_\alpha).
$$

有

$$
q^+(A)\cap V_{q(\alpha)}=q(A\cap V_\alpha),\qquad
(rq)^+(A)=r^+(q^+(A)).
$$

第一式由较大截段与较小截段的相容性得到，第二式用 $q[a]$ 在 $b$ 共尾。这个操作对作为集合的 $A\in V_a$ 仍给 $q(A)$，且单射。这里尚未断言 $q^+$ 在全幂集上初等。

定义一族实际的类

$$
\mathcal C=\{e_M^+(A):M\in\mathcal A,\ A\subseteq V_\delta\}
\subseteq\mathcal P(V_\rho).
$$

由合成公式，相容地得到

$$
e_M^+=e_N^+\circ g_{MN}^+\qquad (M\subseteq N).
$$

所以 $\mathcal C$ 中任意有限多个类和 $V_\rho$ 中任意有限个集合都有**同一个副本**作共同来源。

## 45.2　每组有限类参数都满足分离和替代

对上节的每个 $A$，有

$$
e_M:(V_\delta,\in,A)\ \prec\ (V_\rho,\in,e_M^+(A)).
$$

这里用箭头记号理解为初等映射。相同结论对任意有限元组的类成立。

**证明。** 固定一组有限公式并对取子公式封闭。由于 $\delta$ 封闭，$(V_\delta,\in,A)$ 满足带谓词的分离和替代。给定 $\alpha<\delta$，对这些公式的存在性检验，可为所有来自 $V_\alpha$ 的参数的最小见证秩同时取上界。在 $\delta$ 内递归取严格递增的这类界并做可数步上确界，得到大于 $\alpha$ 的一处 $\beta<\delta$，在这里用 $A\cap V_\beta$ 截断后保持上述公式的全部真值。只选择最小可用的秩，不必选择实际见证。

这些良好 $\beta$ 在 $\delta$ 中无界。任两处 $\beta<\gamma$ 的截段满足带有限公式的初等包含。沿 $e_M$ 搬运关于这两个集合结构的判断，则目标相应两处也满足相同的初等包含。因 $e_M[\delta]$ 共尾，取并后这些有限公式的判断仍保持。对于来自源的任一组参数，先在良好截段判断，再沿 $e_M$ 搬运，最后取并即可。证毕。

因此 $\mathcal C$ 的任意有限组谓词给出带全部这些谓词的 ZF。任给有限组已有类参数所定义的新一阶类也属于 $\mathcal C$。事实上在共同副本的源端定义好该类，对每个 $V_\alpha$ 上的截段定义等式应用上面的初等性，取并即得。特别地，$\mathcal C$ 避开第一节的共尾函数。它仍然容许极丰富的任意参数，因为给定任意 $A\subseteq V_\delta$ 和任何 $M$ 含 $A$，有

$$
e_M^+(A)\cap V_\delta=e_M(A\cap V_{d_M})=A .
$$

最后一项来自 $A\in M$ 及 $M\cap V_\delta=V_{d_M}$。

## 45.3　只在过渡图上加一条条件

新的条件是，对于每个 $M\subseteq N$，

$$
g_{MN}^+:(V_{\delta+1},\in)\longrightarrow(V_{\delta+1},\in)
\quad\text{初等。}\tag{1}
$$

称为**二阶覆盖**。它不要求把全体 $V_{\rho+1}$ 都纳入。对称覆盖和二阶覆盖是两个独立写出的附加条件，还可一起要求。

若有 (1)，则

$$
\boxed{\displaystyle
e_M^+:(V_{\delta+1},\in)\longrightarrow(\mathcal C,\in)
\quad\text{初等。}}
$$

事实上 $V_\rho\subseteq\mathcal C$ 由覆盖得到，所以 $\mathcal C$ 是传递集。$e_M^+$ 保持并反射成员关系，因为源端若有 $A\in B$，则 $A\in V_\delta$，可在足够高的一个截段判断。若 $A$ 在源端无界，则像在目标无界，不能成为任一目标类的成员。于是每个 $e_M^+[V_{\delta+1}]$ 都是整个 $\mathcal C$ 的子结构；过渡图的初等性让这些子结构在包含时构成初等包含，且任意两个都能共同扩大。每个参数和每个存在见证都可放入同一个更大副本，按公式归纳即得结论。

把此结果读作两类变量的语言，集合变量遍历 $V_\rho$，类变量遍历 $\mathcal C$。于是带任意类量词的概括公理也成立。证明只用到 $(V_\delta,\mathcal P(V_\delta))$ 的全部类是真正的幂集，没有引入全局选择。内部认为全体序数不存在集合长的共尾列，外部却有 $\operatorname{cf}\rho=\delta$。此差距是模型的实质内容。

## 45.4　较高的延拓

一个更强的性质是对每个指定的极限序数 $\Lambda>\delta+\omega$，在**同一个覆盖的一份共尾子族**上，有作用于真实 $V_\Lambda$ 的初等过渡图 $q_{MN}$，它们固定 $\delta$、限制到 $V_\delta$ 是 $g_{MN}$，并且

$$
q_{MP}=q_{NP}q_{MN}\quad(M\subseteq N\subseteq P).
$$

此处共尾指每个旧副本都包含在某个子族成员内，且子族仍然有向。不同 $\Lambda$ 可以换子族。还可以要求这些图的整个有向极限良基。由于 $q_{MN}[\delta]$ 共尾且 $q_{MN}(\delta)=\delta$，在 $V_{\delta+1}$ 上的限制就是 $g_{MN}^+$，因而该子族给出二阶覆盖。这个附加性质并未由任意一份二阶覆盖推出。

下一篇会给出一种完全在原有向偏序上表述的条件，它让此处**任意 $\Lambda$ 的延拓且极限良基**在更低的真实集合模型中全部实现。
