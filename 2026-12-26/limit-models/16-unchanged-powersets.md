# 哪些旧集合完全没有新子集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [12](12-limit-cover.md) 与 [14](14-prikry-commutation.md) 的假设和记号。$M=L(X)$ 是原始底模或所列的确定性底模，$P=M_\omega$，$G=P[J_\omega]\subseteq M$，$q=\widehat J_\omega:G\to G_1$ 为扩张后的一步超幂，$Q$ 为 $Z$ 上种子超滤子，$s=\widehat I_{\omega,\omega+\omega}$。$\operatorname{crit}(q)=\lambda$，在 $G$ 中 $\lambda$ 正则，在 $M$ 中共尾度 $\omega$。记 $W_\rho=V_\rho^G=V_\rho^M$（$\rho<\lambda$）。$V$ 专指一开始的外部 ZFC 宇宙，基数上标 $V$ 的地方要用它的选择公理。

## 1　模型内的判据

**定理 1。** 对任一 $Y\in G$，以下等价。

1. $q(Y)=q[Y]$。
2. 对每个 $G$ 内的 $F:Y\to Q$，有 $\bigcap_{y\in Y}F(y)\in Q$。空交按 $Z$ 计。
3. $s(Y)=s[Y]$。
4. $\mathcal P^M(Y)=\mathcal P^G(Y)$。
5. $([Y]^{\le\omega})^M=([Y]^{\le\omega})^G$。
6. $({}^\omega Y)^M=({}^\omega Y)^G$。

前四条不要求 $Y$ 在任一模型中可良序。$q[Y]$ 用 $G$ 内的一步超幂映射逐点计算，未预设这个像属于 $G_1$。

**证明。** 第 1 条推出第 2 条，只需把种子 $a$ 代入

$$
       q\left(\bigcap_{y\in Y}F(y)\right)
                     =\bigcap_{t\in q(Y)}q(F)(t).
$$

若第 1 条失败，取 $q(Y)\setminus q[Y]$ 的成员，写成 $q(f)(a)$，$f:Z\to Y$ 属 $G$。由超幂表示，必要时把例外点改为固定默认值。此时对每个 $y\in Y$，有

$$
                         Z\setminus f^{-1}[\{y\}]\in Q .
$$

这些集合的交为空，排除第 2 条。

第 1 条是 $G$ 内用种子超滤子定义一步超幂的集合断言。沿扩张迭代搬运到每个后继步骤，得每次都把上一步的 $Y$ 像逐点送满。由 [Schlutzenberg，Theorem 4.4 和 Definition 6.3](https://arxiv.org/pdf/2006.01077#page=26) 的扩张直接极限，每个 $s(Y)$ 成员都有某个有限步骤的代表，因而来自 $Y$ 的一个元素，得第 3 条。反过来，若 $q(Y)$ 有不在 $q[Y]$ 中的元素，沿从 $G_1$ 开始的尾迭代其像仍不在 $s[Y]$ 中，因为尾映射为单射。

现在假定第 3 条，令 $T=\mathcal P^G(Y)$。按 [12 §1](12-limit-cover.md) 的稳定性，取同一个充分大的 $n$，有

$$
              I_n(Y)=s(Y),\qquad I_n(T)=s(T).
$$

任取 $D\in\mathcal P^P(s(Y))$。在 $G$ 中用集合图 $s|Y$ 定义

$$
                    C=\{y\in Y:s(y)\in D\}.
$$

则 $C\in T$，且 $s(C)=D$。最后的等式利用 $s(C)\subseteq s(Y)=s[Y]$，对每个 $s(y)$ 检验即可。于是

$$
              \mathcal P^P(I_n(Y))=I_n(T).
$$

右边到左边的包含也直接由 $T\subseteq\mathcal P^M(Y)$ 及初等性给出。沿 $I_n:M\to P$ 反射就得第 4 条。此处没有要求 $I_n|Y=s|Y$ 从某一步起逐点一致，也没有要求 $s|Y\in P$。

第 1 条自动对 $\omega\times Y$ 成立，因为 $q$ 固定 $\omega$ 及每个自然数。由已经证明的蕴涵，$\omega\times Y$ 没有新子集，故没有新列，也没有新的至多可数子集。

最后仍用第 1 条失败时的 $f$。在 $M$ 中令

$$
                           y_n=f(x_n)
$$

其中 $\vec x$ 是 [iterations 03](../iterations/03-prikry-presentation.md) 的实际泛型列。每个值只出现有限次，因上述纤维补集在 $Q$ 中。按最小下标选出互异子列 $y_{n_i}$。集合

$$
                      C=\{y_{n_{2i}}:i<\omega\}
$$

属于 $M$ 且至多可数。若 $C\in G$，则 $f^{-1}[C]\in G$。由准确尾判据，$y_n\in C$ 的真值最终恒定，这与两条交错子列相矛盾。因此第 4、5 条均失败，而第 6 条若成立就能在 $G$ 中由同一列重建 $C$。证毕。

**推论。** 满足第 1 条的集合对旧子集、旧满射像、有限积及按满足同一条件的旧指标集作的旧族并封闭。还对 $G$ 内的幂集运算封闭。最后一项的证明是在 $G$ 中将任意 $D\in q(\mathcal P^G(Y))$ 沿 $q|Y$ 拉回，再用 $q(Y)=q[Y]$ 逐点送回。若 $Y$ 是序数的集合，则第 1 条恰好当 $\operatorname{otp}(Y)<\lambda$。将 $Y$ 换成其序型即可检验。序型等于 $\lambda$ 时像中已有额外的 $\lambda$ 本身。

## 2　与外部大小精确一致

下面另用三个输入。

* $G$ 与 $M$ 分别满足每个非空集合可由某个序数乘 $X_*$、某个序数乘 $X$ 满射。$M$ 内有 $X\twoheadrightarrow X_*$。见 [12 §1](12-limit-cover.md) 及 [主稿 12](../main/12-determinacy-with-i0.md) 的定义码论证。
* 每个外部至多可数的 $X$ 列都在 $M$。$M$ 中从 $W_\rho$ 到 $X$ 的函数可用单个 $X$ 元素编码，按输入标记输出集合的各个元素即可。
* 对每个外部大小小于 $\lambda$ 的 $C\subseteq X$，存在 $\rho<\lambda$ 和 $M$ 中 $p:W_\rho\to X$，满足 $C\subseteq\operatorname{ran}p$。原始底集可在外部直接枚举 $C$，把序列平编码。确定性底集用 [04](04-small-copies.md) 以及 [08 §1、§6](08-successor-measure.md)，在共尾多的小覆盖点中取大于 $|C|^V$ 的一个即可。

**定理 2。** 在这些输入下，对 $Y\in G$，定理 1 的各条均等价于下列各条。

7. $|Y|^V<\lambda$。
8. 在 $G$ 中存在 $\rho<\lambda$ 和满射 $W_\rho\to Y$。
9. 在 $M$ 中存在 $\rho<\lambda$ 和满射 $W_\rho\to Y$。

空集可取 $\rho=0$。以下假设 $Y$ 非空。

**先说明第 7–9 条。** 若第 7 条成立，在 $M$ 取 $p:\eta\times X\twoheadrightarrow Y$。按每个 $y$ 的最小可用序数坐标，所需序数集的序型绝对小于 $\lambda$。故可把序数参数吸收入 $X$，得 $M$ 内 $X\twoheadrightarrow Y$。在外部对每个 $y$ 取一个原像，对这些原像用小覆盖，合成得第 9 条。

若在 $M$ 中给出第 9 条的满射 $p$，取充分晚的 $n$，使 $I_n(W_\rho)=W_\rho$、$I_n(Y)=s(Y)$。于是在 $P\subseteq G$ 中有 $I_n(p):W_\rho\twoheadrightarrow s(Y)$。在 $G$ 中沿 $s|Y$ 对落入 $s[Y]$ 的值拉回，其他位置补上默认值，得到第 8 条。这里不预设 $s(Y)=s[Y]$。第 8 条给第 7 条，因为外部 $|V_\rho|<\lambda$。同时第 8 条给第 1 条，因为 $q$ 对 $W_\rho$ 逐点固定，而此性质对满射像保留。

**从第 1 条推出第 7 条。** 先在 $G$ 中用 $X_*$ 及序数编码 $Y$。最小可用序数坐标形成的集合是 $Y$ 的一个满射像，按第 1 节推论其序型小于 $\lambda$。于是 $G$ 内有 $X_*\twoheadrightarrow Y$，故在 $M$ 内有满射 $p:X\to Y$。

如果 $|Y|^V\ge\lambda$，在外部取共尾于 $\lambda$ 的严格递增不可达基数列 $\langle\kappa_n:n<\omega\rangle$，例如原 I0 的临界列。对每个 $n$ 取 $\kappa_n$ 个不同的 $Y$ 成员并选其 $p$-原像。小覆盖给出 $\rho_n<\lambda$ 及 $M$ 中的 $h_n:W_{\rho_n}\to X$ 覆盖这些原像。整列 $h_n$ 可同时取在 $M$ 内，理由是逐项连同 $\rho_n$ 编码为 $X$ 元素，使用外部可数 $X$ 列封闭。令

$$
                        A_n=p[h_n[W_{\rho_n}]].
$$

这是一列 $M$ 中的 $Y$ 子集，满足 $|A_n|^V\ge\kappa_n$。由第 1 节对 $\omega\times Y$ 的结论，该列作为整体属于 $G$。每一项 $A_n$ 在 $M$ 中满足第 9 条，故在 $G$ 中满足第 8 条。在 $G$ 中遂可计算

$$
                 \beta_n=\min\{\rho<\lambda: W_\rho\twoheadrightarrow A_n\}.
$$

由于 $\kappa_n$ 外部不可达，$\beta_n\ge\kappa_n$。这给 $G$ 中的 $\lambda$ 一条可数共尾列。但它是 $q$ 的临界点，在 $G$ 中正则。矛盾。证毕。

## 3　两个转移

其一，若 $N=M[J]$，$q_0=\widehat J:N\to N_1$，$c=\operatorname{crit}(J)$，把第 1 条与第 8 条的等价沿 $\widehat I_0:N\to G$ 反射，得到 $N$ 内对一切 $A$ 的判据

$$
      q_0(A)=q_0[A]\quad\Longleftrightarrow\quad
                 \exists\rho<c\ \ V_\rho^N\twoheadrightarrow A .
$$

为避免类记号，可把左边等价改写为初始种子超滤子对 $A$ 指标交完备，见定理 1 开头的证明。这里没有直接把外部基数上标 $V$ 沿嵌入搬运。

其二，对 [15](15-sparse-ultrafilters.md) 的原始底集和任意无限子列模型 $M_D=G[\vec x_D]$，第 4–6 条把 $M$ 换成 $M_D$ 后仍等价于同一第 1 条。无新集合方向由包含立即得到。反向把第 1 节的 $f$ 用在子列上，准确尾判据仍成立。所以不同无限子列在每个旧 $Y$ 上是否添加子集的答案完全一致。这一结论没有断言所加的子集相同。
