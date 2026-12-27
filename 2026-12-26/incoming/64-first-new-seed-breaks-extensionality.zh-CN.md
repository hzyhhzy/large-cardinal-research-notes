# 64　从完整极限秩到一个新增种子，外延性立即失效

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $\Lambda$ 封闭，$j,h:V_\Lambda\prec V_\Lambda$ 有共同临界点 d，$b=h(d)>j(d)$，满足

$$
                  j(h(X))=h(X)\qquad(X\subseteq V_d).
\tag{1}
$$

这是 [首跳族 07](../stronger-ranks/07-stationary-equations.md) 的两图首式。下文不使用第二式、低临界点图、选择或驻集条件。记 $d_n=j^n(d)$，$\delta=\sup_n d_n$，$j_n$ 为 [63](63-omitted-graphs-and-truth-predicates.zh-CN.md) 的应用尾图。假设 b 封闭，则 $j(b)=b$ 且 $\delta<b$。

## 一　生成集的精确分界

写

$$
    E=\bigcup_n\operatorname{Fix}(j_n),\qquad
    H(W)=\{h(f)(x): f:V_d\to V_d,\ x\in W\}\qquad(W\subseteq V_b).
$$

图用有序对编码。每个 $f\subseteq V_d$，故 $h(f)$ 被 j 固定，也被所有 $j_n$ 固定。若 $W\subseteq E$，则 $H(W)\subseteq E$。

**定理。**

$$
      H(V_{d_n})=V_{d_n}\prec V_b,\qquad H(V_\delta)=V_\delta\prec V_b .
\tag{2}
$$

但只要 $\delta\in W\subseteq E\cap V_b$，$H(W)$ 上的真实成员关系就不外延。特别可用

$$
                       W=V_\delta\cup\{\delta\}.
\tag{3}
$$

若希望种子对有序对封闭，可取 (3) 的有限元组闭包，结论不变。

证明 (2)。$h(f)\cap V_d=f$，沿 $j^n$ 搬运得到 $h(f)\cap V_{d_n}=j^n(f)$，所以在 $V_{d_n}$ 内输入只能给出该段的值。恒等函数保证全覆盖。$V_d\prec V_b$ 来自 h，沿 $j^n$ 得各个 $V_{d_n}\prec V_b$，取并得末式。

现在令

$$
             Z_\delta=\{x:\omega\to\delta:\sup\operatorname{ran} x=\delta\}.
$$

这是 $V_b$ 中的非空集。用低处 $\alpha\mapsto Z_\alpha$，无关输入填空，即有 $Z_\delta\in H(W)$。常值函数也给 $\varnothing\in H(W)$。然而任一 $j_n$ 的首个大于 $d_n$ 的固定序数正是 $\delta$，所以没有 $x\in Z_\delta$ 被任何 $j_n$ 固定。确实若固定 x 就逐项固定它的值，而其中必有一项大于 $d_n$。故 $Z_\delta\cap H(W)=\varnothing$。这两个不同对象在生成集内具有相同的成员，证毕。

此处使用的只是低处函数和实际种子，不需预设生成集初等，也不需先作超积坍缩。与 [固定方程分支 100](../stronger-ranks/100-extensionality-and-elementary-hulls.md) 的关系是，那里给出外延性与初等性的等价判据，本篇给出一个明确失败的种子范围。没有断言其特定覆盖假设下的生成集必然失败。

## 二　完整的内模型后继秩同样失败

对第一节的 E，令

$$
          M=\{x\in V_\Lambda:\operatorname{tc}(\{x\})\subseteq E\}.
$$

这正是取 j 的有限次应用再到 $\omega$ 时的遗传最终稳定模型，参见 [Schlutzenberg，Reinhardt cardinals and iterates of V，定义 3.11、引理 3.13](https://arxiv.org/pdf/2002.01215#page=10)。下文只需以下直接可验的事实。

* 每个序数 $\alpha<\Lambda$ 属于 E。否则取最小反例，在含它的 j 固定高段上，j 把尾图序列送成尾列。各图的不动元包含于下一图的不动元，故 j 固定该最小反例，矛盾。
* M 是包含全部这些序数的传递 ZF 模型，各 $j_n$ 对 $(V_\Lambda,\in,E)$ 初等，因而限制到 M 时也是初等自图。具体地，对任一充分大的共同固定高度 $\Gamma$，$j_n$ 把从第 n 项开始的尾图限制列送去再去掉首项的列，因此固定 $E\cap V_\Gamma$。可令这样的 $\Gamma$ 对 $(V_\Lambda,\in,E)$ 的任意给定有限组公式反射，仍用 $\Lambda$ 封闭逐步越过见证的最小秩界并取 j 固定极限点。于是得到展开初等性。凡在此展开中以有限多个 M 参数唯一指定的集合都最终固定，若其元素全在 M，该集合便在 M。相对化到 M 即得幂集、分离、替换等公理。替换所得外部像的秩界由 $\Lambda$ 封闭保证。
* $V_\delta^M=V_\delta$，$V_{\delta+1}^M=S_\infty$ 为 63 第四节的整个并集。$\delta$ 在 M 中正则。若 $x:\alpha\to\delta$ 共尾且 $x\in M,\alpha<\delta$，取 $d_n>\alpha$ 且 $j_n(x)=x$，又得到逐项固定而不可能共尾。

所以 (2) 到 (3) 的差别在 M 中就是从完整的 $V_\delta^M$ 上升到含 $\delta$ 的种子。即使改用完整的 $V_{\delta+1}^M$，甚至整个 $V_b^M$，生成集仍然不外延。

**更广的失败处。** 对每个 $\lambda<b$ 且 $\operatorname{cf}^M\lambda=\delta$，取 M 内的共尾函数与外部 $d_n$ 列复合，得到 $\operatorname{cf}^V\lambda=\omega$。但任何最终固定的 $\omega\to\lambda$ 函数都是遗传最终固定的，其值及有序对都是如此，故没有这样的共尾函数在 E 中。第一节用 $Z_\lambda$ 代替 $Z_\delta$ 即知，只要 $\lambda\in W\subseteq E\cap V_b$ 就失去外延性。所有这类 $\lambda$ 在 M 中组成 b 上的平稳集。b 在外部已封闭，故在 M 中仍正则，$\delta$ 在 M 中无限正则且小于 b。每个 M 中的 club 取其连续递增枚举的第 $\delta$ 项即可。这不是对外部任意 club 的平稳性断言。

## 三　整张种子表在 M 中，所给商仍然失去外延性

把 $W=V_{\delta+1}^M$ 或 $V_b^M$ 作为一个集合，置

$$
             T(X)=h(X)\cap W\quad(X\subseteq V_d),\qquad
             D_x=\{X\subseteq V_d:x\in T(X)\}\quad(x\in W).
$$

则 $T\in M$，整列 $(D_x:x\in W)$ 也在 M。因为 (1) 保证 $h(X)$ 全被 $j_1$ 固定，而 $j_1$ 逐点固定 $V_{d+1}$，固定 $\delta,b$，且保持 M，故固定 T。它的各元素遗传最终固定。$V_{d+1}$ 在两处相同，因而这里使用全部低端谓词。若用序偶种子，把 W 换成有限元组编码的闭包，证明相同。

用这些测度对项 $(f,x)$ 判等与判定成员，恰好等同于在 $V_b$ 中对 $h(f)(x)$ 作这些判定。对一对种子使用有序对种子即可。这给出良基性，因为它是真实成员关系的子结构。所有函数 $f:V_d\to V_d$ 都在 M，项和关系也在 M，所以外延性失败在 M 中的商结构上同样成立。这里没有说 T 本身把 $V_{d+1}$ 初等送到 $V_{b+1}^M$。例如低处的可数共尾点集在 T 下会含有 $\delta$，与 M 的共尾度计算正相冲突。
