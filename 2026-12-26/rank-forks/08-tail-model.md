# 08　尾等价类里的自足计算和两个不同域高

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> 关于域高比较，请以 [第 09 篇的修订](09-same-height.md) 为准。

沿用 [07](07-wellfounded-limit.md) 的 $a_n=q_n\restriction B\in X$，$a=a_0$，$x=[\langle a_n:n<\omega\rangle]_{\rm tail}$。写

$$
 S=N_x=\mathrm{HOD}_x,\qquad S^+=N_a=\mathrm{HOD}_a,\qquad T(\eta)=V_\eta^S.
$$

$S\subseteq S^+$。这里 $x$ 是整个尾等价类，$a$ 是一份具体代表的首项。$x$ 未必属于 $S$，也没有假设 $a$ 属于 $S^+$。

## 1　统一选择

在选择 [06](06-cofinal-indiscernibles.md) 的图对之前，对从任意 $z\in X$ 可按 [07 §3](07-wellfounded-limit.md) 那样生成的尾等价类 $y$ 做统一的 [04 §1](04-hod-slices.md) 计算。它们属于 $\mathrm{OD}_z$，所以 $\theta$ 在每个 $N_y$ 中强不可达。预先固定的 OD 表包括以下各项。

* $T_y(\eta)=V_\eta^{N_y}$，$\eta\le\theta$。
* 对 $\eta<\theta$，$N_y$ 中的规范双射 $F_{y,\eta}:\alpha(y,\eta)\to T_y(\eta)$，其中 $\alpha(y,\eta)<\theta$。
* 给出初等子结构判据所需的见证秩界 $W(y,\eta)<\theta$。

表的统一下标可用 $z$ 或 $y$。对 $\eta<\kappa$，两图 $d,e$ 对 $(y,\eta)$ 作用相同，因为 $y$ 是 $z$ 经固定 OD 运算所得。由 [02 §4](02-separated-pair.md) 知 $\alpha(y,\eta),W(y,\eta)<\kappa$。从而同时有

$$
 T_y(\kappa)\prec T_y(\theta).
$$

特别 $T(\kappa)\prec T(\theta)$，$\kappa,\theta$ 在 $S$ 和 $S^+$ 中都强不可达。所有 $q_n$ 固定 $x$ 及表，所以它们在 $T(\theta)$ 上都是初等自图。对任意 $z\in T(\theta)$，用规范双射在某个较小的 $T(\eta)$ 中给它编号。$q_n$ 最终固定 $\eta$ 及编号，故最终固定 $z$。

## 2　在 $S$ 内计算 $I$ 和目标

令

$$
 P=J(T(\theta))\cap V_\theta .
$$

$J(T(\kappa))=P$，因为 $J(\kappa)=\theta$ 且 $M$ 传递。于是

$$
 P\prec J(T(\theta)),\qquad
 I\restriction T(\theta):T(\theta)\longrightarrow P
 \text{ 是初等嵌入，临界点为 }\delta.
 \tag{1}
$$

先说明目标范围。$\eta<\theta$ 时 $T(\eta)$ 最终固定，因而

$$
 I(T(\eta))=J(T(\theta))\cap V_{I(\eta)}.
$$

这是在充分晚一层把秩段关系送入 $M$ 的结果。由 [07 (2)](07-wellfounded-limit.md) 有 $P=\bigcup_{\eta<\theta}I(T(\eta))$。取任意有限个参数，在一共同后续层固定它们，得到对 $J(T(\theta))$ 的初等性，再由 $P$ 的初等性缩小目标。临界点由 [07 (1)](07-wellfounded-limit.md) 给出。

**关键是 $P,I\restriction T(\theta)$ 都属于 $S$。** 对每个 $\eta<\theta$，置 $\lambda=\alpha(x,\eta)$。从 $x$ 的任意一条代表序列 $b_n$，按 [07 §3](07-wellfounded-limit.md) 用 $\pi_\lambda[b_n^+[X]]$ 求递增枚举。得到的映射列在忽略有限个初项并允许重新编号后，就是 $q_n\restriction\lambda$。用双射 $F_{x,\eta}$ 转换到 $T(\eta)$ 上，得到的尾部与 $q_n\restriction T(\eta)$ 的尾部一致。这里 $\eta,\lambda,F_{x,\eta}$ 确实都最终固定。

从充分晚的阶段开始计算这个系统的直接极限，所得传递塌缩恰好是 $I(T(\eta))$。这是因为某个位置在极限里属于 $I(T(\eta))$，就能在一个足够晚的层由 $T(\eta)$ 的成员代表。有限个初项的错误不影响以最终一致为等价关系的运算。每个 $z\in T(\eta)$ 的最终常值位置正是 $I(z)$。所以 $I(T(\eta))$ 和图 $I\restriction T(\eta)$ 都能由 $x$ 与序数参数统一指定。

为核对遗传性，$F_{x,\eta}\in T(\theta)$，故上一计算也把 $I(F_{x,\eta})$ 指定为 $\mathrm{OD}_x$ 对象。它是从序数 $I(\lambda)$ 到 $I(T(\eta))$ 的双射，故后者的每个成员也在 $\mathrm{OD}_x$。取并得到传递集 $P$ 的全部成员都在 $\mathrm{OD}_x$，于是 $P,I\restriction T(\theta)\in S$。特别 $P\subseteq T(\theta)$，$S$ 看见的是一张到自己同高内模型的初等嵌入。

## 3　原图的各层限制和不动点恰好相等

为简明，以下记

$$
 T_n=T(\kappa_n),\qquad j_n=J_n\restriction T_n,\qquad
 C_n=j_n[\kappa_n]\subseteq\theta .
$$

有 $J_n(T_n)=P$，因此 $j_n:T_n\to P$ 初等，且 $P$ 是系统 $q_n:T_n\to T_{n+1}$ 的直接极限。后一项因为任意元素属于 $J(T_0)$ 就在某个后续层属于相应的 $T_n$。$P$ 的秩为 $\theta$，整个子系统、它的传递塌缩及各层图都在 $V_Z$ 中。因而下面用 $q_n$ 计算这些限制图的像，不必假设它能作用于整个 $M$。

$q_n$ 把从 $n$ 开始的这条尾部系统送到下一条尾部。对 $i\ge n$ 的层用 [06 (5)](06-cofinal-indiscernibles.md)，而对 $q_i$ 自身作取像时，在 $V_Z$ 的层次上只需它在 $T_i$ 上的限制。这个限制等于 $u^i(Q\restriction T_0)$，所以 $q_n$ 把它送到 $u^{i+1}(Q\restriction T_0)$。传递塌缩唯一，故

$$
 q_n(P)=P,\qquad q_n(j_i)=j_{i+1}\quad(i\ge n).
 \tag{2}
$$

当 $m\ge n$，$q_m$ 逐点固定 $j_n[T_n]$，因为该像包含于 $j_m[T_m]$，对 $z\in T_m$ 有

$$
 q_m(j_m(z))=j_{m+1}(q_m(z))=j_m(z).
$$

反向也成立，即

$$
 \boxed{\operatorname{Fix}(q_n)\cap P=j_n[T_n],\qquad
        \operatorname{Fix}(q_n)\cap\theta=C_n.} \tag{3}
$$

证明时可将从 $n$ 开始的系统重新编号，先写 $n=0$。设 $y\in P$ 被 $Q$ 固定，写 $y=j_m(z)$，$z\in T_m$。由 (2) 和直接极限相容性，

$$
 j_{2m}(Q^m(z))=Q^m(y)=y=j_{2m}(q_{m,2m}(z)).
$$

令 $w=q_{0,m}\restriction T_0=Q^m\restriction T_0$。上面的等式给出

$$
 Q^m(z)=q_{m,2m}(z)=Q^m(w)(z)\in Q^m(\operatorname{ran} w).
$$

最后一个成员关系来自 $Q^m(w)$ 的值域。反射得 $z\in\operatorname{ran}w$，故 $y\in j_0[T_0]$。任意 $n$ 的论证相同，以 $q_n$ 代 $Q$，把三个层号 $0,m,2m$ 分别换成 $n,n+m,n+2m$。这就证明 (3)。

## 4　不动点的上确界和两个模型的差别

有

$$
 \operatorname{otp}(C_n)=\kappa_n,\qquad
 \sigma_n:=\sup C_n=\sup I[\kappa_n]\le I(\kappa_n)<\theta,\qquad
 \operatorname{cf}^V(\sigma_n)=\kappa_n .
 \tag{4}
$$

对任意 $\alpha<\kappa_n$，各后续层的序数代表不减，故 $I(\alpha)\le j_n(\alpha)$。反之 $q_{n,m}(\alpha)<\kappa_n$ 对每个 $m\ge n$ 成立，理由同 [07 §4](07-wellfounded-limit.md)。由 $\kappa_n$ 外界不可数正则，有 $\beta<\kappa_n$ 严格大于上述可数多个代表。充分晚的一层给出 $j_n(\alpha)<I(\beta)$。其余各项立即可得。

每张 $j_n$ 均属于 $S^+$。对 $m>n$，由 $q_m(\kappa_n)=\kappa_n$，用 $\pi_{\kappa_n}[a_m^+[X]]$ 恢复 $q_m\restriction\kappa_n$。对 $m=n$，用 $r_n$ 的同一公式即可，因为它固定 $\kappa_n$，在 $X$ 及 $\kappa_n$ 以下序数上与 $q_n$ 相同。由 $a$ 可恢复所有 $a_m$。通过 $\eta<\kappa_n$ 的规范双射 $F_{x,\eta}$，可恢复所有 $q_m\restriction T_n$，$m\ge n$。所用双射宽度都小于 $\kappa_n$，$q_n$ 将每个 $T_n$ 成员送入 $T_n$。由此计算从 $n+1$ 开始在 $T_n$ 上的直接极限，塌缩为 $I(T_n)$，再把第一步 $q_n$ 接上就得到 $j_n$。图及各输入输出都遗传地在 $\mathrm{OD}_a$ 中。

另一方面可以且在此要求，在最初的 OD 统一表中包含每个 $N_y$ 里的 $\theta$ 子集的枚举，见 [07 §5](07-wellfounded-limit.md)。于是

$$
   C_n\notin S,\qquad j_n\notin S.
$$

若 $C_n\in S$，取充分大的 $m>n$ 使 $q_m(C_n)=C_n$。但由 (3) 及各层像递增，它已逐点固定 $C_n$，故也逐点固定其序型 $\kappa_n$，与 $c_m<\delta$ 矛盾。由 (4) 可见，$S$ 能计算各个 $\sigma_n$，只须准用 $\kappa_n$ 作为序数参数。它却没有相应的 $C_n$。特别不能把 $j_0:T(\kappa)\to P$ 当作 (1) 的第二张同域同靶的类嵌入。它的域只有 $T(\kappa)$，还需要较大的 $S^+$ 才能收进这张图。
