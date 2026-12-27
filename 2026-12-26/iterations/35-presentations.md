# 首次极限底集和极限见证都相同的呈现

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [主 25](../main/25-mixed-ultrapowers.md) 至 [主 30](../main/30-ordinal-support.md) 的记号。$N=M[J]$，$M=L(X)$，$H=L_\Theta(X)$，$\widehat I_0:N\to G=P[k]$ 为所给首次极限，$Y=V_{\lambda_*}^P$，$X_*=V_{\lambda_*+1}^P$。所有见证作为集合参数取作用于相应 $H$ 的图。原始见证作用于 $M$ 时取 proper 延拓。关键输入是 [极限模型 24 式 (9)](../limit-models/24-finite-factorization.md)，其证明用了 [26](26-common-application.md)。

称 $N$ 中原底集的真见证 $u$ **保留两个参数**，若

$$
                          u(X_*)=X_*,\qquad u(k)=k .
                          \tag{1}
$$

这里第二项等价于低码 $k|Y$ 被固定，因为第一项和低码足以在 $M$ 中由提升唯一性识别。把恒等也列入这类 $u$。另称 $N$ 中原底集的真见证 $L$ 为**同参数呈现**，若从 $L$ 作扩张首次极限时，所得的底集和极限见证正是 $X_*,k$。此时令

$$
         T(L)=M[L],\qquad q_L:T(L)\to G
$$

为其扩张首次极限映射。两种条件作用在不同的构造上，详见 [33 §1](33-preserving-the-base.md)。

**定理。**

1. $u\longmapsto u\cdot J$ 是保留两个参数的 $u$ 到同参数呈现 $L$ 的双射。特别每个此类 $T(L)$ 中产生该模型的同参数呈现只有一张。
2. 记 $L_u=u\cdot J$，$T^u=T(L_u)$，$q^u=q_{L_u}$，$R_u=q^u[X]$，$t_u=q^u(u|V_\lambda)$。对保留两个参数的 $w$ 有

$$
       w\in T^u
          \iff w(t_u)=t_u
          \iff w\text{ 逐点固定 }R_u .                          \tag{2}
$$

3. 对保留两个参数的 $u,v$，

$$
 \begin{aligned}
          T^v\subseteq T^u
      &\iff R_u\subseteq R_v
       \iff t_u\in R_v\\
      &\iff \exists d\in T^u\quad v=d\circ u ,
 \end{aligned}                                                    \tag{3}
$$

其中 $d$ 仍保留两个参数，且在 $T^u$ 中唯一。普通复合在 $H$ 上比较。对恒等取 $t_{\mathrm{id}}=\widehat I_0(\mathrm{id}|V_\lambda)$ 的平坦码。对所有 $u$ 取 $u|V_\lambda$ 时都用同一平坦编码。

## 1. 同参数呈现的两个固定点集

任意同参数呈现 $L$ 都保留两个参数。其一步扩张映射将其首极限的两个参数送到尾迭代的相应参数，删去开头一步不改变这两个参数。用 [14 §3](14-shifted-nonreflection.md) 及相同的迭代有

$$
        q_L[\Theta]=\operatorname{Fix}(L)\cap\Theta,\qquad
        q_L[X]=\operatorname{Fix}(L)\cap X_* .
        \tag{4}
$$

先核对第二式。由 ad 24 式 (9) 在 $T(L)$ 中以 $L$ 同时作起始见证和所比较的保参数见证，$L$ 逐点固定 $q_L[T(L)]$。反向，取 $z\in X_*$ 被 $L$ 固定。任选有平坦码的双射 $b:\lambda\to V_\lambda$，令 $b'=q_L(b)$，并令 $\rho_n$ 为 $L$ 的临界列。则 $b'$ 及切点 $q_L(\rho_n)$ 均固定，且这些切点共尾于 $\lambda_*$。因此

$$
              (b')^{-1}(z\cap V_{q_L(\rho_n)}^P)
$$

均为被 $L$ 固定的序数。按第一式写为 $q_L(\alpha_n)$，其中 $\alpha_n<\lambda$。全列 $\langle\alpha_n:n<\omega\rangle$ 属于 $M$，因其可以在 $X$ 编码。于是

$$
                       z=q_L\left(\bigcup_{n<\omega}b(\alpha_n)\right).
$$

这证明 (4)。为避免混淆，$q_L[X]$ 是 $X$ 的逐点像，而 $q_L(X)=X_*$。

## 2. 双射

若 $u$ 保留两个参数，则 $\widehat u:N\to T^u$ 为主 25 的混合超幂，初等性给出 $L_u$ 是同参数呈现。由 ad 24 的式 (4)、(9) 得到全类映射的等式

$$
                     q^u\circ\widehat u=\widehat I_0 .
                     \tag{5}
$$

于是相同的 $L_u$ 决定相同的 $q^u$，进而由单射性决定整个 $\widehat u$。这已证明单射。

反向取任意同参数呈现 $L$。因为 $L\in N$ 保留两个参数，对原起始见证 $J$ 用 ad 24 式 (9)，$L$ 逐点固定 $\widehat I_0[N]$。特别由 (4) 得

$$
      I_0[X]\subseteq q_L[X],\qquad
      I_0[\Theta]\subseteq q_L[\Theta].
$$

于是 $I_0[H]\subseteq q_L[H]$。事实上 $H$ 的每个成员有序数小于 $\Theta$ 和有限个底集元素给出的定义码，且 $q_L(H)=I_0(H)=H_*$。因此可在 $N$ 中定义

$$
                       u=q_L^{-1}\circ I_0:H\to H .
                       \tag{6}
$$

该图初等。它固定 $\lambda$ 和 $X$ 作为集合，且把 $J|V_\lambda$ 送到 $L|V_\lambda$，因为两个相应的极限像都为 $k|Y$。它还固定 $X_*$ 和 $k|Y$。为看清这一点，$X_*$ 及 $k|Y$ 在 $H$ 中，编码见 ad 24 §3。它们由初始模型及其起始见证通过内部首次极限一致给出。$\widehat I_0$ 和 $q_L$ 分别把对应起始见证送到 $k$，目标类均为 $G$。故两个参数在这两张图下的像都由同一个 $G$ 里的同一个 $k$ 作下一次极限给出。

若 $u$ 在 $\lambda$ 以下无临界点，则它逐点固定 $V_\lambda$，继而用有界片段之并固定 $X$ 的每个成员。于是 $J|V_\lambda=L|V_\lambda$，由真提升唯一性 $L=J$，(6) 就是恒等。否则其临界列共尾于 $\lambda$，因为在 $\lambda$ 以下有界将给出更低秩的 $V_{\beta+2}$ 自嵌入，违反 Kunen 定理。故 $u$ 是满足 (1) 的真见证，低图等式 $u(J|V_\lambda)=L|V_\lambda$ 给出 $u\cdot J=L$。此证只在 $H$ 上取 (6) 的逆像，得到 $u$ 后再由 (5) 得所有高层的对应。

## 3. 单个低种子

由主 25 的单种子表示和 (5) 有

$$
       q^u[T^u]=
       \{\widehat I_0(F)(t_u): F\in N,\ F:X\longrightarrow N\}.
       \tag{7}
$$

恒等情形用常值函数及值域对求值闭合。一般情形将 $z=\widehat u(F)(u|V_\lambda)$ 代入 (5) 即可。右侧的 $F:X\to N$ 表示集合函数且所有值属于 $N$。

若 $w\in T^u$，在 $T^u$ 内用 $L_u$ 和 $w$ 施 ad 24 式 (9)，知 $w$ 逐点固定 $q^u[T^u]$。因此逐点固定 $R_u$，特别固定 $t_u$。反过来若 $w(t_u)=t_u$，在 $N$ 内用 $J$ 和 $w$ 施该式得 $w$ 逐点固定 $\widehat I_0[N]$。于是 (7) 给出 $w$ 逐点固定 $q^u[T^u]$。因此 $T^u$ 有无界集 $q^u[\Theta]$，其每项均被 $w$ 固定。又 $w$ 的低码在 $X$ 内，$T^u$ 用下一好层即能恢复 $w$，如 [主 01](../main/01-escape-and-stationarity.md)。这就证明 (2)。

把 (2) 用到 $w=L_v$，结合 (4) 得

$$
      T^v\subseteq T^u
           \iff L_v\in T^u
           \iff t_u\in R_v
           \iff R_u\subseteq R_v.
$$

若包含成立，(7) 还直接给出

$$
                    q^u[T^u]\subseteq q^v[T^v] .                 \tag{8}
$$

这里 $q^v[T^v]$ 含 $\widehat I_0[N]$ 和 $t_u$，且对求值闭合。特别，若 $T^u=T^v$，则 $q^u[H]=q^v[H]$，于是 $(q^v)^{-1}\circ q^u$ 在 $H$ 上为满的初等自同构，只能是恒等。由于 $q^u(L_u|V_\lambda)=q^v(L_v|V_\lambda)$，低图相同，故 $L_u=L_v$。此即第 1 项中的模型唯一性。

## 4. 精确的内部左因子

若 $T^v\subseteq T^u$，由 (8) 可以在 $T^u$ 内构成

$$
                    D=(q^v)^{-1}\circ q^u:T^u\longrightarrow T^v .
$$

这是初等映射，两张迭代图在 $T^u$ 中都能用其起始见证来定义。由 (5) 立刻有 $D\circ\widehat u=\widehat v$。在 $H$ 上令 $d=D|H$，则 $d\in T^u$、$d\circ u=v$。如 §2，它把 $L_u|V_\lambda$ 送到 $L_v|V_\lambda$，固定 $X_*,k|Y$。若在 $\lambda$ 以下无临界点，则低图 $L_u|V_\lambda$ 和 $L_v|V_\lambda$ 一致，故 $u=v$ 且 $D$ 为恒等。否则 $d$ 是保留两个参数的真见证。

反向只要 $d\in T^u$ 且 $v=d\circ u$，则

$$
                             L_v=d\cdot L_u\in T^u ,
$$

故 $T^v\subseteq T^u$。在 $T^u$ 内以 $L_u$ 为起始见证，§2 的单射性说明这样的 $d$ 唯一。也可用 (5) 在 $T^u$ 内看出 $D$ 正是 $d$ 的混合提升。此处的内部性不能删除，普通复合一般没有右消去律，例为 $J_1\circ J=J\circ J$。

## 5. 两条塔与有限缺项

若 $L$ 为任意同参数呈现，令 $L_n$ 为从它开始的有限移位。则 $M[L_n]$ 和 $N_n$ 两条递降塔互相共尾。每个固定的 $M[L_n]$ 由 (3) 的单种子判别包含所有充分晚的 $N_m$，因为 $I_m[X]$ 递增并为 $X_*$。另一方向因从 $L$ 开始的首次极限底集也为 $X_*$，相同论证适用。这一结论没有给出两塔重合或逐项对齐。

[34](34-fixed-seeds.md) 中的单项剔除正对应 $u=J_i$，此时 $t_u=d_i$。若 $E\subseteq\omega$ 余有限，则 $D_E=T^u$，其中 $u$ 为按降序复合遗漏的各项 $J_i$。因此 $T^v\subseteq D_E$ 当且仅当 $d_i\in R_v$ 对全部遗漏项成立。取 $E=[n,\infty)$，得到

$$
         T^v\subseteq N_n
         \iff I_n[X]\subseteq R_v
         \iff v=d\circ J^{\circ n}\quad(d\in N_n).
$$

这里按约定 $d$ 保留两个参数。取相反的包含，则 $N_n\subseteq T^v$ 的精确条件是 $t_v\in I_n[X]$，使 ad 24 的有限上界成为充要判据。

## 6. 种子的复合公式

低图 $t_u$ 也表示相应在 $Y$ 上的初等映射，其自然延拓在 $X_*$ 上记 $t_u^+$。有

$$
        t_u^+\circ q^u|X=I_0|X,\qquad
        t_u^+(t_u)=I_0(u|V_\lambda).
        \tag{9}
$$

第一式由 $q^u\circ u=I_0$ 及 $t_u=q^u(u|V_\lambda)$；第二式代入相应低码即得。特别

$$
           t_u^+[R_u]=I_0[X],\qquad
           R_u\cap\operatorname{ran}t_u^+=I_0[X].
$$

后式用 $R_u$ 对含 $t_u$ 的唯一原像操作闭合。$t_u$ 因 (9) 决定 $u$ 的低图，因此也决定 $u$。

对同样的 $u,v$ 有

$$
                     t_{u\circ v}=t_u\circ u(t_v) .             \tag{10}
$$

此处的 $u(t_v)$ 是 $M$ 上对低码的作用。令 $U=\widehat u$，$W=\widehat{u\cdot v}$，$p=u\circ v$。有 $L_p=U(L_v)=W(L_u)$，故

$$
                       q^p=U(q^v)=W(q^u)
$$

在所需有界层成立，均指在混合目标中由相应参数解释的首次极限。令 $y=u(t_v)$，$z=q^p(u|V_\lambda)$，则

$$
      y=q^p((u\cdot v)|V_\lambda),\qquad t_p=y\circ z .
$$

同时 $u\cdot v\in T^u$，所以按 (2) 它固定 $t_u$。将 $W$ 施于 $t_u=q^u(u|V_\lambda)$，得

$$
         t_u=q^p((u\cdot v)(u|V_\lambda))=y\cdot z .
$$

因此 $y\circ z=t_u\circ y$，即 (10)。这些等式只用有界图和它们自然延拓的定义同一性。

当 $v=d\circ u$ 为 (3) 的内部因子分解时，(2) 及 (10) 给出

$$
                          t_v=t_d\circ t_u .                     \tag{11}
$$

特别对每个 $r$ 满足 $t_u\in I_r[X]$ 时，有 $d\in T^u$ 使 $d\circ u=J^{\circ r}$，且

$$
                   g_{[0,r)}|Y=t_d\circ t_u .
$$

这里 $t_{J^{\circ r}}=g_{[0,r)}|Y$ 由 $q^{J^{\circ r}}|M=I_r$ 和有限应用恒等式得到，也可对 (10) 归纳。

应用也有完全相同形式的公式，

$$
                         t_{u\cdot v}=t_u\cdot u(t_v).           \tag{12}
$$

仍写 $w=u\cdot v$，$p=u\circ v=w\circ u$。把 $W=\widehat w$ 施于 (9) 第一式，因 $w(t_u)=t_u$，得到

$$
                            t_u^+\circ q^p|X=q^w|X .
$$

在 $w|V_\lambda$ 的低码处求值，左边为 $t_u^+(u(t_v))$，右边为 $t_w$，即得。此证明没有从 (10) 消去右因子。
