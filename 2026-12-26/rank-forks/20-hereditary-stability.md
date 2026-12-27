# 20　遗传最终固定、完整的有界表及共尾候选的量词障碍

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [07](07-wellfounded-limit.md) 的直接极限 $M$ 和 [19](19-limit-codes.md) 的 $b,B,X,B_*,X_*$，$b$ 是外界不可数正则。这里把“最终固定”直接在外部秩段使用，避免先取 HOD。

## 1　一整段恰等于遗传最终固定部分

先取一个足够高的外界正则基数 $\zeta>\theta+\omega$，再在选择图时点名 $\zeta$，确保 $Z$ 高过 $\zeta$ 并留足余量。$J(\zeta)=I(\zeta)=\zeta$，见 [09 §1](09-same-height.md)。记 $W=V_\zeta^M=J(V_\zeta)$。有

$$
 \boxed{ W=\{y\in V_\zeta:
     \forall z\in\operatorname{tc}(\{y\})\ \forall^\infty n\ q_n(z)=z\},
       \qquad I\restriction W\in M .} \tag{1}
$$

每个 $z$ 的最终起点可以不同。

令 $k_n=J_n\restriction V_\zeta$。它们由从相应层开始的 $q_j\restriction V_\zeta$ 系统计算，其目标都是 $W$。沿 $q_n$ 搬运整个尾部系统，得 $q_n(k_n)=k_{n+1}$。因此 $q_n$ 逐点固定 $k_n[V_\zeta]$，所有更晚的图也固定这些点。$W$ 是各层点像的并，又传递，故有 (1) 从左向右的包含。

任取 $z=k_n(v)\in W$。有

$$
 J(k_0)(z)=J_n(k_n)(J_n(v))
             =J_n(k_n(v))=J_n(z)=I(z).
$$

这里 $J(k_0)=J_n(k_n)$ 由上段的移位关系给出。$k_0\in V_Z$，故 $I\restriction W=J(k_0)\in M$。反向按秩归纳，若 $y$ 遗传最终固定且其全部成员已在 $W$，则

$$
      y=\{z\in W:(I\restriction W)(z)\in I(y)\}.
$$

逐个成员用共同的充分晚层即可检查。右边在 $M$ 中可分离，$I(y)$ 本身在 $W$ 中。由 $y$ 的秩界得到 $y\in W$。所用分离只是一项有界集合运算，可沿 $J$ 从足够高的 $V_Z$ 搬运。

因此预先为 $N=\mathrm{HOD}_x(X_*)$ 点名统一表至 $\theta+\omega$ 时，

$$
       V_{\theta+\omega}^N\subseteq M,\qquad V_{b+1}^N=X_* .
$$

每个有界 $N$ 成员可用 $x$、有限个 $X_*$ 成员及序数恢复，故由 19 (1) 最终固定。遗传部分也在相同秩界，适用 (1)。反向 $X_*$ 传递，每个成员本来就能作 $N$ 的参数。

## 2　可恢复的恰是目前用到的真初段

有

$$
            \pi^*=J(\pi)\restriction\theta\in \mathrm{OD}_x,\qquad
            D_\omega=\{\alpha<\theta:\operatorname{cf}^M(\alpha)=\omega\}
                       \in\mathrm{HOD}_x .
            \tag{2}
$$

对任意 $\eta<\theta$，充分晚有 $q_n(\eta)=\eta$。$q_n$ 固定 $\pi$，在 $X$ 上作用为 $a_n^+$，在 $\eta$ 上的作用由 $\pi_\eta[a_n^+[X]]$ 求递增枚举得到。于是在这两个系统上同时取直接极限，将层上的三元关系

$$
       R(\xi,z,\gamma)\quad\Longleftrightarrow\quad
             \xi<\eta,\quad\pi_\xi(z)=\gamma
$$

搬到极限。所得就是 $J(\pi)\restriction I(\eta)$，因为 $J_n(\pi)=J(\pi)$。一旦换用 $x$ 的其他代表，充分晚的系统相同，所以所得表不变。由 $\sup I[\theta]=\theta$ 取并即得第一项。把原层的可数共尾性表也预先点名并用同一方法，得到第二项。这里用 $M$ 计算共尾性，外界实际共尾性并不自动等于它。

$X_*,\pi^*,D_\omega$ 都在 $M$ 中，并且 $J(q_1\restriction V_\zeta)$ 固定这三个对象及 $\theta$。这张图的低作用为 $s=J(a_1)\in X_*$。它在 $\theta$ 上的作用 $v=l_1\restriction\theta$ 已在 $S$ 中，见 [13](13-internal-shifts.md)。

## 3　一个确切的排除结论

令 $t=J(q_1\restriction V_\zeta)$，所以 $t\restriction\theta=v$。则

$$
   \boxed{\mathcal Z=\mathcal P(\theta^2)\cap N\in M,\qquad
                 v\notin t(\mathcal Z).} \tag{3}
$$

$\mathcal Z$ 本身是 $\mathrm{OD}_x$，且预先可对所有可能的 $x$ 统一点名它的定义表。$X_*$ 从 $x$ 计算，$q_n$ 固定整个集合。由第 1 节的遗传最终固定性得 $\mathcal Z\in M$。

对 $z\in X_*$ 若它编码 $B_*$ 上的图，记 $z^+$ 为在 $X_*$ 上的有界并延拓。考察 $\mathcal Z$ 中所有严格递增的 $g:\theta\to\theta$，要求它在 $D_\omega$ 的各点连续，并有一个这样的 $z$ 满足

$$
  g[\beta]=\pi^*_\beta[z^+[X_*]]
      \quad\text{对所有 }\beta<\theta\text{ 且 }g(\beta)=\beta .
      \tag{4}
$$

这些检查仅用已给集合，$M$ 与外界对它们一致。对给定的 $z$ 至多有一张这样的 $g$。事实上两候选都在 $M$，其内 $\theta$ 正则，故从任意起点反复严格超过两图在当前点的值再取可数上确界，得到任意高的共同不动点，利用 (4) 即得相等。

令 $\mathcal G$ 为通过测试的图族。它属于 $M$，且是 $X$ 的 $\mathrm{OD}_x$ 部分满射像，按上段给 $z$ 指派唯一的成功图即可。若 $v\in t(\mathcal Z)$，则 $v\in t(\mathcal G)$，因为 (2) 的参数都被固定，真低码 $s$ 对 $v$ 通过全部测试。因而 $\mathcal G$ 非空。

置 $C=\bigcap_{g\in\mathcal G} g[\theta]$。它在 $\theta$ 共尾。给定起点，每步取各像集中严格更高的最小点的上确界。每一步都小于 $\theta$，理由是没有 $X$ 上的 $\mathrm{OD}_x$ 共尾映射。这里 $x\in\mathrm{OD}_{a_0}$，可用 [02 §2](02-separated-pair.md)。这也是 $M$ 中从 $\mathcal G$ 和起点作出的同一递归，所以可数上确界在 $\theta$ 以下，且在每个像集中，利用原像列和 $D_\omega$ 处的连续性即可。因 $\theta$ 在 $M$ 中正则，$C$ 的序型为 $\theta$。

于是

$$
                 t(C)\subseteq v[\theta]=t[\theta].
$$

取 $C$ 的递增枚举 $d:\theta\to C$。每个 $t(d)$ 的值在 $t[\theta]$ 中，拉回得该值属于 $t[C]$，故 $t(d)$ 的每个下标都属于 $t[\theta]$。这是因为 $t(d)$ 为单射且 $t(d)(t(\alpha))=t(d(\alpha))$。从而 $t[\theta]=\theta$，与 $d_1=\operatorname{crit}(t)<\theta$ 矛盾。这证明了 (3)。

## 4　为什么还没有反证

$S\subseteq N$，所以 $v\in\mathcal Z$。它落在 $\mathcal Z$ 中，却不在 $t(\mathcal Z)$ 中。特别地不能用这些参数的外部可定义性直接宣布 $t$ 固定该候选集合。若在 $M$ 中改查 **所有** 通过 (4) 的图，每个低码仍至多给一张，而且 $t$ 固定这项内部检验。上面的证明反而说明，全部成功低码的集合与整张取图运算不能同时属于 $\mathrm{OD}_x$。

一个具体差别在于有界检验。对 $\beta<\theta$ 试算 (4) 右边的递增枚举，在真不动点上给出所求限制。若它仅在 $\beta$ 以下通过连续性及较低不动点相容性检验，则未必已知 $v[\beta]\subseteq\beta$。当真图逃出 $\beta$ 时，不能在 $\beta$ 内同时闭合真图和拟合图来排除后者。参见[第 21 篇](../main/21-shift-coloring.md)中对同一截段上两张自图的唯一性证明。这个域条件正是把有界表恢复升级为全分支判定时须补的部分。
