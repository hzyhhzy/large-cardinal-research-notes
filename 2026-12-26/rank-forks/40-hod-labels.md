# 40　HOD 中的交滤子和带 OD 代表的标签

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延用 [39](39-ordinal-powers.md) 及根目录 [42](../main/42-tag-capacity.md)。下文有两种标签。$\mathcal C$ 是全部 $C_A$ 的集合，$\mathcal C_0$ 只取有 OD 代表 $A\subseteq x$ 的 $C_A$。即使只有一个标签 $C_A$ 为 OD，也不自动认为它属于 $\mathcal C_0$。

## 1　规范代表

用最小序数代码给 $\mathcal C_0$ 的每一项选一个 OD 代表。代表本身是序数集，故在 HOD 中。全体规范代表是一个 HOD 集合，记其 HOD 基数为 $\mu$，并固定 HOD 中的双射枚举 $(A_i:i<\mu)$。记

$$
                      \kappa=(\mu^+)^{\mathrm{HOD}} .
$$

这里及以下所有用到的 HOD 幂集和基数均在外部指定的那个 HOD 中计算。

由 $\mathcal C\rightharpoonup\mu$ 的 OD 部分满射及 42 的正则性结论，$\mu<\lambda$，且 $\kappa\le\lambda$。特别 $\mu<\delta$。$\mu$ 至少为无限，因为对每个自然数 $n$，预测 $F(v)=n$ 的纤维在充分高的种子超滤中有非空标签，它们两两不交。

## 2　OD 读表必给 OD 的严格差

设 $\mathcal Z$ 是 42 §1 的可读集，取其中有 OD 读表的元素构成 $\mathcal Z_0$。这里要求见证读表的条件有共同的高度门槛，且定义中不再带其他非 OD 参数。因而 $\mathcal Z_0$ 是 OD 的，且每项本身 OD，取见证输出的唯一值即可。对 $\mathcal Z_0$ 的规模均按规范序数码的集合在 HOD 中计算。则

$$
                         |\mathcal Z_0|^{\mathrm{HOD}}\le\mu .      \tag{1}
$$

若有 OD 的部分满射 $\pi:\mathcal Z_0\rightharpoonup\kappa$，按 42 §3 用 $F$ 预测 $\pi$ 及历史，得到对每个 $j<i\le\kappa$ 的 $D_j\subseteq D_i$。尤其存在 OD 的 $g$，对定义 $D_i$ 的全部上图 $e$ 都有 $e(g)(x)=D_j$。这一步只需针对 $j$ 取一个有 OD 读表的标签，再套用同一条 OD 的读取规则。

置 $d_i=D_i\cap\mathrm{HOD}$，则 $d_i$ 属于 HOD，在其中是 $x$ 上的良基滤子。它在 HOD 中的每个非空序数函数族在外界都有关于模 $D_i$ 比较的极小元，模 $d_i$ 的比较与此相同。对 $g(v)$ 在外界为 $v$ 上良基滤子的正 $v$，取 $h(v)=g(v)\cap\mathrm{HOD}$，其他处在正序数上取主滤子。$h$ 属于 HOD。

对每个 $A\in d_j$，有

$$
                 \{0<v<x:A\cap v\in h(v)\}\in d_i.
$$

事实上用 $g$ 时的断言由 42 §2 成立，替换只在一个 $D_i$ 小集上影响检验，且所得检验集是 OD 的。故 $d_j<_k d_i$ 在 HOD 中成立，特别不能相等。这最后一点也可仅用 [37 §1](37-local-wellfoundedness-test.md) 的秩函数论证。

每个 $d_{i+1}\setminus d_i$ 都有 OD 的 $A$ 见证，它的 $C_A$ 属于 $\mathcal C_0$。由于各层仍是递增的，且每个 $D_i$ 都是 $\mathcal W$ 中一族超滤的交，同一个 $C_A$ 只会见证一层严格差。取最小的代表编号，给出 $\kappa$ 到 $\mu$ 的 HOD 单射，矛盾。

## 3　可同时读取的小序列

$\kappa$ 是 HOD 版本的最小不能满射的序数。每个 $\eta<\kappa$ 都有一张 OD 的 $\mathcal C_0\rightharpoonup\eta$ 部分满射，以规范代表的 HOD 基数即得。每个 $\mathcal C_0$ 元素有 OD 读表，由 [37 §3](37-local-wellfoundedness-test.md) 即可。

更有

$$
     \mathrm{HOD}\models
           \mu^{|V_c|}=\mu,\qquad 2^{|V_c|}\le\mu .             \tag{2}
$$

这里 $V_c$ 在 HOD 内按其自身的秩段理解。对任一 HOD 的函数 $s:(V_c)^{\mathrm{HOD}}\to\mu$，取表 $z\mapsto A_{s(z)}$，在外界 $V_c$ 的其余点填一个固定代表。所得表是 OD 的。按 42 §1，整张标签表都是一个有 OD 读表的可读对象，因为 $e$ 逐点固定 $V_c$ 且 $e(m)(x)=c$。不同 $s$ 给出不同的标签表。故由 (1) 得 (2)。

## 4　序数幂中的 HOD 代表

对 $W\in\mathcal W$，只用 HOD 的 $f:x\to c$ 作函数，记相应的序型和各项秩为 $o^H(W),R_W^H(f)$。这些是在外界按 $W$ 计算的。没有断言 $W\cap\mathrm{HOD}$ 本身属于 HOD。

所有 HOD 函数给出的矩阵列

$$
                    (R_W^H(f):W\in\mathcal W)
$$

有 OD 代表的规模至多 $\mu$。这是因为两个 HOD 函数在这些列上相同，等价于它们在每个 $W$ 下相等，也等价于 [39 §1](39-ordinal-powers.md) 中的完整秩列相同。对后一标签，HOD 函数本身给出 OD 的读表，故只需应用 (1)。

将 [39 §2](39-ordinal-powers.md) 中的 $\lambda,\mathcal C,\vec\pi$ 分别换成 $\kappa,\mathcal C_0$ 及各 $\eta<\kappa$ 的规范部分满射。把源函数限制到 HOD，(1) 号初段结论仍有相应形式

$$
         \{e(f)(x): f\in\mathrm{HOD}\cap{}^xc\}\cap\kappa
                           =R^H_{W_e}(g)\le\kappa .
$$

因为每一步求更小的值只用该 $f$、标签的 OD 读表以及 $F$，最后截到 $c$ 以下即给出一个 HOD 的序数函数。$g$ 为首坐标截断，亦在 HOD 中。这些切点至少共尾 $\kappa$，如 39 §3 将任意更小的序数放进预测元组即可。

这里仍有两个限制。若 $W\cap\mathrm{HOD}$ 不是 HOD 的集合，外部取出的 $R_W^H$ 未必属于 HOD，因而从 $\mu$ 个 HOD 代表不能立即推出 $o^H(W)<\kappa$。另外，$\kappa$ 是 HOD 中的后继基数不足以阻止对单个给定结构有真初等初段。其切点本身不能在前段中作序数参数。
