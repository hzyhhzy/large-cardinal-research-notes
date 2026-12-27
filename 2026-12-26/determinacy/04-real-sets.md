# 在外层精确识别 $N$ 的实数集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

假设外层 $V$ 满足 ZFC 加真类多个超紧基数。以下使用手稿 *A canonical model of set theory* 的结论。本稿给出其 Theorem 2.10 的反向论证，并说明带参数的理论不变性。不主张这些结论在现有文献中尚未出现。

## 1. 实数集恰好是外层 universally Baire 集

记 $\Gamma^\infty$ 为外层对每个集合强迫均有互补树的实数集。则

$$
                  \mathcal P(\mathbb R)\cap N=\Gamma^\infty.
$$

从左到右是手稿 Theorem 2.10。说明反向。取 $A\in\Gamma^\infty$，取超紧基数 $\kappa$，再取更高的 Woodin 极限 $\Lambda$。[Steel, The Derived Model Theorem, §§2–3 和 Theorem 4.3](https://math.berkeley.edu/~steel/papers/dm.pdf#page=19) 给出 $\mathrm{UB}_{\Lambda}=\mathrm{Hom}_{<\Lambda}$ 及该点类的尺度性质。因此存在 $A$ 上一列范数，其比较关系

$$
 R(n,x,y)\quad\Longleftrightarrow\quad x,y\in A\ \land\
                      \varphi_n(x)\leq\varphi_n(y)
$$

作为一个实数集属于 $\mathrm{UB}_{\Lambda}$，且该列为尺度。不必证明尺度本身在任意强迫下都有互补树。把每个预良序的商取序型，得到无跳号的规范范数 $\psi_n$。它们仍为尺度。这里所用的尺度条件是若 $x_i\in A$ 收敛且每个 $\psi_n(x_i)$ 最终稳定，则极限属于 $A$。

令 $T$ 是由这些比较关系规范定义的树，

$$
 (s,t)\in T\quad\Longleftrightarrow\quad
 \exists x\in A\ (s\subseteq x\ \land\
      t=\langle\psi_n(x):n<|s|\rangle),\qquad |s|=|t|.
$$

在 $V$ 中 $p[T]=A$。从一条分支逐层取见证并用尺度条件即可。用固定的可定义序数元组编码把 $T$ 编成序数集。

取 $\kappa$ 处可数平稳塔泛型 $G$，令 $j:V\to M\subseteq V[G]$ 为泛型超幂。固定 $A$ 和 $R$ 在大小 $\leq\kappa$ 强迫下的互补树。对 $C=A,R$ 均有

$$
                  j(C)=C^{V[G]}.
$$

事实上，给扩张中的一条正树分支，逐项对它的序数坐标应用 $j$，实数坐标不变，即得到 $j$ 像树的分支。这列序数在 $M$ 中，因 $M$ 在 $V[G]$ 中可数闭。负树同理，故得等式。

按手稿 Theorem 2.31 取共同扩张中的 $V$-泛型 $H\subseteq\mathrm{Col}(\omega,{<}\kappa)$。$V[H],V[G]$ 有相同可数序数列，因此既有相同实数，又对这些地面树的投影一致。预良序的商与相应的序型在这些传递模型间一致。由此 $j(T)$ 恰为 $V[H]$ 中用 $A^{V[H]},R^{V[H]}$ 通过上述无跳号规则构造的树。这一描述仅用固定地面树和序数参数。塌缩的齐次性决定每个序数元组是否属于结果，故 $j(T)$ 的序数码独立于 $G$。

手稿 Theorem 2.3(2) 给出 $T$ 的序数码是 canonical，故 $T\in N$。由 Proposition 2.4，$N$ 有所有外部实数，且对序数集上的可数列闭，所以 $p[T]^N=A$，证明完成。

该证明同样适用于 $\mathbb R^n$ 上的关系以及 $\mathbb R^\omega$ 上的获胜集，使用标准实数编码即可。

## 2. 带实数集参数的理论

若 $g$ 为任意集合强迫泛型，$A_1,\ldots,A_m\in\Gamma^\infty$，则对任意固定的一阶公式 $\chi$，

$$
 N^V\models\chi(A_1,\ldots,A_m)
 \quad\Longleftrightarrow\quad
 N^{V[g]}\models\chi(A_1^{V[g]},\ldots,A_m^{V[g]}).
$$

可加入手稿的 club 谓词。还可带地面实数常元，因为塔嵌入固定实数。

这里 $A^*$ 表示用互补树作出的通常泛型解释。对任意再强迫，可在地面一次选择对两步迭代互补的树。中间投影与原解释相同，由搜索同一实数同时落在一正一负树中的树良基性可知。也因此 $A^{V[g]}$ 在 $V[g]$ 中 universally Baire，并由第 1 节属于 $N^{V[g]}$。

选充分高的超紧 $\kappa$，使给定强迫大小小于 $\kappa$。手稿 Theorem 2.3(3)–(4) 的嵌入把每个 $A_i$ 送到相应塌缩扩张中的泛型解释，理由同第 1 节。齐次性于是给出对所有此类塌缩泛型的理论等价。对 $V[g]$ 重复同一论证，取地面与 $V[g]$ 的共同塌缩扩张，如手稿 Theorem 2.5。所有常元在共同扩张中一致，即得所述结论。

这证明了给定参数族的公式保持。它没有指定从 $N^V$ 到 $N^{V[g]}$ 的全域初等映射，未对一般高秩参数给出泛型解释。

## 3. 关于内外层

[Larson–Sargsyan–Wilson, Remark 1.2](https://paulblarson.github.io/every-set-uB.pdf#page=3) 还回顾了在 ZF + DC + AD$^+$ 加 $\omega_1$ 超紧下，每个实数集都有**内部**的普遍 Baire 性质。第 1 节回答的是不同的问题，即哪些**外部**实数集被 $N$ 收入。[下一稿](05-canonical-image-tables.md) 给出一类有共同内外树见证的加强结论。
