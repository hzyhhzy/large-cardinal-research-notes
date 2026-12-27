# 大小两层样本与正规性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本文的第 1、2 节在 ZF + DC 中。对 $D_X=[X]^{\le\omega}$，称 $D_X$ 上的细、可数完备、对角正规的超滤子为 $X$ 上的测度。允许 $X$ 有限或空，此时相应主超滤子可用。

## 1　从共同底集得到一致的局部测度

令 $X\ne\varnothing$，假定 $U$ 是 $X$ 上的测度。则

$$
                 p_* U=U\quad\text{对一切满射 }p:X\to X,                 \tag{1}
$$

这里 $p_*U$ 指按 $a\mapsto p[a]$ 的推前。

**引理。** 对每个可由 $X$ 满射的非空集合 $S$，任意满射 $f:X\to S$ 给出同一个测度 $U_S=f_*U$。若 $t:S\to T$ 是满射，也有 $t_*U_S=U_T$。只要模型内存在这些满射即可，不需要一张统一选取它们的表。

证明。给满射 $f,g:X\to S$，对每个 $x$ 有 $f(x)\in g[a]$ 几乎处处，因为可以对这个 $x$ 单独取一个原像并用细性。按 $x$ 对角交给 $f[a]\subseteq g[a]$ 几乎处处。反向相同，故推前相等。取 $g=\mathrm{id}_X$ 就得到 (1)。复合给出第二个结论。细性和可数完备性直接传递。正规性只要对大集族 $A_s$ 把 $A_{f(x)}$ 的原像按 $x$ 对角交。证毕。

特别地，在 [10](../main/10-canonical-transfer.md) 的 $K$ 以及假设存在某个 $W$ 上测度的 $K_0$ 中可用此引理，无须测度的唯一性或内部 club 描述。

## 2　两种外层积分

给集合 $Z$，令

$$
 \mathcal I_X(Z)=\{\varnothing\}\cup\{S\subseteq Z:\exists p:X\twoheadrightarrow S\}.
$$

由第 1 节给出统一的 $U_S$。对 $A\subseteq D_Z$，记

$$
                     v(A)=\{S\in\mathcal I_X(Z):A\cap D_S\in U_S\}.
$$

这是保补、保可数交的映射。更有精确公式

$$
 v(\mathop{\triangle}_{z\in Z} A_z)=
 \left\{S:\forall z\in S\; S\in v(A_z)\right\}.                        \tag{2}
$$

右向左用 $U_S$ 的正规性。左向右对固定 $z\in S$ 再交其出现事件，使用细性。

**定理。** 若 $\mathcal I_X(Z)$ 上有一个细、可数完备、按 $z\in Z$ 对角正规的超滤子 $D$，则 $A\mapsto[v(A)\in D]$ 是 $Z$ 上的测度。上述公式甚至说明只需在值域 $\{v(A):A\subseteq D_Z\}$ 上给出这样的超滤子，并且只对模型内有统一原像族的对角交与可数交要求封闭。反向，若 $Z$ 已有测度，沿 $D_Z\subseteq\mathcal I_X(Z)$ 即得这样的 $D$，假定 $X$ 可满射到 $\omega$。有实质内容的充分条件是从**不可数**样本上的外层紧致性出发。

例如令 $Z=X^\omega$，以某个 $\mathcal A\subseteq\mathcal P(X)$ 为外层索引，要求每个 $a\in\mathcal A$ 都有 $a^\omega\in\mathcal I_X(Z)$。给 $\mathcal A$ 上细、可数完备的超滤子 $D$，并要求

$$
 \forall (H_z\in D:z\in X^\omega)\quad
 \{a:\forall z\in a^\omega\ a\in H_z\}\in D.                           \tag{3}
$$

如此按 $a\mapsto a^\omega$ 推前就能应用定理，细性对固定 $z$ 用可数交。(3) 正是该推前的对角正规性。取 $a\ne\varnothing$ 时，$a$ 可由 $a^\omega$ 的常值序列重建，故这个等价是双向的。在选择公理下，若 $D$ 自身对 $X$-指标正规，则给每个坏 $a$ 选 $z_a\in a^\omega$ 见证失败，各坐标逐一按正规性常值，再求可数交，得到矛盾。没有 AC 时，若 $D$ 是外部 ZFC 正规细、可数完备超滤子对内部集合的限制，相同证明仍然有效，只须 $X^\omega$ 在内外一致。

在 ZF 中还有一个直接充分条件。若 $D$ 由初等嵌入 $i$ 从种子 $i''X$ 派生，嵌入对 $X^\omega$、其子集及所用族适用，则 (3) 自动成立。任何目标中值域在 $i''X$ 内的 $\omega$-列均逐项拉回到源中的一条 $\omega$-列，再由 $i(\omega)=\omega$ 得该列是某个 $i(z)$。这里源取全集，或须保证拉回列在源中。逐个 $z$ 应用派生测度定义即可。

这些充分条件不能拿可数的 $a$ 来实现。若 $X$ 不可数，$H_z=\{a:a\ne\operatorname{ran}(z)\}$ 各自大，但每个非空可数 $a$ 都被某个 $z\in a^\omega$ 枚举。这和 [交叉核查中的反例](../cross-checks/ad/02-set-base-obstruction.md) 一致。

## 3　只有外界大样本而无内部测度时

采用 [10](../main/10-canonical-transfer.md) 的记号，另以 [determinacy/02](../determinacy/02-external-games.md) 的树对结论和其所引的 Neeman 定理为条件输入。对 $A\in K_0$、$A\subseteq D_B$ 和外部大小至多 $\lambda$ 的任意 $S\subseteq B$，**外部**的 $A\cap D_S$ 含 club 或与 club 不交。这一观察由 games 分支提出。对 $K$ 同样成立。[12](../main/12-determinacy-with-i0.md) 的 $\mathcal P(B)$ 相等及 $B\to D_B$ 满射将结论传给 $D$。

若 $S\ne\varnothing$，以 $t:V_\lambda\to B$ 满射到 $S$。令

$$
                        A_t=\{a\in D_{V_\lambda}:t[a]\in A\}.
$$

$t$ 的每个值均为 $V_\lambda$ 的子集，故其图可用 $X=V_{\lambda+1}$ 内单个对象编码。对 $V_\lambda$ 上 countable club 的所有操作代码都在 $X$ 内。若 $A_t$ 不满足二分，连同 $A$ 的构造记录及 $t$ 的代码，按 10 的局部化和逆极限反射取下端反例 $\bar A,\bar t$。下端 $\bar A\in W$，而 $\bar t$ 未必属于 $W$，所以不能直接对 $\bar t$ 推前。这里还须处理 $\bar S$ 不是 $W$ 中集合的情形。

在 $V_\lambda$ 中对 $\bar B^\omega$ 上的胜负集 $\{x:\operatorname{ran}(x)\in\bar A\}$ 使用该分支的树对结论。将两棵树的每一层逐字母沿 $\bar t$ 拉回。它们在同样的坍缩扩张里仍投影互补，因为对任一新列有逐坐标的像列。再用 Neeman 定理得 $(V_{\bar\lambda})^\omega$ 上的拉回游戏确定。对胜策封闭的可数样本含 club，另一方在这样的样本上枚举样本即可。因此 $\bar A_{\bar t}$ 含 club 或与 club 不交，矛盾。回到上端推往 $S$，在 $V_\lambda$ 字母表的封闭运算中加入 $\operatorname{ran}(t)$ 点的固定代表选取操作。由这些操作定义的可数闭包限制在代表集上仍给出一族可数个有限元运算，故正负任一侧的 club 投影都含 club。空集情形直接。

这里必须拉回**树对**。全字母表上的一个胜策可能离开子字母表，原有的 club 二分也不能直接限制到任意子集。第 3 节不依赖 $K_0$ 内已有 $W$ 上的测度，但没有证明第 2 节所需的外层超滤子存在。只用第 1、2 节的内部论证也不需要本节的额外条件输入。
