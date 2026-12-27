# 92　哪些正规测度能向外延长，秩有一个精确判据

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在[91](91-the-previous-rank-ceiling-becomes-the-first-disagreement.zh-CN.md) 的配置下，写 $K=K_a^V$，$K'=K_a^W$，$I:W\to W'$ 为第二轮映射。上标 V 表示外部，本文关于 a 上的集合和比较秩的外部计算在 $V_d$ 内均正确。对 a 完备超滤 B，记 $\rho(B)$ 为[早期稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的比较秩。对 W 中的对象用 $\rho^W$ 表示 W 的计算。延长 E 指一张外部超滤 B，满足 $B\cap W=E$。在本篇的精确等价中，外部延长要求 a 完备且含外部全部 club。

## 一　利用稳定像配对两套超滤

对任一外部 a 完备超滤 B，都可取 i 充分晚使 $q_i(B)=B$。因为 $q_i$ 固定 a，并最终固定 $\rho(B)$，而 a 完备超滤都在旧稿 63 的比较域中，见[早期稿 25 第一节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。于是可以定义

$$
                           B^*=e_i(B)\in W .
$$

这里允许 B 本身不在 W。由 90 第二节，星号不依赖 i，在外部这些超滤上单射，且

$$
                       \rho^W(B^*)=I(\rho(B)).
\tag{1}
$$

对任意 W 中的 a 完备超滤 E，

$$
  E=B^*\text{ 对某个外部 a 完备超滤 B 成立}
                        \quad\Longleftrightarrow\quad
                           \rho^W(E)\in I[K].
\tag{2}
$$

只需证充分性。写 $\rho^W(E)=I(\beta)$，$\beta<K$。取 i 充分大使 E 在 $e_i$ 的值域中且 $e_i(\beta)=I(\beta)$、$q_i(\beta)=\beta$。这是 90 式 (5) 和 91 式 (6)。设 $E=e_i(B)$。由初等性 B 是 a 完备超滤且 $\rho(B)=\beta$。故 $q_i(B)=B$，得 $E=B^*$。在该配对下，正规性、含全部 club、集中在不可数正则基数上等一阶条件，按两处模型各自的含义由初等性双向保持。

## 二　何时星号就是真实限制

若外部 B 还含 a 上所有 club，则

$$
                              B^*=B\cap W .
\tag{3}
$$

取 i 充分大使 $q_i(B)=B$。由旧稿 63 第五节的对角递归，

$$
                F_i=\{\alpha<a:q_i(\alpha)=\alpha\}\in B.
$$

$F_i$ 在 a 中无界，所以它的极限点集为 club。又 a 是封闭的，a 以下的不可数基数含一条 club。确实每个 $\xi<a$ 的后继基数小于 a，可由 $V_\eta$ 中的良序码对某个 $\eta<a$ 作编号，再用封闭性。由 91 式 (2)，

$$
      F_i\cap\operatorname{acc}(F_i)\cap\operatorname{Card}_{>\omega}
                   \ \subseteq\ \{\alpha<a:e_i(\alpha)=\alpha\}.
$$

于是右边也在 B。对 $X\in\mathcal P^W(a)$，写 $X=e_i(Y)$，必要时先增大 i 以便 X 在值域中。上面的 B 大集上 $X,Y$ 一致，所以

$$
       X\in B\iff Y\in B\iff X\in e_i(B)=B^* .
$$

这证明 (3)。

**定理。** 若 E 在 W 中为 a 上的正规测度，则下列三条等价。

1. E 有外部正规测度延长。
2. E 有含外部所有 club 的外部 a 完备超滤延长。
3. $\rho^W(E)\in I[K]$。

在这些条件下，第 2 条允许的延长唯一，且本身正规。第 1 条到第 2 条只用正规测度包含 club。余下由 (2)、(3) 及第一节的初等性得到。去掉正规性、只要求 E 在 W 中含全部 club，仍有第 2 条和第 3 条的等价与唯一性。

另一种充分条件是外部 B 集中在外部不可数正则基数上。对 $F_i$ 中的这种 $\alpha$，从任意界以下的更大起点迭代 $q_i$ 可见 $\alpha\in\operatorname{acc}(F_i)$，故 (3) 的证明仍成立。

## 三　高于旧高度时排除任意完备延长

若 $\rho^W(E)\ge K$，则 E **没有任何**外部 a 完备超滤延长，连含 club 也不要求。否则对延长 B，将 W 中的 $a\to a$ 函数按相同代表送入外部商，得保序单射。因此由早期稿 25，

$$
 \rho^W(E)\ \le\ \operatorname{otp}(({}^aa)^W/E)
       \ \le\ \operatorname{otp}({}^aa/B)\ <\ K .
$$

内外两种商并不要求同长。低于 K 的遗漏秩只按第二节的精确条件排除延长，本文没有把本段的较强结论直接推到那些秩上。

## 四　两种秩均真实共尾，且在旧高度内交错

在[79](79-the-whole-family-as-an-incoming-seed.zh-CN.md) 取样时同时要求[77 式 (3)](77-every-prefix-splits-and-forbids-disintegration.zh-CN.md) 的 $n=0$ 结论。这只需再取一个 M 大集。于是外部正规测度的秩在 K 中共尾。事实上用到的测度可以要求集中在不可数正则基数上，因为它们由移动 a 的实际图在种子 a 处给出。

令 R 为外部所有这些正规测度的秩组成的集合，包括所有满足所述条件的测度，不限于所取族。它由 a 唯一定义，故被所有 $q_i$ 固定。它是序数集，因此 $R\in W$。由 88，K 在 W 中正则，所以 R 的序型恰是 K。写 $r:K\to R$ 为递增枚举。它也在 W 中，且由各 $q_i$ 固定。W 内按同一定义得到秩集和枚举 $R',r'$，于是

$$
            R'=e_0(R)=I(R),\qquad r'=e_0(r)=I(r),
                 \qquad\operatorname{dom}r'=K'.
$$

由 91 式 (7)，$I[K]$ 在 K 内共尾。对 $\beta<K$ 有

$$
                       r'(I(\beta))=I(r(\beta))<K .
$$

所以 $r'[K]\subseteq K$，且 $r'(\alpha)\ge\alpha$ 对每个下标成立。对任一 $\alpha<K$，

$$
              r'(\alpha)\in I[K]\quad\Longleftrightarrow\quad
                                \alpha\in I[K].
\tag{4}
$$

反向已证。正向若 $r'(\alpha)=I(\gamma)$，取逆像时用 $r'=I(r)$ 的单射性及 $I(\gamma)\in I(R)$ 即可。

临界点 $\delta$ 不在 I 的值域中。对任意 $\beta<K$，$I(\beta)+\delta<K$，且也不在 I 的值域中。否则在值域内对两个序数作唯一的左减法就能取出 $\delta$。由 (4)，旧 K 内共尾地有两类真实的正规测度秩。一类有唯一正规延长，另一类无含外部全部 club 的 a 完备延长。更高的 $[K,K')$ 中，W 的正规测度秩仍共尾，且逐张排除任意外部 a 完备延长。

这是不同模型之间对同一个 a 的比较。W 内部的测度并不需要由 W 自己标出哪些能向外延长。
