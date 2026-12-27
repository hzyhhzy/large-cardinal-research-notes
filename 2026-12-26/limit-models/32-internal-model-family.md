# 同一个确定性宇宙内的不可比较 I0 模型族

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿以 [主稿 10](../main/10-canonical-transfer.md)、[主稿 12](../main/12-determinacy-with-i0.md) 为条件，仍使用那里对典范模型手稿、Cramer 反射和 Schlutzenberg 迭代的输入。其余比较取自 [28](28-subbase-antichain.md)、[31](31-ordinal-comparisons.md)。所有内模型的构造都在同一个外部 ZFC 加 I0 的背景中进行。

为区分两种低秩宇宙，写

$$
   W=V_{\lambda_*}^{P},\qquad
   W_c=N^{V_\lambda},\quad
   B_c=\{x\subseteq W_c:\forall\gamma<\lambda\
                             x\cap V_\gamma\in W_c\},\quad
   K_0=L(B_c).
$$

$N^{V_\lambda}$ 使用手稿的无参数定义。另写 $W_c^*=N^W$，其秩高为 $\lambda_*$。

**结论。** 在 $K_0$ 内有一族由所有无限 $A\subseteq\omega$ 编号的集合参数 $\mathcal C_A,h_A$。由它们定义

$$
        \mathscr K_A=L(\mathcal C_A),\qquad
        \mathscr D_A=\mathscr K_A[h_A].
$$

另有一组共同的比较模型 $\mathscr K_\infty,\mathscr D_\infty$。下标 $\infty$ 是额外符号，与下标 $\omega$ 不同。它们有以下性质。

* 全部 $\mathscr K,\mathscr D$ 满足 $\mathrm{ZF+DC+AD}_{\mathbb R}$，其中 $V_{\lambda_*}=W_c^*$，$V_{\lambda_*+1}$ 为相应的 $\mathcal C$。每个 $\mathscr D$ 具有主稿 12 意义的内部 $\mathrm{I0}(\lambda_*)$，以及 $V_{\lambda_*+2}$ 的非平凡初等自映射 $h$。
* 对每个 $A$，有 $\mathscr D_A\to\mathscr D_\infty$ 和 $\mathscr K_A\to\mathscr K_\infty$ 的初等映射，固定全部序数，逐点固定 $W_c^*$ 和 $\mathcal C_A$ 的成员，且将对应的参数送至共同参数。这些映射作为外层的类来理解。各 $\mathscr D$ 具有相同的 HOD，各 $\mathscr K$ 也一样。
* 对不同无限 $A,D$，两边的可数 $\lambda_*$ 序数列已互不包含。因此相应的 $\mathscr D_A,\mathscr D_D$ 互不包含，$\mathscr K_A,\mathscr K_D$ 同样如此。每个这样的模型也与相应的 $\infty$ 模型互不包含。
* 对任意无限 $D$，写 $K^0_D=L(B_c\cap M_D)$。则

$$
              \mathscr D_A\subseteq K^0_D
          \iff \mathcal C_A\in K^0_D
          \iff A\subseteq^*D .                                    \tag{1}
$$

将 $\mathscr D_A$ 换成 $\mathscr K_A$ 也成立。因而这些是可由所在上层识别的差异。

## 1　较小的底集仍在 $K_0$ 中

沿用 $X=V_{\lambda+1},M=L(X),N=M[J]$。记 $B_A^0=B_c\cap M_A$。稀疏模型 $M_A$ 和 $M$ 有同一 $V_\lambda$，且在 $M_A$ 里按主稿 10 定义的底集正是 $B_A^0$。按 [迭代 11](../iterations/11-equalizers.md)，

$$
   B_A^0=\{x\in B_c:\ (\forall^\infty i\notin A)\
                                      J_i(x)=J_{i+1}(x)\}.         \tag{2}
$$

每个 $x$ 是 $W_c$ 的子集。$J|W_c$ 的平坦码在 $B_c$，见主稿 10 的逼近论证。由自然延拓及自应用，在 $K_0$ 内可一致计算各 $J_i|W_c$，并在 $B_c$ 上计算 (2)。因此 $A\mapsto B_A^0$ 属于 $K_0$，每个 $K_A^0\subseteq K_0$。

若 $A\subseteq^*D$，改动有限项使 $A\subseteq D$，这不改变 $B_A^0$。在 $M_D$ 中将 (2) 相对化于 $D$ 枚举里的下标子集，得 $B_A^0\in K_D^0$。所需的 $J_0^D|W_c$ 低码在 $B_D^0$，因为稀疏映射携带主稿 10 的结论，且其目标中 $W_c$ 由同一个 $V_\lambda$ 定义。于是 $K_A^0\subseteq K_D^0$。

## 2　原始首次极限与受限首次极限

取 [31](31-ordinal-comparisons.md) 的 $p=(J_1\cdot J)\circ J$ 和 $p^A$，后者是在 $Q_A$ 中将同一项用于 $J_0^A$。设

$$
       \widehat e^A: Q_A=M_A[p^A]\longrightarrow\mathcal G_A
$$

为从 $p^A$ 出发的扩张首次极限，$e^A$ 为其在 $M_A$ 上的限制。[26](26-different-grounds.md) 的生成等值由稀疏映射携带。由 28 和 31，

$$
       e^A(V_\lambda)=W,\quad e^A(X_A)=\mathcal B_A,\qquad
       F_A\widehat e^A=\widehat I_0^A .
$$

这里 $X_A=V_{\lambda+1}^{M_A}$，最后一式的右边是从 $J_0^A$ 作的原始迭代。特别

$$
 \begin{aligned}
    \mathcal C_A=e^A(B_A^0)
       &=\{x\in\mathcal B_A:x\subseteq W_c^*,\
                  \forall\gamma<\lambda_*\ (x\cap V_\gamma\in W_c^*)\},\\
    \mathcal C_\infty=I_0(B_c)
       &=\{x\in X_*:x\subseteq W_c^*,\
                  \forall\gamma<\lambda_*\ (x\cap V_\gamma\in W_c^*)\}.
 \end{aligned}                                                     \tag{3}
$$

公式在外部按真实的秩截段读取。$F_A$ 保持 $W$ 并把 $\mathcal B_A$ 送到 $X_*$，故把前一参数送到后一参数。

在 $K_A^0$ 上取 $p^A|K_A^0$ 的 proper 部分，记为 $p_c^A$。这是主稿 12 的相关三元组，低码在 $B_A^0$。确实 $J_0^A|W_c$ 的断言已经成立，有限应用和普通复合的相应低作用由它得到。适当化保留所需的低作用。以下只比较受限迭代和全迭代的底集及低图。

从 $p_c^A$ 出发在 $K_A^0$ 上的首次极限，低秩恰是

$$
                 V_{\lambda_*}=W_c^*,\qquad
                 V_{\lambda_*+1}=\mathcal C_A .                   \tag{4}
$$

说明如下。在 $Q_A$ 中将每步 $p_n^A$ 限制到 $W_c$ 及 $B_A^0$。低图按自应用移位，所以每一步在 $W_c$ 上和受限迭代相同。在 $B_A^0$ 上再由取有界截段的并得到相同作用。于是这两个传递集上的直接系统完全相同，坍缩也相同。在全迭代里 $e^A(W_c)$ 及 $e^A(B_A^0)$ 的每个成员均有有限阶段代表，且可取代表在对应的 $W_c$ 或 $B_A^0$ 中。这是因为两个集合有相同的定义，故其有限阶段的集合像就是原集合。由此得到 (4)，无需预设两个扩张迭代在高秩上逐项一致。

由 [Schlutzenberg 定理 4.2 和第 6 节](https://arxiv.org/pdf/2006.01077#page=20)，受限首次极限的扩张模型包含于 $K_A^0$。记其极限见证在 $V_{\lambda_*+2}^{L(\mathcal C_A)}$ 上的图为 $h_A$。故 $\mathcal C_A,h_A\in K_A^0$，且该扩张模型就是 $\mathscr D_A$。这里在受限起点使用相关三元组的版本，未要求受限底集是外部世界的全部 $V_{\lambda+1}$。

## 3　上层见证及其共同序数图

记 $h_A^0=p_c^A|V_{\lambda+2}^{K_A^0}\in Q_A$。此对象在 $Q_A$ 中由 $p^A$ 和受限底集定义，用 [Schlutzenberg 命题 3.5](https://arxiv.org/pdf/2006.01077#page=10) 的适当化。则

$$
             h_A=\widehat e^A(h_A^0),\qquad
             F_A(h_A)=\widehat I_0^A(h_A^0)=:h_\infty.             \tag{5}
$$

先证第一式。右侧是在 $L(\mathcal C_A)$ 上一个 proper 见证的相应秩图。它与受限迭代的极限见证具有相同的低图，因为 (4) 已经在 $W_c$ 和 $B_A^0$ 上给出直接系统的一致性，尤其二者都将原来的低图送至相同对象。故由 [Schlutzenberg 命题 3.9(1)](https://arxiv.org/pdf/2006.01077#page=13) 的唯一性得到相等。

这里核对唯一性命题的最小偶序数假设。若所用的 $L=L(V_{\nu+1}^L)$ 在某个更小的偶序数 $\gamma$ 已满足 $L=L(V_{\gamma+1}^L)$，则取足够晚的移位，其临界点大于 $\gamma+1$，于是它固定每个 $V_{\gamma+1}^L$ 参数。在 $L$ 中 $\nu$ 有一条共尾 $\omega$ 列，来自低图中的临界轨道。从某个固定的有限低参数组及序数码即可定义这样一列。保持低参数组不变，取给出共尾列的最小序数码，所得列由该移位固定。于是每一项都固定，与移位在临界点至 $\nu$ 之间没有不动点矛盾。此处 $\nu$ 取 $\lambda$ 或 $\lambda_*$ 均为极限序数，解码还可使用被固定的 $\nu,\gamma$。相关类映射在外层由实际的迭代和超幂给出。

第二式由 31 的比较得到。右端不依赖 $A$，因为 $\widehat I_0^A$ 将 $J_0^A$ 送到同一个 $k$，将 $p^A$ 送到同一个 $\ell$，将 $B_A^0$ 送到同一个 $\mathcal C_\infty$。定义 $h_A^0$ 用的限制及适当化也都由这组参数传递。令 $\mathscr K_\infty=L(\mathcal C_\infty)$，$\mathscr D_\infty=\mathscr K_\infty[h_\infty]$。由 (5)，$F_A$ 逐公式限制到所需的两个比较，故 31 的 HOD 结论适用。

记全部 $\mathscr K$ 中由相应 $\mathcal C$ 计算的满射界为 $\vartheta$，由 $F_A$ 固定序数，它们相等。各个 proper 见证的低图 $h|W_c^*$ 都是同一图 $a$，因为 $F_A$ 固定 $W_c^*$ 及其每个成员。各个 proper 见证在 $\vartheta$ 以下的序数图也是同一图 $l$，这里用类见证可从秩图一致定义，以及 $F_A$ 固定每个源内的序数集。特别由 $A=\omega$ 的情形，

$$
                            a,l\in K_0 .
$$

$\mathcal C_\infty\in K_0$ 可对原始 $J$ 的受限迭代重复第 2 节。

这些参数确定整族 $h$。对任一底集 $\mathcal C$，在 $L(\mathcal C)$ 中各个 $V_{\lambda_*+2}$ 成员都有 $\vartheta$ 以下的序数码及有限个 $\mathcal C$ 参数，见 [Schlutzenberg 命题 3.1](https://arxiv.org/pdf/2006.01077#page=8)。对序数参数用 $l$，对底集成员用 $a$ 的自然延拓，按同一构造码求值即可。特别得到 $h_\infty\in K_0$。这个步骤没有预设一个内部 I0 见证的整张图在其自身的 $L(\mathcal C)$ 内。

最后，(3) 的底集族也可在 $K_0$ 内一致计算，不需要 $K_0$ 有 $\mathcal B_A$ 或 $X_*$。在 $W_c$ 上，$\Pi_A$ 的作用由有限跳项的最终值给出，见 [迭代 05](../iterations/05-sparse-iteration.md)。这些跳项均可由 $J|W_c$ 在 $K_0$ 内计算。对 $J|W_c$ 的平坦码施以该图的自然延拓，得到 $J_0^A|W_c$。再作 $p$ 的有限运算、有限次自应用及 (4) 的两个集合直接极限。结合 (2) 和上段统一的 $a,l$，由替代即可得到所述的参数族。

各模型的理论可直接在 $Q_A$ 内把主稿 10、12 的相应结论沿 $\widehat e^A$ 搬运。低秩保持由 (3)、(4)，内部 I0 见证由 (5)。对 $\infty$ 也可用 $\widehat I_0$ 及起点 $p$ 的受限见证。这里没有用外层世界对较小模型的任意可数列封闭。

## 4　不可比较和位置

用 [31 式 (3)](31-ordinal-comparisons.md) 的 $c(x):\omega\to\lambda_*$，把它当作有序对的图。对任意 $x\in X_*$ 和任意 $A$，

$$
                  x\in\mathcal B_A\quad\Longleftrightarrow\quad
                                 c(x)\in\mathcal C_A .             \tag{6}
$$

向左是 31 的解码。向右时 $c(x)$ 在 $\mathcal P_A=L(\mathcal B_A)$ 中。其每个有界秩截段均在 $W$，而且在 $W$ 中是可数个序数对组成的集合。用 $W_c^*$ 在 $W$ 内的可数序列封闭性，即得这些截段属于 $W_c^*$。所有序数对本身也属于 $W_c^*$。故按 (3) 属于 $\mathcal C_A$。同理每个 $c(x)$ 都在 $\mathcal C_\infty$。

因此 28 所给的区分元素 $x_i,d_i$ 在取 $c$ 后就能区分相应的可数序数列，得到不同 $A,D$ 的不可比较。对于 $\infty$，一边由各 $A$ 漏掉某些 $c(d_i)$ 给出。另一方面，若 $\mathcal C_A\in G$，则用 $G$ 中的 $X_*,b_*,\langle\lambda_m\rangle$ 及 (6) 恢复 $\mathcal B_A\in G$，与 28 矛盾。由于 $\mathscr D_\infty\subseteq G$，它也不含 $\mathcal C_A$。

最后若 $\mathcal C_A\in K_D^0\subseteq M_D$，用同样的解码得 $\mathcal B_A\in M_D$，于是由 28 式 (2) 得 $A\subseteq^*D$。反之第 1、2 节给出

$$
                 \mathscr D_A\subseteq K_A^0\subseteq K_D^0.
$$

这证明 (1)。

这里的加强是同一 $K_0$ 内同时存在这些参数化内模型，并能逐个比较其高秩理论及可数序数列。未断言 $K_0$ 自己有作用于整个 $K_0$ 的内部初等自嵌入，也未从模型族推出 $\mathcal C_A$ 上的正规细测度。
