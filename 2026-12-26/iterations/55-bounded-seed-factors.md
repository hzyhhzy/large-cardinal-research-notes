# 有界种子超幂及其高临界点因子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [54](54-hull-and-local-roots.md)。取任意无限 $A$，写

$$
   e=I_0^A:M_A\to P,\qquad
   R_A=\{e(f)(c): f:V_\lambda\to X_A\text{ 属于 }M_A,\ c\in Y\},
                    \qquad L_A=L(R_A).
$$

本稿 $L_A$ 不指构造层，$\nu=(\lambda^+)^M=(\lambda_*^+)^P$。命名局部因子时用 $b_A$ 和 $q_A$，避免与稀疏模型全阶绝对性假设下的映射混淆。全部结论不需该假设。

## 1. 初等分解

有初等映射

$$
             M_A\xrightarrow{\ b_A\ } L_A
                      \xrightarrow{\ q_A\ } P,\qquad q_A b_A=e ,
                                                                    \tag{1}
$$

满足

$$
 \begin{gathered}
  L_A\subseteq M_A,\quad V_{\lambda_*+1}^{L_A}=R_A,\quad
  b_A|X_A=e|X_A,\quad q_A|R_A=\mathrm{id},\\
  b_A(\lambda)=\lambda_*,\quad b_A(\nu)=q_A(\nu)=\nu,\qquad
                      b_A(\Theta)=q_A(\Theta)=\Theta,\\
             b_A|\Theta\in M_A,\qquad
             q_A|\Theta\notin M,\qquad
                 \nu<\operatorname{crit}q_A<\Theta .
 \end{gathered}                                                    \tag{2}
$$

特别 $b_A$ 可在 $M_A$ 中由 $e|X_A$ 定义。后一个参数由 [09](09-first-limit-enlargement.md) 的低图计算给出。

在 $Q_A$ 内取 $P$ 中由 $e[M_A]$ 和 $Y$ 所生成的类

$$
       \mathscr R_A=\{e(f)(c):f:V_\lambda\to M_A\text{ 为 }M_A
                           \text{ 中的集合函数},\ c\in Y\}.
$$

它在 $P$ 中初等。对每个固定公式用 $M_A$ 的集合收集和 $\lambda$ 选择，即 54 §1 的 Tarski–Vaught 证明。它与 $X_*$ 的交正是 $R_A$，因表示函数可在坏输入上改成固定默认值。$R_A$ 传递，含 $Y$。故 $\mathscr R_A$ 的传递坍缩保持 $R_A$ 每个成员，送 $X_*$ 到 $R_A$，由 $P=L(X_*)$ 得坍缩模型正是 $L_A$。取坍缩的逆为 $q_A$，将 $e$ 接坍缩得 $b_A$。这里坍缩是对集合大小的初段逐步作的，序数像共尾于全部序数。

说明在 $M_A$ 中取得同一坍缩。对代表 $(f,c)$ 与 $(g,d)$，其值之间的隶属关系由

$$
   (c,d)\in e(\{(s,t)\in V_\lambda^2:f(s)\in g(t)\})
$$

判定，等号同样计算。右边的集合图编码只用 $e|X_A$ 和平坦配对。任意集合大小的函数值域秩界 $\zeta$ 给出一个集合大小的商，所得关系良基，因为外部已有上述初等值域。对其任一成员的前驱，可在代表上把未满足隶属的输入改到空集，仍保留相同的秩界，故该商在全类商中对取前驱封闭。这里比较不同的 $c,d$ 时先用有界配对并成一个参数。由此各集合坍缩相容。常值函数给出的像正是 $b_A$。这也说明 $L_A\subseteq M_A$。

由 $\mathscr R_A$ 的低部得 (2) 首行和 $b_A(\lambda)=\lambda_*$。$e(\nu)=\nu$、$e(\Theta)=\Theta$，而两因子在序数上都不降，故各自固定这两个序数。由 $q_A$ 在 $Y$ 上恒等并在 $R_A$ 逐点恒等，它还固定 $\nu$ 以下每个序数。事实上 $L_A$ 中每个这样的序数都可用 $\lambda_*$ 上的良序码表示，而码可取为 $R_A$ 成员。

## 2. 高因子的不可内化

对稀疏系统 $F_j=J_j^A$，没有 $M$ 中 $\Theta\to\Theta$ 的函数最终支配 $F_j|\Theta$。若有，在 $M$ 中取其极限闭点 club，交上 $\mathrm{HOD}^M$ 中已有可数共尾列的点，仍有无界多点。因为 $\Theta$ 上每个 $M$ 中的 club 包含 $\mathrm{HOD}^M$ 中的 club 且 $\mathrm{HOD}^M\subseteq G\subseteq M_A$，见 [极限模型 30 §1](../limit-models/30-stationary-generation.md)。这些点由 $F_j$ 固定。用 $M_A$ 中的低图和 $L(X_A)$ 的下一好层，在 $M$ 内恢复 $F_j|H^A$，见 [主 01](../main/01-escape-and-stationarity.md)。但此图本来就在 $Q_A$ 中，故由 [16](16-quotient-genericity.md) 的 $Q_A\cap M=M_A$ 得 $F_j|H^A\in M_A$，矛盾。

若 $q_A|\Theta\in M$，则 $e|\Theta\in M$。而 $e=I_1^A\circ F_0$ 逐点支配 $F_0$，不可能。于是 $q_A$ 必移动 $\Theta$ 以下某个序数。这就完成 (2)。

## 3. 子列之间的高因子

若 $B\subseteq A$ 均无限，令 $\pi:M_A\to M_B$ 为保留 $B$ 所在位置的稀疏映射。则

$$
       I_0^B\pi=I_0^A,\qquad
          \mathscr R_A\subseteq\mathscr R_B,\qquad R_A\subseteq R_B .
                                                                    \tag{3}
$$

首式用 [主 27](../main/27-expanded-sparse.md) 的扩张稀疏映射把首次极限的定义送到目标。对 $z\in M_A$，$I_0^A(z)$ 属于 $P$ 并被 $M_A$ 所有移位逐点固定，由 [极限模型 24 式 (9)](../limit-models/24-finite-factorization.md) 及 [05 §2](05-sparse-iteration.md)。故

$$
           I_0^B(\pi(z))=\pi(I_0^A(z))=I_0^A(z).
$$

其余包含用同一有界参数 $c\in Y$ 和表示函数 $\pi(f)$ 即可。

从而有相容的初等映射

$$
       q_{A,B}=q_B^{-1}q_A:L_A\to L_B,\qquad
          q_{A,B}|R_A=\mathrm{id},\qquad q_{A,B} b_A=b_B\pi .
                                                                    \tag{4}
$$

若 $B\subsetneq A$，则 $q_{A,B}|\Theta\notin M$ 且
$\nu<\operatorname{crit}q_{A,B}<\Theta$。事实上从 (4) 的序数图可以在 $M$ 中反读 $\pi|\Theta$，它逐点支配首个被遗漏的 $F_j$，用 05 §2 的序数稳定值。再用本稿第 2 节即得矛盾。低端用第 1 节的良序码。

这里的 $R_A$ 族还满足

$$
  d_i\in R_A\iff i\notin A,\qquad
      R_A\subseteq R_B\iff B\subseteq A,\qquad
                     R_A\in M_D\iff A\subseteq^*D .
                                                                    \tag{5}
$$

第一个式子向左用 $i\notin A$ 时 $d_i\in I_0^A[X_A]$，见 [46 §3](46-pullback-bases.md)，向右用 $R_A\subseteq K_\infty^A$ 及 [52](52-internal-seed-sets.md)。第二式结合 (3) 即得。第三式同 52 §2，因为 $J_i(R_A)=R_{\sigma_i[A]}$。这一步所需的 $R_A$ 定义可直接用所有 $e(f)$ 的平坦码，码由 09 的阶段极限图送 $X_A$ 到 $X_*$ 计算。$D$ 有限时仍约定 $M_D=G$。

## 4. 与平稳分割的关系

在 $L_A$ 依 [极限模型 30](../limit-models/30-stationary-generation.md) 的同一规则取其 $\mathrm{HOD}$ 的规范分割 $\langle B_\xi^A:\xi<\Theta\rangle$。这里 $A$ 只是标记，此表属于 $L_A$。则

$$
 \{\xi:B_\xi^A\text{ 在 }M_A\text{ 中平稳}\}
  =\{\xi:B_\xi^A\text{ 在 }M\text{ 中平稳}\}
  =b_A[\Theta].                                                   \tag{6}
$$

前两个平稳性在此一致，因为每个 $M$ 的 club 都包含 $G$ 中的 club。写 $B_\xi$ 为 $M_A$ 的对应块。因此 $b_A(B_\xi)=B_{b_A(\xi)}^A$。在 $M_A$ 中取 $b_A|\Theta$ 的极限闭点 club。$B_\xi$ 中在此 club 上的各点都由 $b_A$ 固定，因其在 $M_A$ 中有可数共尾列，所以 $B_{b_A(\xi)}^A$ 在 $M_A$ 平稳。反向，若 $B_\eta^A$ 在 $M_A$ 平稳，取其中的一个上述闭点 $\gamma$。它在 $L_A$ 中已有可数共尾列，故 $b_A(\gamma)=\gamma$。它属于 $b_A$ 所送来的分割的底集，所以由初等性亦在原分割的底集内。若 $\gamma\in B_\xi$，则 $\gamma\in B_{b_A(\xi)}^A$，故 $\eta=b_A(\xi)$。得到 (6)。

因此 $b_A|\Theta$ 从 $R_A$ 及 $M$ 的平稳性就可读出，取 (6) 的严格递增枚举。特别 $L_A$ 中的平稳集并不普遍保持到 $M$。注意 (4) 并不是一个内模型包含断言，(3) 只说基底成员及坍缩前的初等子结构包含。
