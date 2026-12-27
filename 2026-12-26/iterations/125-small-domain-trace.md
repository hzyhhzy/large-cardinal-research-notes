# 哪些极限底层超滤子在外层仍可数完备

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [124](124-first-product-disagreement.md) 的 $\mathcal L_m$、$P$、$M$、$Y$。这里 $D\in Y$ 是一个可数完备超滤子。按 $Y$ 内的良序转到某个 $\rho<\lambda_*$ 上。

**定理。** 下列两条等价。
1. $D$ 对 $M$ 仍可数完备。指 $M$ 中每个 $D$ 成员的可数列交非空，不要求它测量所有新子集。
2. $D$ 有一个成员在 $Y$ 中大小严格小于 $\lambda$。

在这些等价条件下，对所有序数都有

$$
                       p_D^P=p_D^{\mathcal L_m} .                 \tag{1}
$$

这也等于 $M$ 中取迹逆延拓 $\bar D$ 的序数超幂。这里没有将 (1) 写成第三个等价条件。124 已经给出一类必然失去 (1) 的超滤子，但失外部完备性的一般情形尚待判别。

## 1. 小集中判据

$P,G$ 有同一 $Y$，且 $\rho$ 的全部子集在 $Y$ 中。若 $D$ 对 $M$ 可数完备，用 [极限模型 13](../limit-models/13-trace-extensions.md) 得 $M$ 中的完整延拓 $\bar D$。在 $M$ 中有单射 $f:\rho\to\lambda$，因为 $|\lambda_*|^M=\lambda$。由该文式 (2)，模 $\bar D$ 可将 $f$ 改成 $G$ 中的 $g:\rho\to\lambda$。由于 $g\in Y$，这也是 $P$ 中的图。然而 $g$ 未必处处单射，甚至其单射限制的大集未必属于 $P$。下面补足这个问题。

在 $M$ 中 $\operatorname{cf}\lambda=\omega$，故可取 $\delta<\lambda$ 在一个大集上严格压住 $g$ 的值。改掉其余值后令 $g:\rho\to\delta$，仍在 $Y$，则 $D'=g_*D\in V_\lambda$。在 $M$ 中取 $h:\delta\to\rho$ 使 $h\circ g$ 模 $\bar D$ 为恒等，用原来的单射 $f$ 取逆即可。因为 $\delta$ 的幂集完全相同，$g_*\bar D=D'$。再用 ad 13 式 (2)，模 $D'$ 将 $h$ 换成 $G$ 中的函数 $h'$，其秩仍小于 $\lambda_*$，故 $h'\in Y$。于是

$$
                       \{z<\rho:h'(g(z))=z\}\in D .
$$

这个集合在 $Y$ 内由 $\delta$ 单射编号，得到第 2 条。

反向，若有这样的旧小集，取 $Y$ 中双射把限制测度移到某个 $\delta<\lambda$，成为 $V_\lambda$ 的测度。因为 $\delta$ 的全部子集及可数列在 $V_\lambda$，它在 $M$ 中仍可数完备。由同一双射送回，就得到原测度的外部完备性。

## 2. 一致性

由第 1 节的旧双射只需处理 $D\in V_\lambda$、$\rho<\lambda$。对 $M$ 中任意 $f:\rho\to\alpha$，由 ad 13 式 (2) 可模 $D$ 换成 $G$ 中的同类型函数。按 [主 22 §1](../main/22-intersection.md) 的第 2 条，经 $\widehat I_0:N\to G$ 传递，$G$ 中任何从 $X_*$ 到 $P$ 的函数均属于 $P$，列的值不必有 $\Theta$ 以下的秩界。尤其这里的 $G$ 函数属于 $P$。故 $M,P$ 的序数商一致。

另一方面，按 [124 §2](124-first-product-disagreement.md) 在 $\mathcal L_m$ 取 $g:\lambda_*\to\alpha$ 覆盖 $f$ 的值域。因为现在 $\alpha$ 任意，不再说 $g\in P$。在 $M$ 内取 $t:\rho\to\lambda_*$ 记录最小原像下标，由上一段模 $D$ 换成 $P$ 中的 $t'$。在 $P$ 里用 $\operatorname{cf}\lambda_*=\omega$ 及 $D$ 的完备性，把 $t'$ 改成有界值域的等价代表，故属于 $Y$。那么 $g\circ t'$ 就是 $\mathcal L_m$ 中的代表。商序型相同，证明 (1)。

## 3. 不可直接从大域推出不一致

$\lambda$ 的正规测度按 124 给出 (1) 失效。但例如 $Y$ 中 $\lambda_1$ 上的正规测度，尽管不满足本稿的外部完备性，仍逐点固定 $\lambda$，所以 124 的两个超幂在 $\beta_\infty$ 处都连续。要判断它们是否在更高处不同，需另作论证。
