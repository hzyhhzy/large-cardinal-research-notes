# 134　高一层的真实应用可同时带动所有由该层编号的序数域

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇在满足[133](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md) 开头规则的 ZF 模型内工作。令

$$
           X=V_{d+1},\qquad
           K=\Theta(X)=\min\{\xi:
                   \text{没有从 X 的子集满射到 }\xi\text{ 的函数}\}.
$$

注意 $d^+<K$。给定任一 $\alpha<d^+$，可由 d 的某个子集上的一张良序表示它。把 d 上的关系编码为 $V_d$ 的子集，就有一个从 X 的子集到 $d^+$ 的满射，无须给每个序型选一张良序。

**定理。** 对所有 $\eta<K$，给定任意 $B\subseteq A_\eta^d$ 和 $Y\in U$，存在[129](129-consistent-completions-versus-the-given-application.zh-CN.md) 的相容补全两式族，首跳条件改取 133 的全部导数无界，且共同临界点与全部首跳在 Y 中，低处分量的不动序数集属于 U。特别地，起始一族 07 的条件下，该结论在 133 的同一传递模型内通过了首个低码容量不足的下标 $d^+$。

## 一　带任意 X 上谓词的图对低应用封闭

给定 $D\subseteq X$。记 E 为全部 $V_d$ 初等自图 u 中满足 $u^+:(X,\in,D)\prec(X,\in,D)$ 的图，含恒等图。$u^+$ 在 $V_d$ 元素上的作用仍为 u。普通复合的延长就是延长的普通复合，由定义及像秩共尾性立即验证。

更重要的是，对 $u,v\in E$，把 v 的整张低图看作 $V_d$ 的子集，即 X 中的元素，有

$$
                                u^+(v)=u\cdot v .
$$

确实，v 的每个有界限制的秩都低于 d，沿这些限制取像并与按图秩截段取并相同。给定 $Z\in X$，$v^+(Z)$ 在 X 中可从 v 与 Z 一阶定义，只须逐个检验 $V_d$ 中的 y 是否落在某个 $v(Z\cap V_\alpha)$ 中。对每一条固定公式，“按此规则计算的各像与原参数在该公式上同真值”是在 $(X,\in,D)$ 中用 v 作参数的一条一阶陈述。沿 $u^+$ 搬运，得 $(u\cdot v)^+$ 对同一公式的检验。因此 $u\cdot v\in E$。此处没有在 X 中使用整张 X 的满足关系。

## 二　高下标可用预良序表示

取一张部分满射 $p:X\rightharpoonup\eta$。只需把它的域及比较 $p(x)\le p(y)$ 编为谓词，不需要先把序数 $\eta$ 当作 X 的元素。将[119](119-finite-terms-over-the-common-cardinals.zh-CN.md) 的每个有限项的位置改用 p 的代表，仍以有限标签记录低参数与项语法。将 B 的成员的全部合法表示也编入同一个 D。有限多个 X 元素可用一张带标签的 $V_d$ 子集编码，所以 $D\subseteq X$ 即可。所有可能表示都使用，未选取预良序的截面。

由 119 的原子检验，该带谓词的项结构在 $(X,\in,D)$ 中有一个解释，低公式只要相对化到 $V_d$ 的元素即可。对 $u\in E$，令

$$
                F_u(p(x))=p(u^+(x)),\qquad
                            \widehat u=(u,F_u).
$$

因为 $u^+$ 保持预良序，$F_u$ 良定义且在序结构上初等，$\widehat u$ 是 $(A_\eta^d,\in,B)$ 的初等自图。若 $\eta=0$，用空域和原来的低分量即可。

## 三　补全、相容和支撑

在 $\{\widehat u:u\in E\}$ 上取

$$
                   \widehat u\diamond\widehat v
                                         =\widehat{u\cdot v}.
$$

低分量可恢复原图，普通复合也保留。第一节保证运算封闭，故左自分配和通常复合方程均由低处传来。若 v 非平凡，实际应用 $\widehat u\star\widehat v$ 的域由[126](126-the-exact-domain-of-application.zh-CN.md) 确定，在低参数和 $F_u$ 值域内的全部位置上，两种作用一致，理由同 129 第二节。因此 $\diamond$ 确实延长已定义的实际应用，而非只满足形式等式。

对 D、Y 使用 133，取所得的整族 R 并取其像。两式、共同临界点、各阶导数无界性和全部 U 支撑条件都在低分量上原样保持。Y 可为任意指定的 U 大集，故对于每个给定输入，所有可能共同临界点的集合也属于 U。

这里所得的是传递模型内任意序数域 $\eta<K$ 的结论。没有给出一个能同时取遍所有 $\eta$ 的统一选择函数，也没有越过 $K$ 本身。特别不能将 $\diamond$ 改读成[128](128-the-sharp-predicate-cutoff-for-the-two-equations.zh-CN.md) 已排除的完整实际应用。
