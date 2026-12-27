# 首次极限强迫的反链谱

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [01](01-mixed-cofinalities.md) 的 $M,P,G,I_m,\lambda,\lambda_*,\nu$，再令 $N=M[J]$。令 $\Theta$ 为 $M$ 中 $X=V_{\lambda+1}$ 的 $\Theta_X$，亦为 $P$ 中 $X_*=(V_{\lambda_*+1})^P$ 的 $\Theta_{X_*}$。所引迭代、闭包和强迫事实见 [Schlutzenberg，命题 3.1、定理 4.2、推论 4.3 及第 6 节](https://arxiv.org/pdf/2006.01077)。$\Theta$ 在 $M,N,P,G$ 中正则，在 $M$ 中为正则基数的极限，后一点见 [Goldberg，定理 4.16 所引 Woodin 结果](https://arxiv.org/pdf/2006.01084)。

**结论。** 在 $G$ 中，Schlutzenberg 定理 6.8 的 Vop 强迫限制在 $p_0$ 以下后，每个条件之下都有任意给定长度 $\xi<\Theta$ 的良序反链，但没有长度 $\Theta$ 的良序反链。下界对原来的元素组条件就成立。特别，任意一个锥都没有被 $X_*$ 满射的稠密子集这一推论**不能**单从反链长度得出，因为 $X_*$ 本来就满射每个 $\xi<\Theta$。下文再单独处理稠密性。

## 1. 同时固定的正则基数

在 $N$ 中可同时计算 $I_m\restriction\Theta$，$I_m(\Theta)=\Theta$。$\Theta$ 正则，故有无界多个 $\beta<\Theta$ 为这些映射的共同极限闭点且 $\operatorname{cf}^N(\beta)=\omega$。对任意 $\delta<\Theta$，$N$ 与 $M$ 有相同的 $\delta$ 上关系。这是因为 $M$ 中 $X$ 满射 $\delta$，而 $N$ 不添加 $X$ 的子集。故 $\operatorname{cf}^M(\beta)=\omega$，并有 $I_m(\beta)=\beta$。

令 $\eta$ 为 $M$ 中超过上述 $\beta$ 的最小无限正则基数。取 $\beta>\nu$。则 $I_m(\eta)$ 是 $P$ 中超过 $\beta$ 的最小无限正则基数。因 $P\subseteq M$，$\eta$ 在 $P$ 中仍正则，故 $I_m(\eta)\le\eta$，从而相等。这样取得的 $\eta$ 在 $\Theta$ 中无界。

## 2. 不能整块落入旧模型的 club

固定一个这样的 $\eta$。$\langle I_m\restriction\eta:m<\omega\rangle\in M$，因为它在 $N$ 中且由 $\eta$ 上的关系编码。在 $M$ 取共同极限闭点 club $E_\eta\subseteq\eta$。令

$$
 C_\eta=\{\alpha<\eta:\ \forall m<\omega\ I_m(\alpha)=\alpha\}.
$$

则 $E_\eta\cap S^\eta_\omega(M)\subseteq C_\eta$。实际上 $C_\eta$ 不含任何 $G$ 中序型为 $\lambda$ 的子集。因为 $G$ 与 $P$ 对 $\eta$ 上的关系一致，可用 $P$ 内从 $X_*$ 到 $\eta$ 的满射和 $V_{\lambda_*+2}$ 一致性证明。若 $a\subseteq C_\eta$ 属于 $P$ 且序型为 $\lambda$，取阶段表示 $a=I_n(b)$。由 $I_n(\kappa_n)=\lambda$，$b$ 的序型为 $\kappa_n$。但对每个 $\alpha\in a$，有 $I_n(\alpha)=\alpha\in I_n(b)$，故 $a\subseteq b$，矛盾。

这便将 [乙 02](../cross-checks/i0/02-common-traces.md) 的反链下界从 $\nu$ 推到无界多个 $\eta<\Theta$。更强地，对每个 $n$，单个 $I_n$ 的不动点集也不含旧的 $\lambda$ 块。若 $I_n(\alpha)=\alpha$，则 $I_m(\alpha)=\alpha$ 对所有 $m\ge n$ 成立，因为 $I_n=I_m\circ i_{n,m}$ 且序数不减。把 $a$ 放在第 $m\ge n$ 阶段表示即可。

## 3. 先在布尔完备化内得到下界

令 $\mathbb Q$ 表示 Vop 限在 $p_0$ 以下。在 $G$ 中固定任意 $p\in\mathbb Q$。按定理 6.8(4)，有含 $p$ 的 $G$-泛型滤子使相应扩张为 $M$。故有 $q\le p$ 和名字 $\dot E$，使 $q$ 强迫 $\dot E$ 是 $\eta$ 的 club 且不存在

$$
 a\in \left([ S^\eta_\omega(G) ]^{\mathrm{otp}=\lambda}\right)^G
 \quad\text{满足}\quad a\subseteq\dot E .
$$

这里量化的是固定的旧集合，$G$ 中共尾度 $\omega$ 的序数在 $M$ 中仍有共尾度 $\omega$。

对任一 $r\le q$，存在 $\alpha<\eta$，使 $\dot E$ 中严格大于 $\alpha$ 的最小点在 $r$ 下有 $\eta$ 中无界多个可能值。否则逐点取可能值上确界加一，得到 $G$ 中 $\eta\to\eta$ 的界函数。其极限闭点 club 在 $r$ 下必含于 $\dot E$，可在 $G$ 中递归从中取 $\lambda$ 个严格递增的共尾度 $\omega$ 点，矛盾。可能值的不同答案在 $G$ 的布尔完备化中给出 $\eta$ 长反链。此步不要求选出 $\eta$ 多个分别决定答案的条件。

## 4. 统一给出 Vop 中的代表

用到第 6 节的特殊表示。在 $M$ 里，一个条件 $u$ 表示非空集 $A_u\subseteq\mathcal P((V_{\lambda_*})^P)$，顺序为包含，不相容恰为不交。$G=\mathrm{HOD}^M_P$。对每个 $G$ 中的条件族 $D$，$\bigcup_{u\in D} A_u$ 都是 $\mathrm{OD}^M_P$，若非空则由 Vop 的单个条件表示。这也是定理 6.8 对稠密集所用的论证。

需要额外注意无选择下统一指定代表的问题。设 $\langle D_i:i<\zeta\rangle\in G$ 为非空条件族组成的序列，每个族都由 $p$ 以下的条件组成，并且不同族的条件两两不相容。令 $A_i=\bigcup_{u\in D_i}A_u$。在 $M$ 中，这整个序列可由一个固定 $a\in X_*$、常元 $X_*$ 和若干序数定义。因为参数属于 $P=L(X_*)$，它们可进一步从 $X_*$、有限多个 $X_*$ 元素和序数定义，有限个元素可平坦合并。于是每个 $A_i$ 在 Vop$'$ 中均可用**同一个** $a$ 表示，变化的 $i$ 连同其他序数参数以单个序数编码。

这里可保持 $a$ 不变而把定义高度降到 $\Theta$ 以下。具体按引理 6.7(1) 的 hull 论证，先在足够高的 $L_\rho(X)$ 上反射定义，再取含全部 $X$ 元素、常元 $X,X_*$、所需固定参数和序数码的初等 hull。它由 $X$ 满射，凝聚后的高度低于 $\Theta$。坍缩固定 $(V_{\lambda_*})^P$ 的每个元素及其全部 $M$-子集，因为该传递集合在 $M$ 中有大小 $\lambda$ 的枚举，可把一个枚举也放入 hull，而每个子集均由该枚举和一个 $\lambda$ 子集给出。特别固定 $X_*$ 及 $a$。因此低于 $\Theta$ 的表示仍用同一 $a$。

现在对各 $i$ 取使 $A_{(a,\gamma,\rho,\varphi)}=A_i$ 成立的最小序数和公式数组，先比 $\rho$，再比 $\gamma$，再比公式号。这是 $M$ 中统一的 $\mathrm{OD}^M_P$ 选择，各所得条件都是 $P$ 的元素，故整列在 $G$ 中。不同 $A_i$ 互不相交且均含于 $A_p$，即得到 $p$ 以下 Vop 的实际反链。对第 3 节的每种可能答案，取 $r$ 以下所有强迫此答案的条件作为 $D_i$ 即可。

由第一节 $\eta$ 无界，得任意 $\xi<\Theta$ 的反链。上界是定理 6.8(2) 的直接推论，因 $X_*$ 在 $G$ 中不满射 $\Theta$。这些结论和该定理相容，未产生矛盾。

## 5. 稠密子集不可能由 $X_*$ 满射

**一般引理。** 若 $R$ 是 $G$ 中的任意强迫，$H$ 是 $G$-泛型且 $G[H]=M$，则 $R$ 在 $G$ 中无 $X_*$ 可满射的稠密子集。

反设有稠密子集和满射。沿满射把强迫拉回为 $X_*$ 上的预序 $\mathbb R$，仍有 $G$-泛型 $K$ 使 $G[K]=M$。$P$ 与 $G$ 对 $X_*$ 的子集一致，也对有限笛卡儿幂的子集一致，故 $\mathbb R\in P$。$K$ 也是 $P$-泛型。

首先 $M=P[K]$。任取 $b\in X$ 及其 $G$ 中的 $\mathbb R$-名字 $\tau$。关系

$$
  T=\{(r,y)\in X_*\times V_\lambda:\ r\Vdash_G\check y\in\tau\}
$$

在 $G$ 中，因 $P,G$ 对这类关系一致，故 $T\in P$。于是 $b=\{y:\exists r\in K\ (r,y)\in T\}$ 属于 $P[K]$。$V_\lambda$ 在两边相同且 $X\subseteq P[K]$，所以 $X$ 本身也在 $P[K]$，而 $M=L(X)$，得证。

另一方面，一般而言，若 $\mathbb R\in P\subseteq G$ 且 $K$ 为 $G$-泛型，则

$$
  P[K]\cap G\cap\mathcal P(\Theta^2)=P\cap\mathcal P(\Theta^2).
$$

任取左边的 $A$，选 $\sigma\in P$ 使 $\sigma_K=A$。在 $G$ 内由真值引理取 $r\in K$ 强迫 $\sigma=\check A$。对任意 $z\in\Theta^2$，原子强迫断言 $r\Vdash\check z\in\sigma$ 对 $P,G$ 绝对，因为其递归仅使用同一预序和所涉名字的子名字。用 $r,\sigma,\Theta$ 即可在 $P$ 内分离出 $A$。

取 $A=j_\omega\restriction\Theta$。它在 $G$ 中却不在 $P$ 中，后一点由 [Schlutzenberg 定理 6.10 证明](https://arxiv.org/pdf/2006.01077) 中 $J\restriction\Theta\notin M$ 沿扩展的首次极限映射搬运，也可在 $P,G$ 重复该证明。因此 $P[K]=M$ 与 $G\subseteq M$ 矛盾。

对 Vop 限在 $p_0$ 以下的每个锥，定理 6.8(4) 直接给出引理所需的 $H$。由此每个锥的反链都由 $X_*$ 满射，但任何稠密子集都不能。这一差别使用了中间模型及其不添加低秩子集的性质。
