# $\lambda$ 与 $\Theta_B$ 之间的 club 迹

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[08](08-successor-measure.md) 的原子论证有两个推广。一是同时处理 $\Theta_B$ 以下、内部共尾度大于 $\lambda$ 的所有序数。二是把外层已知的某些测度取迹，得到**确实属于**较小模型的测度。对 $L(V_{\lambda+1})$ 的原型见 [Woodin 的结果，Cramer 所述 Theorem 22](https://sites.math.rutgers.edu/~ssc127/papers/i0history.pdf#page=14) 和 [Goldberg，§5.1](https://arxiv.org/pdf/2006.01084#page=32)。这里把不依赖底集良序的论证写出，特别区分 $P$ 正则性和 $V$ 正则性。

## 1　内部原子

用 [10](10-top-coloring.md) 第 2 节的任一模型 $P$ 及其有限移位 $e_n$，令 $\theta=\Theta_B^P$。采用 [04](04-small-copies.md) 的小覆盖及 [08 §6](08-successor-measure.md) 的星号版本。除非加上上标，概念都在 $P$ 中计算。

令

$$
      \lambda<\operatorname{cf}(\gamma),\qquad
      \gamma<\theta,\qquad \rho<\operatorname{cf}(\gamma)
$$

且 $\rho$ 是任一无限正则基数。记 $E=E^\gamma_\rho=\{\alpha<\gamma:\operatorname{cf}(\alpha)=\rho\}$，$I=\operatorname{NS}_\gamma\restriction E$。则 $I$ 对 $W$ 指标及任意序型小于 $\lambda^+$ 的并封闭，且 $E$ 模 $I$ 可分为少于 $\lambda$ 个原子。任一原子 $T$ 都给出一个含全部尾段、全部 club 的超滤子

$$
                    U_T=\{A\subseteq\gamma:T\setminus A\in I\}
$$

有相同两类完备性。

**证明。** $E$ 平稳，由任一 club 内连续递归长度 $\rho$ 的增列即可。为验证 $I$ 的完备性，重用 08 §2 的最小定义码及小覆盖。该节的交集确为 club 可以直接在 $P$ 中验证。若给定内部的 $(C_i:i\in Z)$ 都是 club 且 $|Z|^V<\lambda$，每个

$$
               \{\min(C_i\setminus(\beta+1)):i\in Z\}
$$

的自然序型绝对小于 $\lambda$，故在 $\gamma$ 中有界。反复取严格大于前一点且不低于这些值的点，$\omega$ 步的上确界属于全交。其余分段和 DC 论证不变。这没有假定 $\gamma$ 在 $V$ 中正则。

取充分大的 $n$ 使 $e_n$ 固定 $\gamma,\rho$。按 [10 §2](10-top-coloring.md) 的移位性质这是可行的。写 $c=\operatorname{crit}(e_n)<\lambda$。给 $P$ 中的满射 $p:B\to\gamma$，由 $e_n(p)$ 和 $e_n|B$ 逐点复原 $e_n|\gamma\in P$。它的极限闭点形成 club。若 $\alpha\in E$ 是这种点，则 $e_n(\alpha)=\alpha$。确实，从 $\rho$ 到 $\alpha$ 的递增共尾函数 $f$ 给出 $e_n(f)$，而 $e_n[\rho]$ 在 $\rho$ 共尾，不要求逐点固定 $\rho$。沿 $e_n[\rho]$ 计算其上确界即可。

因此不能把 $E$ 分为 $c$ 个平稳集。对这样的分割施 $e_n$，在像分割的第 $c$ 块取一个上述不动点，即与原分割所属块的指标被固定冲突。现在取 [08 §1](08-successor-measure.md) 的小覆盖点 $\delta>c$。对 $W_\delta$ 指标的内部子集族，按出现模式分割 $E$，仍只有外部少于 $\lambda$ 个模式，非平稳块的并仍零，平稳块少于 $c$ 个。因 $c$ 外部不可达，族中不同模 $I$ 类的外部数目小于 $c$。按 08 §4 的递归与小覆盖，存在穷尽所有类的 $W_\delta$ 指标族。该族的平稳模式块就是少于 $c$ 个的原子。

第 1 节本身不保证所有回落函数几乎处处有界。若 $T$ 中 $r$ 取值不超过 $\beta$ 的部分对每个 $\beta<\gamma$ 都非平稳，要一次取对角交会碰到 $\gamma$ 个 club 的选择问题。下节在另选的原子上解决这个问题。

## 2　保留外部平稳性的原子

对 $\rho=\omega$ 总可选一个在 $V$ 仍平稳的原子。先看

$$
                         \operatorname{cf}^V\gamma>\lambda.
$$

否则 $\lambda$ 的奇异性给 $\operatorname{cf}^V\gamma<\lambda$。从 $p:B\twoheadrightarrow\gamma$ 在外部取共尾多、小于 $\lambda$ 个原像，用小覆盖得 $P$ 中一个 $W_\delta\to B$ 的像包含这些参数。它经 $p$ 的像在 $\gamma$ 共尾，却有序型小于 $\lambda$，违反 $\operatorname{cf}^P\gamma>\lambda$。

每个外部的 $\gamma$ 中的可数序列属于 $P$，把各项由 $p$ 取原像并用可数 $B$ 列编码即可。因此 $E^\gamma_\omega$ 在内外相同且在 $V$ 平稳。任何 $P$ 的非平稳集在 $V$ 仍非平稳。少于 $\lambda$ 个原子中必有一个 $T$ 在 $V$ 平稳。对这样的 $T$，每个 $A\in P$ 满足

$$
         A\in U_T
           \iff T\setminus A\text{ 在 }V\text{ 非平稳}
           \iff T\cap A\text{ 在 }V\text{ 平稳}.
$$

正向由内部定义及外部平稳性，反向用 $P$ 内的原子二分。这个 $U_T$ 本身在 $P$ 里。

令 $\chi=\operatorname{cf}^V\gamma$。由外部 club 规则，$U_T$ 对 $P$ 内任一外部大小小于 $\chi$ 的指标集的交都封闭。此外任何回落函数在 $U_T$ 下几乎处处有界。证明时在外部取连续严格递增共尾的 $d:\chi\to\gamma$。限制到 $d^{-1}[T]$ 中的极限点，把 $r(d(\xi))$ 送到满足 $r(d(\xi))<d(\eta)$ 的最小 $\eta<\xi$，在正则 $\chi$ 上按 Fodor 引理取平稳常值。其像在 $\gamma$ 平稳，上式遂给内部共同界。若 $\gamma$ 还是 $V$ 的正则基数，则可直接对 $r$ 使用外部 Fodor，引出几乎处处常值。因此这种情况下 $\gamma$ 在 $P$ 有一个正规的 $\gamma$-完备超滤子，集中在 $E^\gamma_\omega$ 上。

尤其 $\tau=\lambda^+$ 总是上述正则例子。若再使用 [Cramer，Theorem 27](https://sites.math.rutgers.edu/~ssc127/papers/i0history.pdf#page=16)，$M=L(V_{\lambda+1})$ 中不能有两个互不相交、在 $V$ 平稳的 $E^\tau_\omega$ 子集。因 $P\subseteq M$，此时保留外部平稳性的原子模 $I$ 唯一，其余原子的并在外部非平稳。因此 $U_T$ 正好是**整个** $E^\tau_\omega$ 上外部 club 滤子的内部迹，且由上面论证确为 $P$ 的元素。不引用此额外结果也能得到上段的正规测度。

## 3　向下取迹

任取外层中一个超滤子 $U$，所测集合至少包括 $P$ 中的 $\gamma$ 的所有子集。若 $U$ 包含 $P$ 中的所有 club、包含 $E^\gamma_\rho$ 并对 $P$ 中长度小于 $\lambda$ 的族完备，由第 1 节的分解必有一个原子 $T\in U$。由原子性

$$
                             U\cap P=U_T\in P.
$$

若原来对更多内部指标族完备或对内部回落函数正规，这些性质一并留下。这里用到的只是一个序数上至多 $\lambda$ 个内部原子的分割，未把外层超滤子收进小模型。

以上对 $K_0$ 的结论也转入 [主稿 12](../main/12-determinacy-with-i0.md) 的 $D$。因为 $\gamma<\Theta_B^{K_0}$，$B$ 满射到 $\gamma$。内部 club、共尾函数、$\gamma$ 的子集和用于检验的以 $B$ 为满射原像的族均可由 $B$ 的子集编码。这一点不要求 $\Theta_B$ 上的子集相同。

**缺口。** 对 $\gamma$ 只在 $P$ 内正则、外部共尾度严格较小的情形，有界回落和正规性之间仍有距离。不能由此断言所有 $\lambda$ 与 $\Theta_B$ 之间的正则基数均可测。
