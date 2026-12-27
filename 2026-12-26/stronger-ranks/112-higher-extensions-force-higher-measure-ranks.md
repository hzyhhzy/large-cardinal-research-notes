# 112　每增加一个可用高度，见证正规测度的最小比较秩严格上升

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [111](111-height-spectra-and-a-unique-critical-limit.md)。本篇把函数阈值取成旧稿的完备超滤比较秩上界。在最小目标处，同一跳点有很长的可用高度序列，但每一层的见证测度都必须避开一个随层数增加的秩初段。后层的一张图还能在其首个种子生成的集合中读出**整个**较早的高度序列和每一处的所有最小秩测度。

## 一　选定阈值

记 $K_x$ 为旧稿 [25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的 $x$ 完备超滤比较秩加一的上确界，使用 [63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的 $\mathcal W_x$ 内的秩。对无关的小序数或不合格输入取 $1$。在封闭高度 $a$ 取

$$
                       f_K:a\to a,\qquad x\mapsto K_x
$$

并以 $1$ 替换零值。每个局部的良基关系和序数值都由 $V_a$ 正确计算，因其底集以及一切相关子集均有界于 $a$，秩递归也可在 $V_a$ 中完成。记 $\mathsf Z_K$ 为 111 的 $\mathsf Z_{f_K}$。于是 $P(f_K)(\gamma)=K_\gamma$ 对本篇所有有候选的 $\gamma$ 成立。

假定有这项原则，固定 $a$，取目标 $b$ 最小的 $\mathsf Z_K(a,b,p)$。按 111 式 (7)，

$$
         r_\gamma\le K_\gamma,\qquad
                  \{\gamma<b:r_\gamma=K_\gamma\}\in p(D).             \tag{1}
$$

下面取任一 $B_\gamma\ne\varnothing$，并将所有允许的高度指标递增枚举成 $(\beta_i:i<r_\gamma)$。对每一项令

$$
 \mathcal M_i=\{v(D):v\text{ 在 }\beta_i\text{ 处见证 111 式 (1)}\},
 \qquad \mu_i=\min\{\rho_\gamma(M):M\in\mathcal M_i\}.
$$

其中所有 $M$ 都是正规的，而且 $P(\gamma,M)$ 成立，因为这是 $v$ 对 $P(a,D)$ 的搬运。

## 二　首个种子的界

固定下标 $j<r_\gamma$ 及该处任一见证 $v$，记 $M=v(D)$。将 111 的 $E=v(P)$ 延长至

$$
     e=v(p\restriction V_{a+\omega\cdot 2+1}):
                  V_{\gamma+\omega\cdot 2+1}\prec V_{b+\omega\cdot 2+1}.
$$

这张图的临界点为 $\gamma$，把它送到 $b$，且 $U_e=M$。令

$$
     H=\{e(t)(\gamma):t:\gamma\to V_\gamma\},\qquad
                           \sigma=\rho_\gamma(M).
$$

这里可以应用旧稿 [24](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 及 25。所需的低临界点自图来自 $P(\gamma,M)$。取一次响应的成员 $u$，它的固定点集包含首跳集的尾段，所以 $F_u\in M$。于是 $e(u)$ 是 $V_b$ 上固定 $\gamma$ 的低临界点自图。在 $b$ 内有充足的秩余量容纳旧稿的低层秩和隔离计算。因此

$$
     V_{\gamma+1}\subseteq H,\quad H\cap K_\gamma=\sigma,\qquad
     \gamma<\sigma<K_\gamma,\qquad\operatorname{cf}\sigma=\sigma.      \tag{2}
$$

同时 $H$ 在 $V_b$ 中对已有有限参数的唯一定义封闭。这里 $H\cap K_\gamma=\sigma$ 是初段等式，不是上确界相等。

取低处 $(\gamma,a,P_v)$ 的高度序型 $r'_\eta$，令

$$
        g(\eta)=
          \begin{cases}
             r'_\eta,&r'_\eta<K_\eta,\\
             0,&\text{其余}.
          \end{cases}
$$

由于 $b$ 最小，$v\restriction V_{\gamma+\nu+1}$ 不能在 $\gamma$ 处见证 $\mathsf Z_K$。因而 $r'_\eta=g(\eta)$ 在 $M$ 大集上成立。又 $g(\eta)<K_\eta$ 处处成立，故

$$
              E(g)(\gamma)<K_\gamma,\qquad E(g)(\gamma)\in H.
$$

若 $j>E(g)(\gamma)$，则 $r_\gamma^{<\beta_j}=j$ 和 111 式 (4) 给出 $r'_\eta>g(\eta)$ 在 $M$ 大集上成立，矛盾。由此

$$
                           j\le E(g)(\gamma)<\sigma .                 \tag{3}
$$

特别 $j\in H$，且 $j<\mu_j$。

## 三　读出所有早期候选

对一个允许的高度 $\beta_i$，它的见证图作用于 $D$ 所得的测度族 $\mathcal M_i$ 是在计算该高度时就能读出的。令 $t(\eta)$ 为低处 $(\gamma,a,P_v)$ 在跳点 $\eta$ 的完整序列

$$
         \langle(\text{高度指标},\ \text{该高度全部见证在 }D
                                   \text{ 上的像}):\text{按高度递增}\rangle .
$$

若该序列的秩不小于 $\gamma$，将 $t(\eta)$ 改为空列，其余照录。

这里需要确保当 $r'_\eta<K_\eta$ 时没有丢失。由于 $\gamma$ 正则且 $K_\eta<\gamma$，短于 $K_\eta$ 的高度序列在 $\gamma$ 中有界。每个输出测度又都在 $\mathcal P(\mathcal P(\eta))$ 中，故整列秩小于 $\gamma$。因而 $t:\gamma\to V_\gamma$，且 $M$ 几乎处处照录。

断言

$$
             e(t)(\gamma)\restriction j
                   =\langle(\beta_i,\mathcal M_i):i<j\rangle .           \tag{4}
$$

为避免遗漏整列替换为空的情形，在 111 式 (5) 的证明中改用如下全称断言。输入除了 $\delta,R$ 还有任意一张表 $t_0:a\to V_a$ 和任意一个 $Y\subseteq a$。若 $t_0$ 在 $Y$ 上照录低端的完整序列，则在 $P(Y)$ 上，内部所能计算的高端序列是 $P(t_0)$ 相应值的初段。对低端输入图所用的测度从该图的临界点种子读出。该断言成立，因为完整 $p$ 先搬运整个序列，在 $V_{b+\omega\cdot\beta_j}$ 中只丢掉 $\zeta\ge\beta_j$ 的高度，所有早于此的图及其给出的测度都仍可见。

沿 $v$ 搬运这个全称断言，取 $\delta=a,R=C_{P_v},t_0=t$，$Y=\{\eta:r'_\eta<K_\eta\}$。因 $\gamma\in E(Y)$ 且 $E(C_{P_v})=C_P$，便得 (4)。这也说明为什么不能直接把整个未限制的高端序列说成在 $H$ 内。

## 四　严格上升与每层的两种情形

由 (3) 及 (4)，整个早期序列属于 $H$。所以其中逐项取最小比较秩，或逐项收集实现该最小秩的全部测度，所得两张表均在 $H$。特别每个 $i<j$ 都有

$$
                \mu_i\in H\cap K_\gamma=\sigma .
$$

取 $v$ 使 $\sigma=\mu_j$，便有

$$
                   \boxed{\quad i<j\quad\Longrightarrow\quad
                                   \mu_i<\mu_j.\quad}                   \tag{5}
$$

由正则性，甚至 $\sup_{i<j}\mu_i<\mu_j$，因为 $j<\mu_j$。每个更早处实现最小值的测度都在 $H$ 中。确实该层属于 $H$，而层内每张测度可由一个 $\gamma$ 的子集单独隔离，见旧稿 24。

还可具体写出早测度和晚测度的比较。任取 $M_i\in\mathcal M_i$ 达到 $\mu_i$，取晚处任意 $M_j\in\mathcal M_j$ 实现以上 $H$。有 $M_i=e(w)(\gamma)$，其中 $w:\gamma\to V_\gamma$。由 $M_j=U_e$，$w(\eta)$ 在 $M_j$ 大集上是 $\eta$ 上的正规测度，且

$$
        X\in M_i\quad\Longleftrightarrow\quad
            \{\eta<\gamma:X\cap\eta\in w(\eta)\}\in M_j\qquad(X\subseteq\gamma).
$$

还要核对旧稿 63 在 $\eta$ 处用的是取值小于 $\gamma$ 的函数商。高处的 $M_i$ 由一张 $V_{\gamma+1}\to V_{b+1}$ 的真图导出，这张图和相应真值表都在 $e$ 的目标内。沿 $e$ 在种子 $\gamma$ 处拉回，$M_j$ 几乎处处的 $w(\eta)$ 由一张 $V_{\eta+1}\to V_{\gamma+1}$ 的图导出。因此相应函数商确能保序嵌入序数。这才给出旧稿 63 的严格比较。没有要求在无选择公理的背景下同时选择全部高处见证图。若只为每层选一张达到最小值的测度，旧稿 24 的正规测度良序即可。

最后，对 $i<j$，$R_i=\{\rho_\gamma(N):N\in\mathcal M_i\}\in H$。若 $\operatorname{otp}R_i<K_\gamma$，则该序型小于 $\sigma$，其每一项均在 $H$ 内，故 $R_i\subseteq\sigma$。取 $\sigma=\mu_j$ 得到

$$
                 \operatorname{otp}R_i=K_\gamma
                     \quad\text{或}\quad R_i\subseteq\mu_j .           \tag{6}
$$

这并未断言每层的所有测度都按高度分开。可能有一层自己就有完整序型的秩谱。

在 (1) 的大集上，(5) 是一条长 $K_\gamma$ 的严格递增列，由同一 $b,a,P,\gamma$ 和所有可能高度唯一决定。它在 $K_\gamma$ 共尾，每个较晚见证的首个种子生成集都读出相应的完整早段。若想由此反驳旧稿 25 的不可定义共尾列结论，还需消去高参数 $P$ 或压缩索引域。这里只给出严格秩界和相容的早段。
