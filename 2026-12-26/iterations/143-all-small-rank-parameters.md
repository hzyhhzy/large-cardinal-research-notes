# 首个分歧以下两个首次极限相同的全部参数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延续 [104](104-common-constructible-actions.md)、[137](137-bounded-parameters.md)、[142](142-small-base-classification.md)，现在不预设参数是 $X$ 的子集。写

$$
       \mathscr A=\{x\in V_\gamma^M:I_0(x)=B(x)\},\qquad
        \gamma=\operatorname{crit}d,\quad d=B^{-1}I_0
                                \text{ 在序数上}.
$$

把 $\mathscr A$ 先按外部定义的集合使用，不要求它自身属于 $M$。所有下文的集合、序列和大小若无另外说明都在 $M$ 中。

## 1. 传递性

给 $x\in\mathscr A$ 和 $Z=\operatorname{tc}(\{x\})$。则

$$
            I_0(Z)=B(Z),\qquad q_0|B(Z)=\mathrm{id},
                   \qquad Z\subseteq\mathscr A .                 \tag{1}
$$

第一式因为传递闭包的计算绝对，$q_0 B=I_0$，所以 $q_0$ 把 $B(Z)$ 作为集合送到自身。每个 $\xi<\gamma$ 满足 $B(\xi)=I_0(\xi)<\gamma<\beta=\operatorname{crit}q_0$。故 $B(Z)$ 中各成员的秩被逐点固定。按秩归纳，若 $u\in B(Z)$，则 $q_0(u)\in B(Z)$ 的各成员都在较低秩上，由归纳假设被固定。因此每个这样的候选点属于 $u$ 当且仅当属于 $q_0(u)$，得第二式。最后对 $y\in Z$ 用 $I_0(y)=q_0(B(y))$。

于是 $\mathscr A$ 对有限元组、有限积、有限元组集、并集运算及**任意子集**封闭。对 $D\subseteq x$，$B(D)\subseteq B(x)$ 且 $I_0(D)=q_0(B(D))\subseteq B(x)$，两边逐点判定相同。这里没有说 $\mathcal P^M(x)$ 作为一个集合也属于 $\mathscr A$，例如 $V_\lambda\in\mathscr A$ 而 $X\notin\mathscr A$。

若 $x$ 的传递闭包可由某个 $\xi<\gamma$ 枚举，则 $x\in\mathscr A$。用 $\xi$ 上关系码和一个标记点取良基坍缩即可，因这张关系码在 $\mathscr A$。同时 $x$ 的秩小于 $\gamma$，可由所用真传递集合的秩映射得到，$\gamma$ 是一个极限基数。

## 2. 大小界与扩大参数

若 $Z$ 是 $\mathscr A$ 中含 $V_\lambda$ 各成员的传递集合，则

$$
   \operatorname{cf}^M(\theta_Z)>\lambda,\qquad
      \theta_Z<\gamma,\qquad
       d_Z=B^{-1}I_0:L(Z)\to L(Z) .                               \tag{2}
$$

这里 $\theta_Z=\Theta_{Z^{<\omega}}^M$ 是 $M$ 中由这些元组作部分满射的界。每个 $Z$ 元组上的预良序在两映射下的像相同，因其图仍属于 $\mathscr A$。故直接用 104 第 2 节得 $\theta_Z\le\gamma$，用 137 第 2 节得严格不等式。初等自映射按 104 第 3 节反读，因为两种 $Z$ 的像及成员相同，(1) 保证每个底集参数可取自己作为原像。

这个 $Z$ 本身是 $X$ 的部分满射像。把 $Z$ 中每个元素送到其 $L(X)$ 定义中所需的最小序数码，允许任意 $X$ 参数。所获序数集的序型严格小于 $\gamma$，依 $\theta_Z$ 的定义。按序数码和 $X$ 参数恢复定义，再用 $X$ 的有限配对及 $\gamma<\Theta$，得到所求部分满射。

进一步，[136](136-all-base-common-trace.md) 的三个测度在 $L(Z)$ 上的限制仍然相同。因为 $E_j$ 固定 $I_0(Z)=B(Z)$，由 $J_j I_0=I_0$ 在逐个对象上的等式及 $U_jB=B$。它们的成员秩严格小于 $\gamma<\beta_j$，故同 (1) 按秩归纳，$E_j$ 在该底集上也逐点固定。于是 136 的正规性和 135 的唯一性均可重用。尤其

$$
                               S\cap\gamma\notin L(Z).
$$

## 3. 对函数的约束

给 $A\in\mathscr A$。若 $f:A\to M$ 有以下任何一种值域限制，便有 $f\in\mathscr A$。

1. 所有值在 $X$。
2. 对某个固定的 $\xi<\gamma$，每个值的传递闭包均可用 $\xi$ 枚举。

事实上 $I_0(f)=q_0(B(f))$ 在同一域 $I_0(A)=B(A)$ 上逐点取值，每个输入已被 $q_0$ 固定。第一种情形每个 $B(f)$ 的值都在 $R_\omega$，仍被固定。第二种情形每个 $B(f)$ 的值在 $\mathcal L_0$ 中有 $B(\xi)<\gamma$ 大小的传递闭包，故可用关系码坍缩，被 $q_0$ 固定。两种情形秩也一致有界于 $\gamma$ 以下。

并且若 $f$ 取值于 $[X]^{\le\lambda}$，也有 $f\in\mathscr A$。这已是第二种情形，每个值的传递闭包可用 $\lambda$ 枚举。于是

$$
        f:A\to [X]^{\le\lambda}\quad\Longrightarrow\quad
                        \left|\bigcup f[A]\right|\le\lambda         \tag{3}
$$

由 (1) 及 [142](142-small-base-classification.md)。这不需要先为所有输入统一选择列举。特别适用于任意 $A=\xi<\gamma$。因此即使下标超过 $\lambda$，任何这样的 $M$ 内家族也只有 $\lambda$ 多个不同的 $X$ 元素出现。

若 $A$ 本身可良序，由 (2) 即知其大小严格小于 $\gamma$。本稿没有证明 $\mathscr A$ 中所有集合都可良序。
