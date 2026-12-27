# 23　极限模型中的真实高图检验和伪纤维的合流

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [19](19-limit-codes.md) 和 [20](20-hereditary-stability.md) 的

$$
          S=\mathrm{HOD}_x,\quad
          S(s)=\mathrm{HOD}_{x,s},\quad
          N=\mathrm{HOD}_x(X_*),\quad
          M=\operatorname{dirlim}(V_Z,q_n).
$$

取 $s\in X_*$。这里 $S(s)$ 允许 $s$ 作一个整体参数。$N$ 允许有限多个 $X_*$ 成员。选图时统一点名所需各表。取外界充分高的正则基数 $\zeta>\theta+\omega$，再取高于 $\zeta+\omega\cdot 4$ 的正则基数 $\zeta'$，二者及所有参数均在 $Z$ 以下并留有构造和取满足性的余量。由 09、20，$J(\zeta)=\zeta$，$J(\zeta')=\zeta'$，且 $V_{\zeta'}^M$ 的每一成员最终被 $q_n$ 固定。

## 1　不能排除一般的 $\theta$ 长平稳分割

**结论。** $S$ 中每个 $\theta$ 的平稳集都在 $N$ 中平稳，$S(s)$ 中的也一样。特别

$$
              E_\omega^S\subseteq E_\omega^N\subseteq E_\omega^M
                      \quad\text{在 }\theta\text{ 以下}
$$

的三个集合均在 $N$ 中可分成 $\theta$ 个平稳块。

事实上 $N$ 中每个序数关系均在某个 $S(z)$ 中，$z\in X_*$。给定 $N$ 中任意 $f:\theta\to\theta$，固定 $x$ 及序数定义码，允许 $z$ 在 $X_*$ 上变化，保留所有给出同型函数的参数。各点所有值加一的上确界仍小于 $\theta$，因为 $X_*$ 是 $X$ 的 $\mathrm{OD}_x$ 子集，$x\in\mathrm{OD}_{a_0}$，而 $X$ 无 $\mathrm{OD}(X)$ 部分函数共尾映入 $\theta$。这如 [09 §2](09-same-height.md) 给出 $S$ 中逐点严格支配 $f$ 的函数。因此每个 $N$ 中的 club 包含一个 $S$ 中的 club。上述各模型均把 $\theta$ 视为不可数正则基数。对 $N$ 只须注意每条序数列已在某个 $S(z)$ 中即可。包含关系由 20 (1) 和传递性给出，$E_\omega^M$ 在 $S$ 中见 20 (2)。最后用 $S$ 中的平稳分割，剩余点并入第一项。

## 2　给试算加上真实高图检验

在 $M$ 中，考虑高图

$$
     T:V_{\zeta+\omega}^M\longrightarrow V_{\zeta+\omega}^M,
     \qquad t=T\restriction V_\zeta^M .
$$

要求 $T$ 初等，固定 $\zeta,b,J(\delta),J(\theta),J(\pi)$，临界点小于 $J(\delta)$。还可要求固定预定的有限批沿 $J$ 取像的常元。**没有**在下述检验中要求 $T$ 固定 $\theta$。定义

$$
 \mathcal A(\beta,s)
 \iff \exists T\text{ 如上}\quad
             T(\beta)=\beta,\quad T\restriction B_*=s
             \qquad (\beta<\theta,\ s\in X_*).
$$

低图用图代码表示。这个关系在 $N$ 中，整个表属于 $\mathrm{OD}_x$。为看清这一点，预先点名原层上 $\beta<\theta$、$s\in X$ 的对应存在表，原层的高图须固定 $\delta,\theta,\pi$ 及同一份原层常元。在每个足够晚的固定 $\eta<\theta$ 的层上，取原表的 $\eta\times X$ 部分，沿两因子的有界系统搬运，得到 $\mathcal A$ 在 $I(\eta)\times X_*$ 上的截段。计算同 [20 (2)](20-hereditary-stability.md)，只用真值关系，毋须从低迹恢复高图。取遍 $\eta$ 即可。遗传性用 $X_*$ 的传递性。

当 $\mathcal A(\beta,s)$ 成立时，令

$$
           g_{\beta,s}=\text{递增枚举 }\pi_\beta^*[s^+[X_*]] .
$$

采用部分函数约定，并在 $B_*,X_*$ 上计算 $s^+$。此式确实等于**每个**见证在 $\beta$ 以下的序数作用。因为 $T$ 固定 $\beta$ 和 $J(\pi)$，其在 $X_*$ 上逐点作用为 $s^+$，且 $\pi_\beta^*$ 满射到 $\beta$。故计算和存在表同样在 $N$ 中，给定 $s$ 后，所得序数图表在 $S(s)$ 中。

若 $V$ 是相同条件下固定 $\theta$ 的一张高图，低迹为 $s$，写 $v=V\restriction\theta$。这里大写 $V$ 临时表示一张集合图。对每个 $\xi<\theta$，

$$
 T_{s,\xi,\nu}=
 \{\beta\in E_\omega^M:\xi<\beta<\theta,\
          \mathcal A(\beta,s),\ g_{\beta,s}(\xi)=\nu\}
$$

当 $\nu=v(\xi)$ 时含有 $E_\omega^M$ 与一个 $M$ 中 club 的交，故在 $M$ 和 $N$ 中都平稳。只须取 $v$ 的极限封闭点且去掉一个有界初段。这里没有证明其他纤维在 $N$ 中不平稳。

## 3　共尾的伪纤维迫使任意晚逃逸

仍有同低迹且固定 $\theta$ 的 $V$。若 $\nu\ne v(\xi)$，每个 $\beta\in T_{s,\xi,\nu}$ 的见证 $T$ 都满足

$$
            \exists h\in(\beta,\theta)\quad T(h)\ge\theta .
$$

否则 $T[\theta]\subseteq\theta$。在 $M$ 内同时闭合 $T,V$，由 $\theta$ 正则并在可数共尾点连续，得到高于 $\xi$ 的共同不动点，用第 2 节的唯一性矛盾。$T$ 固定 $\beta$，所以第一次达到 $\theta$ 的输入严格高于 $\beta$。

还有一项局部加强。对所有充分晚的 $k$，若 $\beta\in T_{s,\xi,\nu}$ 且 $\beta>\kappa_k$，则

$$
         \exists\rho<\kappa_k\quad
                    g_{\beta,s}(\rho)\ge\kappa_k .         \tag{1}
$$

因为 $M$ 中每个 $\theta$ 上的 club 都含 $\kappa_k$ 的尾部。取 $M$ 中的 club $D$，用 20 (1) 可知其最终固定，故能取 $I(D)$。在 $M$ 中它是 $I(\theta)$ 上的 club，含 $I[D]$，由 $\sup I[\theta]=\theta$ 得到 $\theta\in I(D)$。用 $J_k(\kappa_k)=\theta$ 即证。特别 $v[\kappa_k]\subseteq\kappa_k$ 最终成立。$\kappa_k$ 外界正则，故在 $M$ 中也正则。若 (1) 不成立，如上在 $\kappa_k$ 以下同时闭合即矛盾。

若伪纤维在 $N$ 中平稳，则它在 $S(s)$ 中平稳。事实上对其中每一个在 $S(s)$ 中平稳且属于 $S(s)$ 的子集 $A$，有某个 $\rho>\xi$ 使

$$
 \{\gamma<\theta:\{\beta\in A:\beta>\rho,\
        g_{\beta,s}(\rho)=\gamma\}\text{ 在 }S(s)\text{ 中平稳}\}
                    \text{ 在 }\theta\text{ 中无界}.        \tag{2}
$$

对每个足够晚的 $\kappa_k$，由 (1)，在 $S(s)$ 中有某个 $\rho<\kappa_k$ 使 $g_{\beta,s}(\rho)\ge\kappa_k$ 在 $A$ 的平稳子集上成立。用到 $S(s)$ 中 $\theta$ 正则及小于 $\theta$ 个非平稳集合的并仍非平稳。在该模型中再压低到一个平稳常值 $\gamma\ge\kappa_k$。把对 $\lambda<\theta$ 的相同检验中最小的成功 $\rho<\lambda$ 记作 $f(\lambda)$，无则取零。由 [19 §1](19-limit-codes.md) 的尾滤正规性，$f(\kappa_k)$ 最终恒等于某个 $\rho$，从而有 (2)。$\rho>\xi$ 由单调和 $g_{\beta,s}(\xi)=\nu$ 得到。

## 4　有限次自施用以后合流

对高图 $T$ 定义 $t_n=T^n(t)$，$t=T\restriction V_\zeta^M$。这些都是 $V_\zeta^M$ 的自图，并分别具有低迹 $s^{[n]}$，记号见 [18](18-long-coalescence.md)。对每个 $\gamma<\zeta$，最终 $t_n(\gamma)=\gamma$。可以在 $V_{\zeta+\omega}^M$ 中考察被无穷多项移动的最小序数，$T$ 将整列送到去首项的列，若有最小序数，它被 $T$ 固定，从而从第零项起就固定，矛盾。

对 $V$ 的相应各项在 $\theta$ 上的限制记为 $v_n$。每一项都固定 $\theta$。若 $T$ 见证 $\mathcal A(\beta,s)$，则每个 $t_n$ 固定 $\beta$，又最终固定 $\theta$。所以

$$
                 \forall^\infty n\qquad
          t_n\restriction\theta=v_n,\qquad
          g_{\beta,s^{[n]}}=v_n\restriction\beta .              \tag{3}
$$

第二式的试算按枚举公式直接计算。此处没有要求 $t_n$ 本身仍延拓到 $\zeta+\omega$。对所需的有界高度和固定常元，$V_\zeta^M$ 内的初等性已经足够。

特别在 $N$ 中，由 $s$ 可统一算出每个 $\gamma<\theta$ 上 $\langle v_n\restriction\gamma:n<\omega\rangle$ 的尾等价类，这里不允许错位，只删除共同的有限初段。取任意使 $\mathcal A(\beta,s)$ 成立的 $\beta>\gamma$，例如最小的一个，计算各 $s^{[n]}$ 在 $\beta$ 处的枚举并限制到 $\gamma$，失败时填空即可。存在性由 $V$ 的共同高不动点保证。若取等价类作为集合，只取对应模型内的代表，所算出的这条具体代表在 $S(s)$ 中。

更有一个外界统一界

$$
 \exists m,n_0<\omega\quad
 \forall k\ge m\ \forall n\ge n_0\qquad
                      v_n(\kappa_k)=\kappa_k .                  \tag{4}
$$

整个 $\langle v_n:n<\omega\rangle$ 在 $M$ 中，由 20 (1) 取 $m$ 使 $q_k$ 在 $k\ge m$ 时全固定它。先对 $\kappa_m$ 用上一段的最终固定，取 $n_0$。再用 $q_k(\kappa_k)=\kappa_{k+1}$ 逐步搬运即可。

式 (3) 没有给出适用于所有 $\beta<\theta$ 的单个 $n_0$。式 (4) 只在一条外界共尾列上给出统一性。这条列不属于 $N$。因此还不能在 $N$ 中把各个局部尾部拼成整列的一个全局尾部。
