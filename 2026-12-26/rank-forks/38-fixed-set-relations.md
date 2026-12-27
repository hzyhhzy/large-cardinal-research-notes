# 38　同时不动点滤子的正集无法作长分割

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [37](37-local-wellfoundedness-test.md) 和根目录 [42](../main/42-tag-capacity.md) 的设置。记 $\mathcal W$ 为 $x$ 上的种子超滤族，$\mathcal C=\{C_A:A\subseteq x\}$，$\lambda=\Theta_{\rm OD}(\mathcal C)<\delta$。下面的分割可以是非 OD 的，不必在 HOD 内同时选取代表。性质是**没有给定的长列两两不交正集**，并未断言商代数任意反链都能作两两不交的代表选择。

## 1　可读的关系

令 $T$ 是 $x$，或 $V_b$，或它们的有标不交并。对任一 $d\in\mathcal H_x$，定义

$$
                      M_d=\{z\in T:d(z)=z\}.
$$

在有标不交并上对第二分量施加 $d$。对 $I\in V_c$ 令 $Y=T^I$，并在 $Y$ 上取滤子 $\mathcal F_Y$，由各 $M_d^I$ 作子基生成。特别在单点下标时可直接取 $Y=T$。每个有限交非空，因为各 $M_d$ 都含相应的零元。不要求 $d$ 的临界点都等于 $c$，它们都不小于 $c$。

给出 $n\ge1$，在 $\mathcal P(Y^n)$ 上取等价关系

$$
                A\sim B\quad\Longleftrightarrow\quad
      \exists D\in\mathcal F_Y\quad A\cap D^n=B\cap D^n .
$$

则 $(I,[A]_\sim)$ 的全体是 42 §1 所说的可读集。这里把可能非 OD 的 $I$ 也放入标签，取所有 $I\in V_c$，使整个标签集是 OD 的。

在 $v<x$ 处将 $x$ 换为 $v$，$T,Y,\mathcal H$ 相应更换，用 $I$ 和 $A$ 作参数，读取 $A$ 在局部定义域的限制的等价类。未定义时取默认值。在任一充分高的上图 $e$ 的目标种子处，$I$ 和它的各个元素都固定。目标正确计算 $G(x),\mathcal H_x$。若 $d$ 是该 $e$ 的下图，则 $e$ 固定 $M_d$ 的每个点，因两图在 $x$ 的序数和 $V_b$ 上相同。故 $e$ 也固定 $M_d^I$ 中每一整个函数，进而固定 $(M_d^I)^n$ 中每个元组。所以 $e(A)$ 在 $Y^n$ 上的限制与 $A$ 等价，证明可读。由 [42 (4)](../main/42-tag-capacity.md) 可知该标签集无 OD 部分满射到 $\lambda$。

## 2　任意给定的正集列

对 $Y$ 上某个子集上的预良序 $R\subseteq Y^2$，要求每个等价类都为 $\mathcal F_Y$ 正集。则第 1 节中 $n=2$ 的标签唯一确定该预良序的长度。事实上，两个这样的代表若在 $D^2$ 上相同，其中 $D\in\mathcal F_Y$，则限制到 $D$ 保留了两者的每一个等价类。两个限制的域由自反的对角确定，故为同一个预良序。长度相同。

由此得

$$
           \boxed{\text{不存在长 }\lambda\text{ 的两两不交 }
                     \mathcal F_Y\text{ 正集列。}}                \tag{1}
$$

否则对每个 $\gamma<\lambda$，在前 $\gamma$ 个正集之并上按列的下标作预良序，得到长度 $\gamma$ 的一个代表。上段的规则便是从标签集到 $\lambda$ 的 OD 部分满射。这个规则不以原给定的正集列为参数。

特别，对 $Y=x$，任一不交列中若每个集都属于 $\mathcal W$ 的某个成员，也不可能有长度 $\lambda$。对 $Y=V_b$，若 $S$ 是被所有 $d\in\mathcal H_x$ 逐点固定的集合，则不存在任何从 $S$ 到 $\lambda$ 的部分满射。因为各非空纤维已经是 $\mathcal F_Y$ 正集。

## 3　共尾数为 $\omega$ 的平稳集

对有限组 $d_0,\ldots,d_{k-1}\in\mathcal H_x$，其关于序数作用的共同闭点

$$
                K=\{\alpha<x:\forall i<k\quad d_i[\alpha]\subseteq\alpha\}
$$

包含一个 club。由 $x$ 不可数正则可逐步闭合并取可数上确界。每个 $\alpha\in K$ 若共尾数为 $\omega$，则各 $d_i$ 都固定 $\alpha$，因为 $d_i$ 固定 $\omega$ 且保持给定共尾列的共尾性。

所以 $E^x_\omega$ 的每个平稳子集都为 $\mathcal F_x$ 正。更一般，若 $I\in V_c$，$P\subseteq x^I$ 满足对每个 club $K\subseteq x$ 都有

$$
                         P\cap(K\cap E^x_\omega)^I\ne\varnothing ,
$$

则 $P$ 为 $\mathcal F_{x^I}$ 正。由 (1) 这种集合无法排成 $\lambda$ 长的两两不交列。

这里没有从 [34 §4](34-uniform-seed-prediction.md) 中的正则点平稳纤维获得所需的分割。事实上若 $F(v)=\xi$ 且 $d(v)=v$，则 $d(\xi)=\xi$。任何被某个 $d$ 移动的 $\xi$ 对应的这一纤维都不是 $\mathcal F_x$ 正集，尽管它在 $x$ 中平稳。
