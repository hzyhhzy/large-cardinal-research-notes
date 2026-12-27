# 107　同一批局部结构上可令临界点恰为 a，整个并上连一阶弱版本也不行

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[105](105-the-canonical-union-and-its-ordinal-height.zh-CN.md) 的条件与 $\mathcal H,\Omega,\theta_\beta$。对 $\beta<a$ 记 $L_\beta^*=L(V_\beta)$，避免与构造层号混淆。

## 一　任意给定的低层都可同时使用一张高图

给定 $\beta<a$、$\mu<\Omega$。可取

$$
      \beta<\gamma<a,\qquad
      \mu< b<\lambda<\theta_\gamma
$$

以及属于 $L_\gamma^*\cap\mathcal H$ 的一个传递集合 B 和一张 $j:B\prec B$，使

$$
 \operatorname{crit}(j)=a,\quad j(a)=b,\quad
             \sup_{n<\omega}j^n(a)=\lambda,\qquad
 \boxed{\quad j\restriction V_{\lambda+\omega}^{L_\nu^*}:
   V_{\lambda+\omega}^{L_\nu^*}\prec V_{\lambda+\omega}^{L_\nu^*}
                    \quad\text{对每个 }\nu\le\beta .\quad}
\tag{1}
$$

每个所列的秩段都包含在 B 内。可以对低层的模型另取任何固定有限后继余量，或将 $\omega$ 换成预先给定的小于 a 的非零序数。

取 $\beta'\ge\beta$ 使 $\mu<\theta_{\beta'}$，并取 $\operatorname{crit}(q)>\beta'$。在 $N=N(q)$ 中，$q_a$ 的临界点是 a。令 $b=q_a(a)=i_{0a}(q(c))$，它在 N 内封闭，且

$$
        \theta_{\beta'}\le(a^+)^N<b<\bar a(q).
$$

又 $\lambda=\sup_n q_a^n(a)=i_{0a}(\delta(q))<\bar a(q)$。取 $B=V_{\lambda+\omega}^N$，$j=q_a\restriction B$。两者都在 $V_{\bar a(q)}^N$ 中，故由 105 属于 $\mathcal H$。可取共同的 $\gamma$ 使它们属于 $L_\gamma^*$，且 $\lambda+\omega<\theta_\gamma$。

对 $\nu\le\beta$，N 含实际的 $V_\nu$，并且 $q_a$ 逐点固定它。由[104 第三节](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md)，N 所算的 $V_{\lambda+\omega}^{L_\nu^*}$ 正是外部的这个秩段。$q_a$ 固定该集合，沿初等性对其真值相对化，就得到 (1)。因为 B 与 j 已在 $L_\gamma^*$ 中，所有这些有界结构上的初等性都是实在的集合断言。这里没有说 j 是 $L_\nu^*$ 本身的元素。

## 二　整个并没有临界点 a 的 $\Sigma_1$ 初等自图

$\mathcal H$ 是传递集合，高度 $\Omega$，在其中 a 是最大基数。事实上 a 在外部是基数，因而在 $\mathcal H$ 中仍是。若 $a<\alpha<\Omega$，取 $\beta<a$ 使 $\alpha<\theta_\beta$。在 $L_\beta^*$ 中有从 a 到 $\alpha$ 的满射，它的图也在 $\mathcal H$ 中。

设 $h:\mathcal H\to\mathcal H$ 对 $\Sigma_1$ 公式保持并反映真值，且在 a 以下逐点固定序数。则 $h(a)=a$，因为“有某个更小序数满射到此序数”是 $\Sigma_1$ 公式，a 以上已没有别的基数。任意 $\alpha\in[a,\Omega)$ 在 $\mathcal H$ 中有 a 上的一个良序码及其到 $\alpha$ 的同构。二元良序关系被 h 固定，因为底集的每个序数和有序对都被逐点固定。对同构用有界公式即得 $h(\alpha)=\alpha$。

每个 $x\in\mathcal H$ 都有在本结构中的真实秩证书。取包含 x 的某个 $L_\beta^*$，在其中取传递闭包及其逐项秩函数，两者的秩仍低于 $\Omega$。传递性及逐项秩递归可用有界公式核对，所以 h 也保持每个对象的真实秩。按秩归纳即得 $h=\mathrm{id}$。

另一方面，每张原来固定 a 的 q 都保持作为集合的 $\mathcal H$。因为 104、105 的表达式可在 $V_d$ 仅用 a 定义。故 $\mathcal H$ 上确有临界点在 a 以下无界的全初等自图。结论是这些非平凡自图的临界点上确界正好为 a，而在这个上确界处连 $\Sigma_1$ 初等自图都受阻。

## 三　分离公理也有相应边界

$\mathcal H$ 满足有界公式的分离。把公式的有限个参数和待分离的集合放入同一 $L_\beta^*$，有界真值绝对，所得子集的秩仍在界内。

但 $\mathcal H$ 在 a 上已不满足 $\Sigma_1$ 分离。例如令

$$
     Z=\{\alpha<a:\alpha\text{ 是极限序数且存在 }
                        f:\omega\to\alpha\text{ 共尾}\}.
$$

每个实际的见证函数都在 $V_a\subseteq\mathcal H$，故该 $\Sigma_1$ 公式在 $\mathcal H$ 中给出真实的 Z。Z 和补集在外部都与每个 club 相交。对一个给定 club，分别取递增枚举在 $\omega$ 及某个低于 a 的不可数正则基数处的连续值，后一基数可取任一原图的临界点。由[106 第二节](106-absolute-low-computations-and-measures-at-higher-low-ranks.zh-CN.md)，每个属于 $\mathcal H$ 的 a 的子集必有它或它的补集含外部 club。故 $Z\notin\mathcal H$。

此外 Z 虽在共同域以外，任意两张 $V_{a+1}\prec V_{b+1}$ 的同目标图在 Z 上也一致，因为两边均可用该公式正确计算相应的可数共尾点集。这直接说明 106 的共同域没有穷尽所有同目标一致的对象。
