# 112　同一底集上的两种成员关系有完全相同的初等图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用[110](110-parameter-free-bi-interpretability.zh-CN.md) 的假设，写 $H=\mathcal H_d$。可把当中的带商解释加强为 [Freire 与 Hamkins 的定义 5](https://arxiv.org/pdf/2001.05262#page=5) 意义下的同义性。下面直接证所需的选择无关版本，因为 H 不满足全分离，不能在 H 中任用 ZF 的编码定理。

**定理。** 存在一个在 $(V_d,\in)$ 中无参数一阶可定义的二元关系 E，使得

1. $(V_d,E)$ 的传递坍缩是 $(H,\in)$，高度为 $\Omega_d>d$。
2. 原来的成员关系也在 $(V_d,E)$ 中无参数一阶可定义。两种关系的初等自图作为点映射完全相同，应用运算也相同。
3. 可令所有实际序数 $\alpha<d$ 的 E 前驱恰为它们的实际成员，且 E 下也没有遗漏任何 $\alpha$ 以下的序数。

## 一　取全部最小秩码

对每个 $y\in H$，令

$$
             C(y)=\{s:\operatorname{val}_d(s)=y,\
                s\text{ 是表示 }y\text{ 的最小秩合法低码}\}.
$$

这是非空的 $V_d$ 元素。不同对象的这批码彼此不交。令 $J(y)=\langle 2,C(y)\rangle$，使用通常的 Kuratowski 有序对，故它不是序数。于是 $J:H\to V_d$ 单射。按 110，J 在 H 中可定义，在 $V_d$ 中对解释所得的 H 也可定义。后一处只需以合法、等价的公式和秩比较计算 C，无需在 $V_d$ 内调用长度 d 的实际坍缩。

以 $V_d\subset H$ 为另一方向的单射，令

$$
       B=\bigcup_{n<\omega}J^n[H\setminus V_d],\qquad
       b(y)=\begin{cases}J(y)& y\in B,\\y& y\notin B.\end{cases}
$$

这是从 H 到 $V_d$ 的双射，因为 $J[B]=B\cap V_d$。这里 B 是一个可定义类，用有限序列判定，不需要该类是 H 的一个集合。所用有限序列在 H 中存在，由[105 第三节](105-the-canonical-union-and-its-ordinal-height.zh-CN.md) 即得。在 $V_d$ 的解释中对应的序列同样可用有限码列表示。由于 $J$ 的值从不是序数，$b(\alpha)=\alpha$ 对所有 $\alpha<d$ 成立。

## 二　传回两种关系与两种运算

令

$$
                 b(x)\ E\ b(y)\quad\Longleftrightarrow\quad x\in y .
$$

左侧所定义的 E 在 $V_d$ 中可直接用第一节的解释给出。反向，在 H 中用公式 $b(x)\in b(y)$ 定义一个关系。把这条公式的成员符号全改为 E 后，在 $(V_d,E)$ 中恰好给出普通成员关系。两个定义都没有参数，且两边都不用再取商。对普通序数的断言随 b 在它们上的逐点固定而得。

若 $f:H\prec H$，则 $f(b(x))=b(f(x))$。所以把 f 经 b 共轭所得的点映射正是 $f\restriction V_d$。两种关系相互可定义，故所有初等自图都同时保持二者。[111](111-the-application-operation-also-lifts.zh-CN.md) 的小集公式给出的应用，经 b 共轭就是通常的应用。关于初等图的对应同样适用于两个分别满足 110 条件的不同高度，普通复合也保持。

高度不同使这两个良基外延结构不能同构。H 不满足 $\Sigma_1$ 分离，故这与 [Freire 与 Hamkins 所述良基 ZF 模型的限制](https://arxiv.org/pdf/2001.05262#page=2) 相容。本篇结论的特殊之处在于两个定义在全部适用高度上统一，并同时给出初等图代数的同一化。
