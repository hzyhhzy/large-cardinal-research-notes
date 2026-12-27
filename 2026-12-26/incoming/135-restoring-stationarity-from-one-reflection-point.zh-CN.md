# 135　只增一个反射点便恢复任意高一层谓词的平稳两式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[133](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md) 的前提只给一次 07 响应。这里再要求它有一个首跳 $b\in S$，使 $S\cap b$ 在 b 中平稳。无须在高处对所有输入都给一个族。

**定理。** 在这个附加前提下，133 的同一个传递 ZF 模型 W 满足

$$
 \boxed{\quad
   \forall D\subseteq V_{d+1}\ \forall Y\in U\
      \exists R\quad
      \begin{gathered}
          R\text{ 是 }V_d\text{ 上共同临界点 a 的平稳两式族},\\
          \{a\}\cup S_R\subseteq Y,\qquad
                         (\forall u\in R)\ F_u\in U,\\
          (\forall u\in R)\
             u^+:(V_{d+1},\in,D)\prec(V_{d+1},\in,D).
      \end{gathered}
       \quad}
\tag{1}
$$

因而[134](134-arbitrary-ordinal-sorts-through-theta-of-the-successor-rank.zh-CN.md) 的任意 $\eta<\Theta^W(V_{d+1})$ 的相容补全结论也全部升级为首跳平稳。在这些规则中，U 是固定的内部正规测度。

## 一　保留平稳性

把 133 第二节的 b 改为给定反射点，记 $b=h(d)$。在那里得到的 w 是有限个较早成员的普通复合。其所用首跳有共同严格上界 $\xi<b$，故 w 逐点固定 $S\cap b$ 中超过 $\xi$ 的每个位置。变换后的整族首跳集包含这条平稳尾部。其余证明不变。沿 h 反射得到 d 上的低族时，平稳性已经成立。W 含所有实际 d 的子集，故在 W 内仍然平稳。

这里不需要同时保留 133 第一项写出的全部导数条件作为单独假设。新的低族一旦平稳，其在 d 以下每一给定阶的导数也都平稳，理由同 07 的指定 club 交计算。

## 二　一条足够的高处条件

设还有实际初等图

$$
                 p:V_{\Lambda+\omega\cdot2}
                           \prec V_{L+\omega\cdot2},\qquad
                  \operatorname{crit}(p)=\Lambda
$$

使 $\Lambda\in p(S)$。则 $p(S)\cap\Lambda=S$ 在 $\Lambda$ 平稳。目标对这一有界断言正确，沿 p 拉回便给出需要的反射点。这是[10 第一节](../stronger-ranks/10-outer-measure.md) 的那一步，只用一次具有给定大首跳集的响应。因此原 10 足以给出 (1) 的传递模型，而不必在每个额外谓词处另取一次高处响应。

## 三　强度结论的边界

在任意模型内，(1) 已包含原 07，因为对给定 $A\subseteq V_d$ 可直接以 D 标记其成员，再限制各图。反过来，一次没有反射点保证的原 07 只由 133 得到了高一层谓词的无界导数版本。这里没有证明它能推出 (1)。

(1) 也没有断言给出的首跳集必须在 U 中。它对每个 $Y\in U$ 分别响应，把全部首跳和共同临界点压入 Y。不能从中取一个族同时落入所有大集，也不能把它当成附带原 10 外图的内部结论。
