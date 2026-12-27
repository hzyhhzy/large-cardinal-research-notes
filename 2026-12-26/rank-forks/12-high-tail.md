# 12　抬高尾参数会恢复首项所缺的分歧点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [06](06-cofinal-indiscernibles.md) 到 [09](09-same-height.md) 的最小 rank Berkeley $\delta$、低界 $b$、$B=V_b$、$X=V_{b+1}$、$\theta$，以及 $q_n,\kappa_n,c_n,J_n,J,I$。本篇考察[单个不反射集](../main/20-single-nonreflection.md)在更高尾参数中的行为。主要障碍与[全局迭代中的直接像计算](../reinhardt/14-all-iterates-and-inaccessibility.md)有关。本篇所有参数下标都只允许该对象作为一个常元。

取足够高的极限序数 $b'>\theta+\omega$，$B'=V_{b'}$。在取 06 的图以前就要求固定 $b'$。为免混淆记

$$
 a_m=q_m\restriction B,\quad A_m=q_m\restriction B',\quad
 x=[(a_m)_{m<\omega}]_{\rm tail},\quad
 y=[(A_m)_{m<\omega}]_{\rm tail}.
$$

尾等价允许两边分别去掉有限个初项。写

$$
 S=\mathrm{HOD}_x,\quad S^+=\mathrm{HOD}_{a_0},\quad
 R=\mathrm{HOD}_y,\quad R^+=\mathrm{HOD}_{y,a_0}.
$$

$S\subseteq R$，$S^+\subseteq R^+$。取图时对所有可能的 $y$ 统一点名 $\mathcal P(\theta^{<\omega})\cap\mathrm{HOD}_y$ 的规范枚举及下标界，见 [07 §5](07-wellfounded-limit.md)。同样可点名任意预定的有限组更高秩的表。$q_n(y)=y$，所以 $R$ 中这些被枚举的关系都最终被 $q_n$ 固定。这里不能对 $r_n$ 作相同假设。

## 1　$R$ 里的弱正规超滤

有

$$
 \theta\text{ 在 }R\text{ 中正则},\qquad
 W=\{D\in\mathcal P(\theta)\cap R:\forall^\infty n\ \kappa_n\in D\}\in R .
 \tag{1}
$$

$R$ 认为 $W$ 是延伸 club 滤子的弱正规、$\delta$ 完备超滤，其在 $S$ 中集合上的限制正规，正规性只对 $S$ 中的序列断言。

取 $D\subseteq\theta$ 在 $R$ 中。由 $q_n$ 最终固定 $D$，可取 $I(D)$。在 $y$ 的任意代表上计算系统 $A_m:B'\to B'$ 的直接极限，忽略有限个初项及重新编号后与真实系统相同。这里以及下文，计算只保留某一尾部全由初等自图构成的代表，或直接在任一合格尾部计算。由于 $q_m$ 固定 $b'$，这个系统塌缩到 $J(B')$。$D$ 在系统中的最终常值给出 $I(D)$。故映射 $D\mapsto I(D)$ 的图在 $\mathrm{OD}_y$ 中。于是

$$
 D\in W \quad\Longleftrightarrow\quad \theta\in I(D)
$$

给出 $W\in R$，用到 $J_n(\kappa_n)=\theta$ 和 $D$ 的遗传可定义性。对函数、序列的编码同样成立。有限个被固定的参数可同时送到任一充分晚的层，保留它们的全部一阶关系。

若 $f:\gamma\to\theta$ 在 $R$ 中共尾，$\gamma<\theta$，则 $I(f)$ 在 $M$ 中是从 $I(\gamma)<\theta$ 到 $I(\theta)$ 的映射。由 $\sup I[\theta]=\theta$，$I(f)[I(\gamma)]\cap\theta$ 在 $\theta$ 共尾，矛盾，因为 $\theta=J(\kappa)$ 在 $M$ 中正则。这里即使不预设 $M$ 满足整个 ZF，也可沿 $J$ 搬运关于 $\kappa$ 的具体有界映射断言。故 $R$ 中 $\theta$ 正则。任给 $R$ 中的 club，取像后包含其逐点 $I$ 像的上确界 $\theta$，故属于 $W$。同样利用 $\sup I[\theta]=\theta$ 得弱正规性，利用 $I\restriction\delta=\mathrm{id}$ 得内部 $\delta$ 完备性。对 $S$ 限制的正规性由 07 §5 和 [06 §3](06-cofinal-indiscernibles.md) 得出。

## 2　一次低参数就越过 $\theta$

令 $\pi=\langle\pi_\eta:\eta<\theta\rangle$ 如 [01](01-od-coding.md)。增加 $b'$ 使 $\pi\in B'$。由 $\pi$ 逐层作为固定对象，

$$
    p=J(\pi)(\theta)\in\mathrm{OD}_y.
$$

这是以 $J(X)$ 为输入集、值在 $\theta$ 中的部分函数，且 $p=J_m(\pi_{\kappa_m})$ 对每个 $m$ 都成立。

只给 $a_m$ 就能计算 $J_m\restriction X$。由 $a_{k+1}=a_k^+(a_k)$ 依次得到 $k\ge m$ 的诸 $a_k$，再用 $a_k^+$ 算出 $q_k\restriction X$。此系统取传递塌缩得到 $J_m(X)$，因为所有 $q_k$ 固定传递集 $X$，任一极限成员在后续某层都有 $X$ 中的代表。其第 $m$ 层映射正是所求限制。不需要将 $p$ 也从 $a_m$ 单独算出。

于是

$$
 \boxed{p[J_m[X]]=J_m[\kappa_m]=\operatorname{Fix}(q_m)\cap\theta=C_m.} \tag{2}
$$

左端只取部分函数有定义的输入。第一个等号是逐点代入 $J_m(\pi_{\kappa_m})$，第二个等号见 [08 (3)](08-tail-model.md)。从而在 $R^+$ 中能统一取到

$$
    \kappa_m=\operatorname{otp}(p[J_m[X]]) \quad(m<\omega).
$$

即使以任意 $a_n$ 代替 $a_0$，同一公式也给出从 $\kappa_n$ 起的共尾尾列。因此

$$
 \operatorname{cf}^{\mathrm{HOD}_{y,a_n}}(\theta)=\omega,\qquad
 \Theta_y(X)>\theta. \tag{3}
$$

这里 $\Theta_y(X)$ 指最小没有 $\mathrm{OD}_y$ 部分满射 $X\rightharpoonup\eta$ 的 $\eta$。后一项由允许 $a_m$ 在 $X$ 中变化并将另一个 $X$ 输入打包得到。只保留能实施上述计算且输出小于 $\theta$ 的输入。由 $\bigcup_m C_m=\theta$，输出覆盖 $\theta$。

## 3　不能把两图的共同固定性也抬上去

对任意 $n$，$r_n(y)\ne y$。否则，$q_n,r_n$ 将参数 $(y,a_n)$ 送到同一对 $(y,a_{n+1})$。第 2 节的计算给出同一 $\kappa_{n+1}$，但 $r_n(\kappa_n)=\kappa_n$。上述计算只用固定参数 $b,b',\theta,\pi$，经过集合结构的塌缩与有界满足判定，预先取 $Z$ 足够高即可保证在 $V_Z$ 中绝对。

因此抬高尾类后，第 1 节的弱正规性不能直接按 06 的两图证明升级为正规性。特别地，(1) 和 (3) 处于两个不同模型，不能把 (1) 当作 $S^+$ 中 $\theta$ 的紧致性。若仅取 (1) 中超滤的某个限制作为附加参数，第 2 节并没有说明仍能计算 $p$。
