# 由下一次稀疏迭代给出任意子列模型的逐点逼近

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿把 [12](12-limit-cover.md) 和 [13](13-trace-extensions.md) 的逐点逼近基底从 $G$ 放宽到任一 $M_A$。取无限 $A=\{a_0<a_1<\cdots\}$，$e_l^A:M_A\to P$ 为 [主 27](../main/27-expanded-sparse.md) 的 $Q_A$ 系统从第 $l$ 阶段出发的首次极限，记 $I_n:M\to P$ 为原始系统的相应映射。两个目标都是 $P=L(X_*)$。$\widehat I^{k}_0:G=P[k]\to G'$ 记作 $s$，其在 $P$ 上的限制是从 $k$ 出发的完整首次极限。

## 1　稀疏模型上的替代映射

写 $l(n)=|A\cap n|$，$g_n(j)=a_{l(n)+j}-n$。在 $P$ 上用 $k$ 作 [迭代 05](../iterations/05-sparse-iteration.md) 的稀疏系统，记相应映射为 $\Pi_{g_n}^{k}$。置

$$
                  r_n=\Pi_{g_n}^{k}\circ e_{l(n)}^A.
$$

目标是 $P$ 的稀疏内模型，视为取值在 $P$。则

$$
      \boxed{\qquad\forall t\in M_A\quad
                 (\forall^\infty n)\quad r_n(t)=I_n(t).\qquad}     \tag{1}
$$

右边对任意 $t$ 未必最终不变。这里用的 $\Pi^k$ 仅取它在 $G$ 中的内部定义，不用把 $X_*$ 当作外界的全幂集。相关系统的存在及公式可沿 $\widehat I_0:N\to G$ 搬运。

先取 $t\in G$。在两套系统中，$e_{l(n)}^A(t)$ 和 $I_n(t)$ 最终均为 $s(t)$，用 [Schlutzenberg 引理 6.4](https://arxiv.org/pdf/2006.01077#page=32)。而 $\Pi_g^k$ 对任意严格递增 $g$ 逐点固定 $s[G]$。事实上，每个有限移位 $k_j$ 都逐点固定这个像。对 $P$ 部分用引理 6.4 所用的阶段值域固定性，对 $G$ 的整体也可直接用 [24 式 (9)](24-finite-factorization.md) 在下一次迭代中套到每个有限移位。因为 $s[G]\subseteq G'$，iterate 05 §2 的有限前缀法给出所需固定性。

再看 $\vec x_A$。令 $\vec w$ 为 $P$ 中 $k$ 系统的根低图列。由扩张首次极限的定义，

$$
 I_n(x_i)=
 \begin{cases}
       s(x_i),& i<n,\\
       w_{i-n},& i\ge n.
 \end{cases}
 \qquad
 e_l^A(x_{a_j})=
 \begin{cases}
       s(x_{a_j}),& j<l,\\
       w_{j-l},& j\ge l.
 \end{cases}                                                    \tag{2}
$$

首行使用 $x_i$ 从第 $i+1$ 步起被全部移位固定，所以这些阶段的极限像已经是最终值。第二行对应于 $\widehat I_n$ 把从 $J_n$ 开始的系统送到从 $k$ 开始的系统。右边同理。按 $g_n$ 重编号 $\vec w$，不影响 $s[G]$ 中的任何点。因此 $r_n(\vec x_A)=I_n(\vec x_A)$ 对每个 $n$ 都成立。最后任取 $t=\tau[\vec x_A]$ 的 $G$ 名字。名字求值在相应的传递模型中绝对，故对 $\tau$ 和 $\vec x_A$ 的结论给出 (1)。

## 2　所用到的限制都能在旧模型中取

有实际的序列

$$
               \langle r_n|X_A:n<\omega\rangle\in M_A.           \tag{3}
$$

$e_l^A|X_A$ 由 $\vec x_A$ 直接计算，$\Pi^k_{g_n}|X_*$ 的低图和正扩张按 $k$ 的内部稀疏系统在 $G$ 中统一给出。任意固定 $\beta$ 上，$s|\beta$ 也属于 $G$。另一方面对每个固定的 $t\in M$，整个 $\langle I_n(t):n<\omega\rangle$ 在 $M$ 中，各项属于 $P$。按 12 §6，取一个序数码 $\eta$ 和 $X$ 参数 $b$ 表示 $t$，在 $P$ 以 $s(\eta),I_n(b)$ 解码即可得到正确尾部。有限个例外在 $P$，可逐项补入。

不能对一般 $Y\in M_A$ 假定整列 $r_n|Y$ 都在 $M_A$。例如取 $Y=\Theta$ 时不能由有界编码得出这一点。下一节只用 (3)、$s|\beta$ 以及前段对有限个固定 $t$ 的列。

## 3　全函数的旧模型逼近

**定理。** 任意 $Y,Z\in M_A$，任意 $M$ 中的 $f:Y\to Z$，在 $M$ 中有一列 $f_n:Y\to Z$，满足

$$
       f_n\in M_A,\qquad
       (\forall y\in Y)(\forall^\infty n)\quad f_n(y)=f(y).       \tag{4}
$$

空域情形直接。其余情形固定一个 $Z$ 中的默认值。

在 $M_A$ 中给 $Y,Z$ 各取一个从某个 $\beta\times X_A$ 的子集来的满射 $q_Y,q_Z$。这由构造码及取最小可用序数码的上界得到。对每个元素仅保留序数坐标最小的那些表示，仍然是满射。记元素 $y$ 的这个唯一序数坐标为 $\eta_y$，元素 $z$ 的为 $\eta_z$。这里不在一个坐标里选取参数。

固定 $n,y$。若 $b,c\in X_A$ 给出 $q_Y(\eta_y,b)=y,\ q_Z(\eta_z,c)=z$，作如下检验

$$
 I_n(f)\big(I_n(q_Y)(s(\eta_y),r_n(b))\big)
                    = I_n(q_Z)(s(\eta_z),r_n(c)).                \tag{5}
$$

要求各项有定义。若存在唯一的 $z\in Z$ 有某对 $b,c$ 通过检验，取这个 $z$ 为 $f_n(y)$。否则取默认值。对每个 $n$ 只使用 $M_A$ 中的参数，而用第 2 节的各列可在 $M$ 中统一定义 $f_n$。

现在固定 $y$，置 $z_0=f(y)$。取 $n$ 足够晚使 (1) 对 $q_Y,q_Z,y,z_0$ 成立，并且

$$
       r_n(\eta_y)=s(\eta_y),\qquad r_n(\eta_{z_0})=s(\eta_{z_0}).
$$

这些序数等式由 (1) 及 $I_n$ 的最终值给出。则 $y$ 的每个旧表示在 (5) 内都给出 $r_n(y)=I_n(y)$，$z_0$ 的每个表示同样给出 $I_n(z_0)$。所以确有通过检验的 $z_0$。

若另有 $z$ 通过，$I_n(q_Z)$ 中同一值的两个表示的序数坐标必然相等，即 $s(\eta_z)=s(\eta_{z_0})$。故 $\eta_z=\eta_{z_0}$，此时也有 $s(\eta_z)=r_n(\eta_z)$。于是右边恰是 $r_n(z)$，从 $r_n(z)=r_n(z_0)$ 得 $z=z_0$。这一步不需要对所有候选序数同时稳定。由此得到 (4)。

## 4　对任意旧域的可数完备延拓

给定 $Y\in M_A$。设 $u$ 是 $\mathcal P^{M_A}(Y)$ 上的超滤子，允许 $u$ 本身只在 $N$ 中。则下列条件等价。

1. 每个属于 $M$ 的可数 $u$ 成员列交非空。
2. 在 $N$ 中存在 $\mathcal P^M(Y)$ 上、对 $N$ 中可数成员列仍可数完备的延拓 $\bar u$。

若成立，延拓唯一。对 $B\in\mathcal P^M(Y)$，取 (4) 用于特征函数得到的 $B_n$，有

$$
               B\in\bar u \iff (\forall^\infty n)\ B_n\in u .
$$

若 $u\in M$，则 $\bar u\in M$。并且对每个 $Z\in M_A$，$M$ 中 $Y\to Z$ 的任一函数都模 $\bar u$ 等于一个 $M_A$ 旧函数。

证明按 [13 §1](13-trace-extensions.md)。由 [主 22](../main/22-intersection.md)，任何在 $N$ 中的可数列，若其成员各自在 $M$，则整列在 $M$。故第 1 条也检验了 $N$ 中的一切相关列。对每个逼近项及其补取 $u$ 选出的一边，任一共同点使所有真值最终同相。对可数多个新集合同时取逼近列可在 $M$ 中用 DC，故同一共同点也给出可数完备性。最后由 (4) 和可数完备性某一项即为旧函数代表。没有断言第 1 条自动成立，也没有用一般无选择超幂的完整 Łoś 定理。
