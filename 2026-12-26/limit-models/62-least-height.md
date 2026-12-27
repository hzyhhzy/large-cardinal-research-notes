# 两种支撑和优先次序能在多低的序数实现

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [60](60-paired-supports.md)、[61](61-orbit-order.md)。仍写
$\lambda_0=\lambda,\ \lambda_n=k^{\circ n}(\lambda)$。对任意 $\xi<\Theta$ 且 $r=r(\xi)>0$，令

$$
      j=r-1,\qquad D=[0,r)\setminus B(\xi),\qquad
                  d=|D|,\qquad C=F(\xi)\cap B(\xi).
$$

由 60，$D\subseteq F(\xi)$ 且 $j\in C$。61 的自由排列是 $C$ 的排列，作用在未压缩的原指标上。

**定理。** 给定一个符合 60 的非空支撑对及符合 61 的优先次序。使它能由某个 $\xi<\lambda_n$ 实现的最小 $n$ 为

$$
      \begin{cases}
             d & C\text{ 的第一优先项是 }j,\\
             d+1 & C\text{ 的第一优先项不是 }j .
      \end{cases}                                                  \tag{1}
$$

在第一种情形全体 $D$ 下标都先按自然顺序出现，其后为 $j$，最后才是其余的 $C$ 下标。

## 1　恰好达到下界时的全部序数

对任意 $j<\omega,\ D\subseteq [0,j)$ 及 $d=|D|$，有

$$
 \{\xi<\lambda_d:B(\xi)=[0,j]\setminus D\}
           =g_D\big[[\kappa_j,\kappa_{j+1})\big].                  \tag{2}
$$

其中 $g_D$ 是 [主 30](../main/30-ordinal-support.md) 的升序普通复合。

先任取具有该 $B(\xi)$ 的 $\xi<\Theta$。由有限值域交有唯一的 $\eta$ 使 $\xi=g_D(\eta)$。由于 $D$ 的每一项小于 $j$，$J_j,J_{j+1}$ 都与 $g_D$ 交换。因此 $\eta$ 被 $J_{j+1}$ 固定而被 $J_j$ 移动，故 $\eta\ge\kappa_j$。特别

$$
       \xi\ge g_D(\kappa_j)=\rho_{D\cup\{j\}},
       \qquad \rho_{D\cup\{j\}}\ge\lambda_{d-1}\quad(d\ge1),        \tag{3}
$$

用 [迭代 23](../iterations/23-iterated-root-support.md)。若 $\xi<\lambda_d=g_D(\lambda)$，则 $\eta<\lambda$，从 $J_{j+1}$ 在 $[\kappa_{j+1},\lambda)$ 没有不动点得到 $\eta<\kappa_{j+1}$。

反之取 $\kappa_j\le\eta<\kappa_{j+1}$。则 $\xi=g_D(\eta)<\lambda_d$ 被 $J_{j+1}$ 固定而被 $J_j$ 移动，所以 $r(\xi)=j+1$。它在每个 $i\in D$ 的 $v_i$ 值域内。若在 $[0,j]$ 中还有其它这样的下标，则 (3) 对较大的下标数给 $\xi\ge\lambda_d$，矛盾。这证明了 (2)。

因而 $\rho_{D\cup\{j\}}$ 恰为具有所给 $B$ 的最小序数。在 $\lambda_d$ 以下这些实现全落在互不相交的区间

$$
   [\,\rho_{D\cup\{j\}},\ \rho_{D\cup\{j+1\}}\,).                 \tag{4}
$$

后端点是 $g_D(\kappa_{j+1})$。对相同 $d$，由 iterate 23 的字典序，(4) 的左端点按 $D$ 的递增列接 $j$ 的字典序排列，右端点是同长度的下一个左端点。这里并没有说 $g_D$ 的像填满区间。

## 2　低于 $\lambda_d$ 时的优先次序

设 $\xi<\lambda_d$ 如 (2)。任意稀疏重编号 $f$ 都保持 $\lambda_d$，而

$$
          D(\Pi_f \xi)=f[D],\qquad j(\Pi_f \xi)=f(j)
$$

由 60 式 (2)。所以当两组 $(f[D],f(j))$ 不相同时，重编号所得两序数的比较恰是 (4) 的比较。于是 $D$ 的每一项及最后一个 $j$ 依次优先于剩余的 $C$ 项。这证明 (1) 的两个下界。比较中可在足够大的间隙内单独变动任意两个坐标，从而检测 61 的每一对优先关系。

## 3　实现下界

对无限序数 $\alpha$，令 $\operatorname{code}_\alpha$ 表示给定固定长度的 $\alpha$ 元组在其字典良序中的位置，空元组取 $0$。

先设 $C$ 的第一项为 $j$，记余下指定次序为 $b_1,\ldots,b_t$。取

$$
       \eta=\kappa_j+
         \operatorname{code}_{\kappa_j}
                       (\kappa_{b_1},\ldots,\kappa_{b_t}),\qquad
                                  \xi=g_D(\eta).
$$

因为 $\kappa_j,\kappa_{j+1}$ 都是无限基数，$\eta\in[\kappa_j,\kappa_{j+1})$，于是 (2) 已给出 $B(\xi)$。对重编号的 $\xi$ 比较时，先按 (4) 比较 $D,j$。若这些下标的像都相同，便在同一 $g_{f[D]}$ 的值域内反读。此时给定的 $\kappa_{f(j)}$ 相同，只需比较
$(\kappa_{f(b_1)},\ldots,\kappa_{f(b_t)})$ 的字典序。故每个所需位置都实际影响值，其余位置都不影响。尤其用 $\sigma_i,\sigma_{i+1}$ 作两个重编号，就得到 $F(\xi)=D\cup C$ 和全部所需的优先次序。

现在 $C$ 的首项不限，写整个排列为 $b_0,\ldots,b_t$。对每个 $b\in C$ 令 $S_b=(D\cap b)\cup\{b\}$。则 $\rho_{S_b}<\lambda_d$，取

$$
       \xi=\operatorname{code}_{\lambda_d}
           (\rho_{S_{b_0}},\ldots,\rho_{S_{b_t}})<\lambda_{d+1}.
$$

上界用 $P$ 中 $\lambda_d,\lambda_{d+1}$ 均为无限基数。61 §5 的比较直接适用，得需要的优先次序和 $F$。为核对 $B$，这里的进位参数 $\lambda_d$ 在每个 $v_i$ 的值域内。对 $d=0$ 是 $\lambda=v_i(\kappa_i)$，对 $d>0$ 是 $\lambda_d=v_i(\lambda_{d-1})$。故用该参数编解码时，码属于 $v_i$ 值域当且仅当各分量都属于该值域。各分量的 $B$ 取并正是 $[0,j]\setminus D$，由 60 式 (4)。得到 (1)。

## 4　每个允许高度都可由一条轨道共尾达到

更强地，若 $n$ 不小于 (1) 的最小值，可以在 $\lambda_n$ 下找到所给支撑和次序的单个 $\xi$，使

$$
               \sup_{f:\omega\nearrow\omega}\Pi_f(\xi)=\lambda_n .
                                                                    \tag{5}
$$

此处只取严格递增 $f$。若 $n=d$，第 3 节的首个构造已足够。由 (4)，轨道中各点在相应的 $\rho_{f[D\cup\{j\}]}$ 之上或与之相等，后者只要首下标无界即共尾于 $\lambda_d$，见 iterate 23。

现设 $n\ge d+1$。对任意 $b\in C$，令

$$
    D_b=D\cap b,\qquad h=n-|D_b|,\qquad
    \beta_{b,h}=\sup v_b[\lambda_{h-1}],\qquad
                  \delta_b=g_{D_b}(\beta_{b,h}).
$$

每个 $h\ge1$，且 $\beta_{b,h}<\lambda_h$ 因 $v_b|\lambda_{h-1}\in P$，$\lambda_h=v_b(\lambda_{h-1})$ 在 $P$ 正则。当 $b$ 趋向无穷时，对固定 $h$，$\beta_{b,h}$ 共尾趋向 $\lambda_h$。每个小于 $\lambda_h$ 的序数都在所有充分晚的 $v_b$ 值域内且原像小于 $\lambda_{h-1}$，故有此结论。$J_i$ 只对下标 $b$ 作相应跳号，所以这列严格递增，若有相邻两项相等则会从该处起恒定。

因此 $\delta_b<\lambda_n$，其 $F$ 恰为 $D_b\cup\{b\}$。确实重编号只用这些位置，$b$ 的变动会改变值，而 $D_b$ 中每个位置都已在相应的 $v_i$ 值域检验中通过，故由 60 式 (1) 必在 $F$ 内。又 $B(\delta_b)=[0,b]\setminus D_b$。61 说明这些项的比较顺序是 $D_b$ 递增后接 $b$。

当下标组按重编号变化时，$\delta_b$ 共尾达到 $\lambda_n$。对 $|D_b|$ 归纳，零项情形即 $\beta$ 的结论。固定首下标的像为 $a$，后面各项在足够晚的区间变化，内侧复合的值共尾达到 $\lambda_{n-1}$，故再施 $v_a$ 后的上确界为 $\beta_{a,n}$。再让 $a$ 无界即得结论。这里在有限组之间预留原有的最小间距不妨碍每一轮让最初的自由下标无界。

取 $b=b_0$ 为 $C$ 的首个优先项，$t=|C|-1$，令

$$
  \xi=\lambda_d^{\,t}\cdot\delta_{b_0}
                +\operatorname{code}_{\lambda_d}
                 (\rho_{S_{b_1}},\ldots,\rho_{S_{b_t}}).
$$

幂和积都是序数运算。$\xi<\lambda_n$ 因两项均在 $P$ 中的无限基数 $\lambda_n$ 以下。首分量已经共尾，故 (5) 成立。首分量与原有 $\rho_{S_{b_0}}$ 有相同的两套支撑和相同的轨道比较顺序，进位参数仍在每个根的值域中，故全部支撑和优先次序仍正确。
