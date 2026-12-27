# 31　有界限制全在内部，整图却没有内部的最终上界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [30](30-hereditary-small-model.md) 的 $H,\mathcal C,X,K,W'\subseteq V_L$。所有关于两张图的存在性都在较大模型 $V_L$ 中说。下文借用[旧稿 105](../../2026-12-25/main/105-exact-od-cut.zh-CN.md) 的同迹分歧定理。第二节说明其参数版本以及这里的序数界为何恰好是 $K$。

## 一　结论

任取 $P\in\mathcal C$、$\zeta<K$ 和 $\xi<d$。存在两张外部初等自图 $u,v$ 作用在两类结构

$$
                              (H,\mathcal C,\in,P)
$$

上，均固定 $d$ 和所给的类 $P$。用同一记号表示在集合部分的限制。它们具有下列性质。

* 两图临界点相同，介于 $\xi$ 和 $d$ 之间，在 $X$ 上的作用完全相同。
* 有正则基数 $k$ 满足

$$
       \zeta<k=u(k)<v(k)<K,\qquad
       u(\alpha)=v(\alpha)\ (\alpha<k),\qquad
       u(\alpha)\ne v(\alpha)\ (k\le\alpha<K).
$$

  正则性先在 $V_L$ 中得到，因而在 $W'$ 中也成立。
* 任一 $a\in H$，都有 $u\restriction a,v\restriction a\in H$。
* 至少一张图 $j\in\{u,v\}$ 在 $K$ 上没有 $W'$ 中的函数最终界住。即对每个 $f:K\to K$ 属于 $W'$，任意高处都有 $\alpha<K$ 满足 $j(\alpha)>f(\alpha)$。

这特别意味着 $j\restriction K\notin W'$。它在 $K$ 的每个有界初段上的限制却属于 $H$。

## 二　同迹分歧的界与参数

先在 $V_L$ 中设

$$
       \theta=\min\{\gamma:\text{无仅用序数参数定义的部分满射 }
                                      X\rightharpoonup\gamma\}.
$$

则 $\theta=K$。一方面，[26 第四节](26-inner-feedback-model.md) 已排除用允许参数从 $X$ 共尾到 $K$。另一方面，任一 $\alpha<K$ 都低于某个 $d$ 完备超滤 $E$ 的函数商序型。由同层隔离，$E$ 可由其秩及一个 $Y\subseteq d$ 定义。把 $Y$ 一并作为输入，让其取遍可能的值，在所选秩层中只用能唯一读出一张超滤的输入。再用同一输入中编码的函数 $d\to d$ 取该商序号，限于小于 $\alpha$ 的输出。这样只用序数参数即可部分满射到 $\alpha$。

对任一 $x\in X$，[24](24-finite-ordinal-parameters.md) 给出在任意高的极限基数高度有初等自图固定 $d,x$ 以及任给的有限个序数，且临界点可要求介于 $\xi$ 和 $d$ 之间。先在低处输入中加入 $\xi$，利用首跳无界即可。此外要得到某一指定高度上的自图，只需固定该高度后限制。

因此可按[低标签树定理](../../2026-12-25/programs/low-tag-tree.zh-CN.md) 和[旧稿 105](../../2026-12-25/main/105-exact-od-cut.zh-CN.md) 在 $V_L$ 内使用 $\delta=\nu=d$。这里列出把 $x,\xi$ 一起纳入时需核对的地方。

1. 从计算首个无界外移点 $h$ 时起，就把合格图限于固定 $x$、临界点大于 $\xi$ 的情形。上述高图足够作高度递归的反证。$h>d$，图的普通复合和应用仍符合这两个条件。取应用尾项的临界点仍大于 $\xi$。
2. 在低标签树的最小临界点比较及 105 第一、三、四节降目标的比较中，所用图均固定 $x,\xi$。搬运计算时附加参数保持原值。$x$ 本身属于 $V_{d+1}$，故低标签在 $V_d$ 上的作用已决定它的像。
3. 105 第二节由标签树产生部分满射时，多出的 $x$ 可并入 $X$ 的输入。105 第四节使用从 $X$ 出发的序数可定义部分满射，不需改变其定义。于是所得分歧谱的序型仍为 $\theta=K$。

由此可在任意高的两处秩段上得到第一节指定的序数分歧，并且两图固定 $x$ 及任给的有限组序数。

## 三　限制到同一内部结构

在 $V_L$ 中，$W'$ 的定义只需 $d$，而 $H,\mathcal C$ 也是其中由 $d$ 定义的集合。由 [28](28-bounded-sequences.md) 和 [26](26-inner-feedback-model.md)，任给的 $P\in\mathcal C$ 在 $V_L$ 中都能由 $d$、一个 $x\in X$ 和有限个序数定义。取足够高的 $\eta<L$，使 $V_\eta\prec V_L$ 且包含这些参数和集合。将 $\eta$ 和各序数列作上一节的固定标记，并使两图的域高于 $\eta+\omega$。

两图都固定 $V_\eta$，在其中按同一公式读出的 $H,\mathcal C,P$ 便被固定。故可把两图限制到指定的两类结构。因为 $d$ 固定且两图在 $V_d$ 上相同，它们也在 $X$ 上相同。对任意 $a\in H$ 的限制图属于 $H$，由 [30 第三节](30-hereditary-small-model.md) 即得。

## 四　最终上界和闭无界集

假如 $u\restriction K,v\restriction K$ 各有一个 $W'$ 中的最终上界，取两者的逐点最大值得 $f\in W'$。在 $W'$ 中从超过 $k$ 和两个起始界的 $\alpha_0<K$ 开始，令

$$
               \alpha_{n+1}=\max\{\alpha_n,f(\alpha_n)\}+1 .
$$

由 $K$ 在 $W'$ 中正则，$\lambda=\sup_n\alpha_n<K$。两图在可数共尾点连续，故 $u(\lambda)=v(\lambda)=\lambda$，与第一节的分歧矛盾。

对没有内部最终上界的这张 $j$，有

$$
          \{\alpha<K:\operatorname{cf}^{W'}(\alpha)=\omega,\
                           j(\alpha)>\alpha\}
             \quad\text{遇到 }W'\text{ 中每个 }K\text{ 的闭无界集}.
$$

否则在 $W'$ 中取那个闭无界集里每一点之后首个可数共尾成员，得到一个界住 $j$ 的函数。这里说的是相对 $W'$ 的检验，并没有把 $K$ 在 $V_L$ 中的共尾度改回正则。

最后，若 $A\in W'$ 是 $K\times K$ 的小子集，它的两个投影在 $K$ 中有界。因此 $A\cap\operatorname{graph}(j\restriction K)\in W'$。整张图却不在 $W'$。这给出一张具体的关系，说明即使所有这样的局部信息都能在内部取得，也不能直接据此把整张外图放回去。
