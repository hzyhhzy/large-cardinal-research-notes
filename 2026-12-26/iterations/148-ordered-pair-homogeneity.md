# 用有序点对的 Prikry 齐性控制任意多张序数表

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本节与 147 的种子 Prikry 强迫不同，使用一列普通可测基数的对角 Prikry 强迫。先在外层 ZFC 中给一个纯组合引理。下文只把它作为冲过 [146](146-first-cover-gap.md) 中余下情形的充分条件，并不预设一般的泛型绝对性。

令 $\langle\mu_n:n<\omega\rangle$ 为严格递增至 $\lambda$ 的可测基数，$D_n$ 为 $\mu_n$ 上的正规非主测度。写

$$
                  C=\prod_{n<\omega}\mu_n .
$$

取一列序数值函数 $p_\xi:C\to\mathrm{Ord}$，$\xi<\lambda$，允许一些项恒为零。

**假设。** 对每个 $\xi$、每个足够长的有限前缀 $s\in\prod_{j<m}\mu_j$，有 $A_j^{\xi,s}\in D_j$，$j\ge m$，使得下列比较结果在所有允许的 $u,v$ 间相同。

$$
       p_\xi(s^\frown u)\quad \mathrel{<,=,>}\quad
                              p_\xi(s^\frown v)
       \qquad (u_j<v_j,\ \ u_j,v_j\in A_j^{\xi,s},\ j\ge m).        \tag{1}
$$

足够长的阈值只依赖于 $\xi$。

**结论。** 存在 $A_n\in D_n$ 使

$$
          \left|\{p_\xi(y):\xi<\lambda,\ y\in\prod_n A_n\}\right|
                                                            \le\lambda. \tag{2}
$$

实际上每个坐标在该乘积上都是局部常值。无需假设这些函数自身是 Baire 函数，或预设其值域大小。

## 1. 齐化长度和前缀

给每个 $\xi$ 取 $r(\xi)\ge1$ 使 (1) 对 $m\ge r(\xi)$ 成立，并要求 $\xi<\mu_{r(\xi)-1}$。在每个 $n$ 处取 $r(\xi)\le m\le n$ 和长 $m$ 的所有 $s$ 所要求的 $A_n^{\xi,s}$ 之交，记为 $B_n$。对应的 $\xi$ 有至多 $\mu_{n-1}$ 个，前缀数也至多 $\mu_{n-1}$ 个，所以 $B_n\in D_n$。$n=0$ 处取全域。

对给定 $\xi$，写 $r=r(\xi)$。固定一个 $b\in\prod_{j<r}B_j$。对每个 $m\ge r$，比较结果是 $s\in\prod_{j<m}B_j$ 的三色着色。把 $s|r$ 固定为 $b$，在其余 $r\le j<m$ 各坐标取 $D_j$ 大集，可使颜色为常值。只须从末坐标起依次取几乎处处常值，每步在该坐标相交不超过此前有限积大小的多个大集。再对全部 $\xi,b,m$ 同时保留所要求的大集，得到 $A_n\subseteq B_n$，$A_n\in D_n$。确实在第 $n$ 个坐标只需考虑 $r(\xi)\le n$，$b$ 的数量至多 $\mu_{n-1}$，每对 $\xi,b$ 只有可数个 $m$。

因此在 $\prod_n A_n$ 上，(1) 的比较结果只依赖 $\xi,b,m$，不依赖长度 $r$ 与 $m$ 之间的共同前缀，也不依赖有序的尾部。

## 2. 排除无穷多次严格比较

固定 $\xi,b$。若有无穷多个 $m$ 的颜色都是 $<$，取严格递增的对应长度 $m_\ell$。可以同时构造 $y^\ell\in\prod_n A_n$，均以 $b$ 起头，满足

$$
       y^\ell|m_\ell=y^{\ell+1}|m_\ell,\qquad
       y^\ell(n)>y^{\ell+1}(n)\quad(n\ge m_\ell).
$$

因为对每个 $n$，只有有限多个相邻对要求严格下降，其后要求相等。在 $A_n$ 中选够多的点排出这条有限降链，最后一个值不断重复即可。于是 $p_\xi(y^\ell)>p_\xi(y^{\ell+1})$ 对所有 $\ell$ 成立，矛盾。若颜色是 $>$，把各有限严格降链换成升链，同样矛盾。

故某个 $m=m(\xi,b)\ge r$ 的颜色为等号，甚至所有充分大的 $m$ 都如此。给任意两个以 $b$ 起头且在 $m$ 以前相同的输入，在 $m$ 后每个坐标取一个更大的共同上界，仍在 $A_n$ 中。与这条共同上界支分别比较，便见两个值相同。

每个固定的 $\xi,b$ 只产生不到 $\lambda$ 个值，因为长度 $m$ 的前缀数小于 $\lambda$。对全部 $\xi,b$ 合并即得 (2)。整个乘积的大小严格大于 $\lambda$，由 König 不等式。

## 3. 接到小块判据的方式

假设每个 $f:X\times\lambda\to\mathrm{Ord}$ 都有一个可选择的 $\langle\mu_n,D_n:n<\omega\rangle$ 和单射 $d:C\to X$，使 $p_\xi(y)=f(d(y),\xi)$ 有 (1)。这里 $f$ 属于 $M$，其余选择可先在外层作。则对所有 $\eta$ 都有 $P_M(\eta)$。

否则取 146 的最小失败 $\delta<\Theta$。按 [147 §2](147-first-gap-fixed.md) 重写成短元组函数，再补零得到 $f:X\times\lambda\to\delta$，任一 $\lambda$ 大小的块最多控制 $\lambda$ 个输入。但 (2) 的输出值集有大小至多 $\lambda$，仍是 $M$ 内能如此枚举的块，由 $\delta<\Theta$ 的外层短列编码。而它控制超过 $\lambda$ 个输入，矛盾。

这里仅需对一张具体反例表验证 (1)。对角 Prikry 强迫的 Baire 性质本身通常是**单点**着色的陈述，在此要处理的是有序点对的尾积。不能直接以单点结论代替 (1)。
