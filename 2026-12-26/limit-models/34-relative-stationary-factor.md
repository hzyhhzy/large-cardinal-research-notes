# 不同首次极限底集的相对比较与平稳块

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [30](30-stationary-generation.md)、[迭代 36](../iterations/36-stationary-indices.md)。原始 $M=L(X)$，$N=M[J]$，$I=I^J_{0,\omega}$，取任意 $N$ 内原底集真见证 $t$，写

$$
   T=M[t]\subseteq N,\quad e=I^t_{0,\omega},\quad
   P'=L(X'),\quad X'=e(X),\quad \delta=e(\lambda),\quad
   G'=P'[k'],\quad s'=I^t_{\omega,\omega+\omega}.
$$

令 $H'=L_\theta(X')^{P'}$。$t_i$ 是从 $t$ 开始的有限移位，临界点 $\eta_i$，$v'_i$ 为该系统在 $H'$ 上的真根，$\vec y$ 为其低图列。写

$$
 Y'_A=\bigcap_{i\in A}v'_i[\theta],\quad
 D'_A=M[\langle v'_i:i\in A\rangle],\quad
 C_L=\{\xi<\theta:B_\xi^M\text{ 在 } L\text{ 平稳}\}
                         \quad (M\subseteq L\subseteq N).
$$

$C_L$ 的递增枚举记 $q_L$。在有限集合图上比较，所有 $\theta$ 相同。本文没有假设 $X'=I(X)$，也不要求 $t$ 保持原来 $J$ 的极限参数。

## 1　相对分解

从 $N$ 混合作 $t$ 的首次极限，记为

$$
        H^t:N\longrightarrow O=P'[B],\qquad
        B=H^t(J),\qquad H^t|M=e .
$$

$B$ 是 $H'$ 上的真见证。设

$$
            R=M[B],\qquad R_A=M[B,\langle v'_i:i\in A\rangle],
            \qquad q=q_R .
$$

有

$$
\begin{gathered}
        G'\subseteq O\subseteq N,\qquad R=O[\vec y],
        \qquad R_\omega=N,                                      \qquad (1)\\
        q=H^t\big((e|\theta)^{-1}\circ(I|\theta)\big),\qquad
        q\circ e=I\quad\text{在 }\theta\text{ 上},                 \qquad (2)\\
  \boxed{\quad C_{R_A}=q[Y'_A]=C_R\cap Y'_A,\qquad
                     q_{R_A}=q\circ q_{D'_A}.\quad}              \qquad (3)
\end{gathered}
$$

$q$ 的手段只涉及序数图。它是严格递增的 $\theta\to\theta$ 映射，未将其视为某个秩层之间的初等嵌入。

特别地

$$
       q_{R_A}(\lambda)=
       \begin{cases}
          I(\eta_{|A|}),& A\text{ 有限},\\
          I(\lambda),& A\text{ 无限}.
       \end{cases}                                                \tag{4}
$$

每一张在 $N$ 中的 $H'$ 真见证，若低图在 $X'$，临界列上确界为 $\delta$，则属于某个 $R_{[0,r)}$。故在 [迭代 37](../iterations/37-minimal-height.md) 的最小高度选择下，任意有限多张这样的 $H'$ 见证同 $M$ 一起也不能生成原底集见证。这允许 $t$ 的首次极限底集完全改变，且许可取自整个 $N$ 的真图，不要求它们预先属于 $T$。

## 2　混合极限及其分割表

依次对当前扩张模型施 $t_i$ 的混合超幂，使用 [主稿 25](../main/25-mixed-ultrapowers.md)。每步在 $M$ 上是 $t_i$。$t_i$ 作为集合图属于该步模型，因为它就是起点的 $t$ 在此前各步的像。整个系统在 $N$ 内定义。其序数系统与 $T$ 内的 $t$ 迭代相同，直接极限良基，局部坍缩及前驱封闭用 [主稿 27 §2](../main/27-expanded-sparse.md) 和 [主稿 28 §1](../main/28-finite-support.md) 的证明。$T$ 部分给出通常的 $\widehat e:T\to G'$，在 $M$ 上给出 $e:M\to P'$。由 $N=M[J]$ 和定义码得 $O=P'[B]$，$B$ 的低图为 $e(J|V_\lambda)\in X'$。所有这些参数及真图都在 $N$ 内。$G'\subseteq O$ 由 $H^t(t)=k'$ 及在 $N$ 内对 $T$ 取像可得。

$O$ 和 $P'$ 对 $X'$ 的子集一致，$O$ 中没有 $X'\to\theta$ 的共尾映射。这既可由 $H^t$ 搬运关于 $N,M$ 的相应事实，也可对 $B$ 应用扩张定理。因此 [迭代 15 §§2、3](../iterations/15-finite-lifts-and-forcing.md) 给出 $\vec y$ 在 $O$ 上仍泛型，且 $R=O[\vec y]$。在这个扩张中，$\theta$ 的平稳性由 $O$ 保持到 $R$。取名字所给 $\theta\to\theta$ 函数的每坐标可能值，每条 stem 至多贡献一个，故共同有界。取这些界的闭点即可。

在 $\theta$ 上，按 iterate 36 式 (4)，$B_\xi^M$ 与 $P'$ 中规范分割的 $B^{P'}_{s'(\xi)}$ 在 $M$ 的某个固定 club 上相同。故

$$
       C_R=\{\xi:B^{P'}_{s'(\xi)}\text{ 在 }O\text{ 平稳}\}
           =\{\xi:B(s'(\xi))=s'(\xi)\}.                          \tag{5}
$$

第二个等号直接把 30 的关于原始 $N,J,M$ 的结论沿 $H^t$ 搬运。由 $G'=P'[k']\subseteq O$ 得

$$
         H^t(I|\theta)[\theta]=\operatorname{Fix} B\cap\theta
                            \subseteq\operatorname{Fix} k'\cap\theta
                            =s'[\theta].
$$

亦可先由 $I[\theta]\subseteq e[\theta]$ 再施 $H^t$，因为 $H^t(e|\theta)=s'|\theta$。所以若 $d=(e|\theta)^{-1}\circ(I|\theta)\in N$，则

$$
                  s'\circ H^t(d)=H^t(I|\theta).
$$

按 (5) 右边递增枚举 $s'[C_R]$。因此 $q=H^t(d)$，且

$$
                   q(e(\alpha))=H^t(d(\alpha))
                         =e(d(\alpha))=I(\alpha).
$$

这证明 (2)。此外 $M[q]=R$。一边由 $q\in R$，另一边用 $s'[C_R]$ 为无界的 $B$ 固定点集合，低图在 $X'\subset M$，沿好层在 $M[q]$ 即可恢复 $B$。

由 (2)，$R_\omega$ 含 $q,e|\theta$，所以含 $I|\theta$，再由 30 恢复 $J$。于是 (1) 也已证明。

## 3　投到任意下标集

在 $N$ 对 $t_i$ 作一次混合超幂，记为 $h'_i$。其限制到 $T$ 是原来的第 $i$ 位删除，故将 $v'_j$ 送到 $v'_{\sigma_i(j)}$，保持 $X',k'|\theta$。它还固定 $B$，因为低图属于 $e[X]$，由所有 $t_i$ 固定。用 [主稿 26 §1](../main/26-independent-roots.md) 的提升唯一性，低图就决定真图。该论证只需 $N$ 中 $\theta$ 正则和 $P'$ 的好层计算，故同样适用于此处的 $P'$。因而每个 $h'_i$ 固定 $R=M[B]$ 的定义参数，固定 $C_R,q$ 作为集合。

对余有限 $E$，合成删去 $\omega\setminus E$ 的有限多步。由 $N=R_\omega$，目标是 $R_E$，并且 $T$ 的相对像是 $D'_E$。这里每一步都用当前模型内的 $t_i$，按遗漏处从小到大删。当前模型包含 $T$ 的相对像，因此含有该步的 $t_i$，如 [主稿 27](../main/27-expanded-sparse.md) 的逐位删除。混合超幂的限制仍给出这些相对像，可用主稿 25 的函数紧致性，或直接从 $t_i$ 的有界限制及低图计算参数像。

在 (2) 对该有限映射取像，得到

$$
                       q_{R_E}=q\circ q_{D'_E}.
$$

确实原始 $I,e$ 分别是 $C_N,C_T$ 的递增枚举，取像后正是相应平稳指标的枚举。由于 $D'_E$ 是由其原底集见证 $t^E$ 生成，且 $t(q)=q$，施同一个有限映射得 $t^E(q)=q$。由 $q$ 单射及 $Y'_E=\operatorname{Fix}t^E\cap\theta$ 可知

$$
                        q(\xi)\in Y'_E\iff \xi\in Y'_E .          \tag{6}
$$

所以 (3) 已对余有限 $E$ 证明。

任意 $A$ 时，每个序数关于 $v'_i$ 的值域只有有限支撑，故

$$
               Y'_A=\bigcup_{E\supseteq A,\ E\text{ 余有限}}Y'_E .
$$

于是 (6) 对 $A$ 成立，且 $q[Y'_A]\subseteq C_{R_A}$ 由 $R_A\subseteq R_E$ 得到。反向 $R_A$ 同时含 $R,D'_A$，故 $C_{R_A}\subseteq C_R\cap Y'_A=q[Y'_A]$。取递增枚举即得 (3)。式 (4) 只需 $q_{D'_F}(\lambda)=e(\eta_{|F|})$ 对有限 $F$ 成立，及 $q_{D'_A}(\lambda)=e(\lambda)$ 对无限 $A$ 成立，见 iterate 37。

## 4　整个 $N$ 中的 $H'$ 见证

设 $w\in N$ 为这样的见证，低图在 $I^t_{r,\omega}[X]$ 内。按第 3 节，依次删去 $r,r+1,\ldots$ 的极限，记为 $H^t_r:N\to O_r$。其在 $T$ 上的像为平常的 $G'[\vec v'_{<r}]$，且

$$
                  O_r=P'[B_r],\qquad B_r=H^t_r(J),\qquad
                  B_0=B .
$$

与主稿 28 同理，在低图及高图上

$$
                         B_j=v'_j\cdot B_{j+1}.
$$

因此 $O_r=O[\vec v'_{<r}]$。一个方向由逐项应用，另一方向由
$B_j\circ v'_j=v'_j\circ B_{j+1}$ 及单射性逐项左除。

$w$ 的低码从第 $r$ 位起被全部 $t_i$ 固定。由提升唯一性，沿上述删除各步 $w$ 作为真图不变。因此主稿 28 §2 的恢复在这里给出

$$
     w(\xi)=\zeta\iff H^t_r(w)(s'(\xi))=s'(\zeta)
                                          \qquad(\xi,\zeta<\theta).
$$

对任意 $H'$ 成员亦可用晚阶段的稳定值计算，故 $w\in O_r\subseteq R_{[0,r)}$。任意有限族取共同的 $r$，结合 (4) 与 30 式 (4) 即得第 1 节末的结论。

## 5　特别的左因子

若 $u\in N$ 是原底集真见证，且 $t=\widehat u(J)$，则

$$
          e\circ u=I\quad\text{在 }\theta\text{ 上},\qquad
          q=H^t(u)|\theta .                                      \tag{7}
$$

事实上 $e\circ u=\widehat u\circ I=u\circ I$ 在序数上，而 $u$ 逐点固定 $I[\theta]$，用 30。故 $d=u|\theta$，由 (2) 得 (7)。这时 $R=M[H^t(u)]$，且 $H^t(u)\cdot B=k'$。对任意 $A$ 有

$$
                H^t(u)\in D_A\iff Y_A\subseteq q[\theta],
$$

右端的 $Y_A$ 和 $D_A$ 都取原先 $J$ 的系统。用 (5) 检验高图的必要性，或直接用 $R\subseteq D_A\Rightarrow C_{D_A}\subseteq C_R$。反向由 $s'[Y_A]$ 给出无界的 $B$ 固定点，在 $D_A$ 中恢复它即得。

式 (3) 分类的是 **额外给出 $B$** 的稀疏扩张。尚未据此把 $R_A$ 同原来的 $D_A$ 认同，亦未在无保底集条件下排除 $D_A$ 中的原底集见证。
