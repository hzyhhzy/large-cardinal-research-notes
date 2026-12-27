# 24　按试算高度递归，滤掉第一次无界的例外

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [23](23-real-high-trials.md) 的 $S,N,M$，且取 $\delta$ 为最小 rank Berkeley 基数。$\delta$ 及 $I(\delta)=J(\delta)$ 在 $\theta$ 以下。对后文所用的高图，要求固定 $\delta$ 并逐点固定 $\delta$ 以下的序数。这个要求有真例子。[13](13-internal-shifts.md) 的 $J(q_1)$ 在合适秩段上的限制临界点为 $d_1>\delta$，且固定 $\theta$。选图时预先点名所需的高度和原层常元。

这里的目的是处理 $\theta$ 以下的试算值，而不假定 $M$ 与 $N$ 计算的平稳性相同。得到的是一种必要的无界性层次，并未推出反证。

## 1　由下往上定义一张试算表

令 $\lambda=\delta+1$。只在 $\beta\in(\lambda,\theta)$ 做试算。对给定的 $s\in X_*$ 及 $\beta$，若 $\pi^*_\beta[s^+[X_*]]$ 的序型为 $\beta$，记 $g_{\beta,s}$ 为其递增枚举，记号见 23。若代码不适用或序型不正确，则本项失败。

下面的递归使用一项辅助运算。设给定极限序数 $\tau>\lambda$ 和序数关系

$$
 R\subseteq\{(\gamma,\xi,\nu):\lambda<\gamma<\tau,\
                              \xi,\nu<\gamma\}.
$$

按 $i\le\lambda$ 计算 $C_i^\tau,h_i^\tau$。若某一步缺少 $h_i^\tau$，从这一步停止，仍保留此前的结果。

* $C_0^\tau=(\lambda,\tau)$。极限步为此前各 $C_j^\tau$ 的交。
* 给定 $C_i^\tau$，令

$$
 b_i^\tau(\xi)=\sup\{\nu+1:\exists\gamma\in C_i^\tau\
                                      R(\gamma,\xi,\nu)\},\qquad
 h_i^\tau=\min\{\xi<\tau:b_i^\tau(\xi)=\tau\}.
$$

* 当 $h_i^\tau$ 存在且需要继续时，对 $\xi,\rho<\tau$ 取 $w_i^\tau(\xi,\rho)$ 为最小的 $\gamma\in C_i^\tau$ 使

$$
        \xi<\gamma,\qquad
        \exists\nu\ge\rho\quad R(\gamma,\xi,\nu).
$$

没有时取零。令 $C_{i+1}^\tau$ 是 $C_i^\tau$ 中所有满足下列要求的极限序数 $\beta$。

$$
 \beta>h_i^\tau,\qquad
 \forall \xi<h_i^\tau\quad b_i^\tau(\xi)<\beta,\qquad
 \forall \xi,\rho<\beta\quad w_i^\tau(\xi,\rho)<\beta .       \tag{1}
$$

现在按高度 $\beta<\theta$ 递归定义 $R$。此前各高度的 $R$ 已知。对它在 $\beta$ 以下的截段运行上面的辅助运算，得到一份可能停止的表。要求试算通过下列条件。

1. $\beta>\lambda$ 是极限序数，$g_{\beta,s}$ 存在，逐点固定所有 $i\le\lambda$。
2. $g_{\beta,s}$ 固定这份局部表上每个已定义的 $h_i^\beta$，$i\le\lambda$。
3. $g_{\beta,s}$ 在 $D_\omega=E_\omega^M$ 的点连续。

定义 $R(\beta,\xi,\nu)$ 表示至少一项通过，且该项在 $\xi$ 处取值 $\nu$。未用的高度填空。此处没有让一个高度的检验取决于同一高度的结果。整个 $R$ 属于 $S$。事实上 $X_*,\pi^*$ 在 $N$ 中，由 $x$ 统一定义，递归只用它们和序数。最后 $R$ 是序数关系。递归的有界性也使 $N,M$ 计算相同的 $R$。

每个 23 里的高图 $T$ 若满足开头的额外要求，并固定 $\beta>\lambda$，$\beta$ 极限，则 $s=T\restriction B_*$ 的试算通过。第一条和第三条由实际序数作用直接给出。第二条因为 $R$ 在 $\beta$ 以下的截段是从 $\beta,\lambda,\delta,X_*,J(\pi)\restriction\beta,D_\omega\cap\beta$ 定义的，且所有这些对象均被 $T$ 固定。特别 $D_\omega\cap\beta$ 只用 $\beta$ 以下的可数共尾性，不必额外要求 $T$ 固定 $\theta$。表由相同参数确定，各下标又被逐点固定。

## 2　不存在能同时界住所有真图的表

在 $M$ 中令 $\mathcal P$ 是开头这些高图中固定 $\theta$ 的全部 $T$。有一张更高的图 $L$ 固定这整个集合并且其相应限制在 $\mathcal P$ 中。取 $L=J(q_1\restriction V_{\zeta+\omega\cdot 2})$，各标记预先点名。$L$ 固定 $\theta=J(\kappa)$ 用 $q_1(\kappa)=\kappa$，见 [06 (5)](06-cofinal-indiscernibles.md)。$L$ 固定 $\delta$ 且在 $\delta$ 以下恒同用 [13 (1)](13-internal-shifts.md)。高图的定义和满足性判定都在 $L$ 的域内。这里特意在两个不同的高度使用图，未要求一张图保持与自己同域的图类。

有某个 $\xi<\theta$ 满足

$$
                  \sup_{T\in\mathcal P} T(\xi)=\theta .         \tag{2}
$$

若否，在 $M$ 中各点取出所有值加一的上确界。在此函数的极限封闭点中取共尾性 $\omega$ 的点，得到共尾多共同不动点，因为 $\theta$ 在 $M$ 中正则。于是

$$
                Y=\bigcap_{T\in\mathcal P}T[\theta]
$$

在 $M$ 中有序型 $\theta$。又 $L(Y)=Y\subseteq L[\theta]$。取其递增枚举 $d$，每个 $L(d)$ 的值都在 $L[\theta]$ 中。由 $L(d)$ 单射及初等性，如 [20 §3](20-hereditary-stability.md) 得 $L[\theta]=\theta$，违反临界点小于 $\theta$。

对 $M$ 中任意 club $C\subseteq\theta$，每个 $T\in\mathcal P$ 都有共尾多个极限不动点在 $C$ 中。只需在 $M$ 中用可数次闭合。第 1 节于是给出

$$
             \sup\{\nu+1:\exists\beta\in C\ R(\beta,\xi,\nu)\}
                             =\theta
$$

对式 (2) 中的同一 $\xi$ 成立。

## 3　每删去一层，就推迟一次首次无界

对整张 $R$ 在 $\tau=\theta$ 运行第 1 节的辅助运算，省去上标 $\theta$。所有 $C_i$ 都是 $S$ 中的 club，所有 $h_i$ 都有定义。确实，每当 $C_i$ 为 club，第 2 节给出 $h_i\le\xi$。式 (1) 的下一个集合仍是 club，由 $S$ 中 $\theta$ 正则及 $h_i<\theta$。极限步只交至多 $\lambda$ 项。

若 $\beta\in C_{i+1}$，则

$$
                  C_j^\beta=C_j\cap\beta,\qquad
                  h_j^\beta=h_j\quad(j\le i).                  \tag{3}
$$

按 $j$ 归纳。已得 $C_j^\beta=C_j\cap\beta$ 时，式 (1) 对 $w_j$ 的封闭性说明，对于 $\eta,\rho<\beta$，全局只要有某个相应高度能在 $\eta$ 达到 $\rho$，则 $\beta$ 以下已有见证，且两边最小见证相同。因此 $b_j^\beta(\eta)=\min(b_j(\eta),\beta)$。式 (1) 的其余条件给出 $h_j^\beta=h_j$。对 $\eta<h_j$，两个上确界也相同，故用 (1) 继续计算下一层时在 $\beta$ 以下得到相同集合。极限步直接取交。

由局部检验第 2 条，每个 $\beta\in C_{i+1}$ 处通过的图都固定 $h_i$。较低坐标的界保持不变或变小。因此

$$
           h_i<h_{i+1}\quad (i<\lambda),\qquad
           \sup_{i\le\lambda}h_i\le\xi<\theta .                 \tag{4}
$$

若 $0<j\le\lambda$ 是共尾性 $\omega$ 的极限，且在 $M$ 中有一条共尾于 $j$ 的可数列，则更有 $\sup_{i<j}h_i<h_j$。事实上 $C_j$ 上的通过图固定此前各 $h_i$，由检验第 3 条也固定它们的上确界。对任意严格更低坐标用已有层的界即可。

这里 (4) 的推迟长度不够给出矛盾。可以让局部表的下标变长，但一旦允许图移动下标 $i$，真实的图一般只保证把 $h_i^\beta$ 送到 $h_{T(i)}^\beta$。不能在第 1 节继续硬性要求固定所有这类坐标，同时援引第 2 节的真图来保证无界。
