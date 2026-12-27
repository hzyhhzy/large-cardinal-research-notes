# 58　同一张低图在两个延伸下有不同的共尾范围

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [57](57-exact-finite-step-bounds.md)。首先把该篇的见证域由 $V_{d+\omega\cdot2}$ 换成许多高于 $K$ 的 $V_H$。然后证明在这些高域中，存在一个序数，原自图能把它推到 $K$ 中任意高，沿 $p$ 提升后的同迹图却始终保持它所在的标准区间。

## 一　在共同固定高度上使用 57

令

$$
  \mathcal I=\{a:V_d\prec V_d:F_a\in D\},\qquad
  E^*=\{H<L:\forall a\in\mathcal I\quad p(a)(H)=H\}.
$$

按 [24 第二节](24-finite-ordinal-parameters.md)，$E^*\in p(D)$。这批高度与 [35](35-condensation.md) 使用的结构编号 $E$ 无关。

取任一 $H\in E^*$，大到使 $V_H$ 中含 $K$、函数商及秩表的完整计算，并有 $\omega$ 层余量。取整数 $i\ge1$、$\zeta<d$ 及有限个 $X$ 参数。令 $\mathcal T_H$ 为所有

$$
              t:V_H\prec V_H,\qquad
      \zeta<\operatorname{crit}(t)<d,\quad
      t(d)=d,\qquad t(B_j)=B_j\ (j<i)
$$

且固定各指定参数的图。由 24 取更高处的图先固定 $H$ 再限制，保证其非空。令

$$
                 q_t=p(t\restriction V_d):V_L\prec V_L .
$$

这里不用把整个 $t$ 放进 $p$ 的定义域。$q_t$ 固定 $d,H$，在 $X$ 上与 $t$ 相同，且 $q_t(s_j)=s_j$ 对 $j<i$ 成立。

**命题。** 对所有 $j\ge i$ 及 $\eta\in[s_j,s_{j+1})$，

$$
                   \sup_{t\in\mathcal T_H}q_t(\eta)=s_{j+1}.
                                                               \tag{1}
$$

证明用 57 的同一轨道。由 $q_t(\eta)=p(t\restriction d)(\eta)$ 仍有 (1) 的上界。若左端在 $\eta=s_j$ 处不共尾，令

$$
                       h=\sup_{t\in\mathcal T_H}(q_t(s_j)+1)<s_{j+1}.
$$

由通常复合封闭，全部 $q_t[h]\subseteq h$。取 $f:d\to d$ 使 $p(f)(s_j)=h$。在 $\mathcal T_H$ 中增添固定 $h,f$ 及 $B_k$ 对 $k<j$ 的要求。还要求固定 [32](32-uniform-coding.md) 的一张表 $\Pi$ 及它在种子 $d$ 的低处代表，表按 [54](54-the-fork-at-the-exact-rank.md) 取在 $T_p$ 内。可把 $H$ 的前置秩下界取得超过表的秩，它的图只涉及 $K$ 以下的序数和 $X$ 输入。由 24 非空。

取增添条件后的最小临界点图 $t$。若 $q_t(s_j)=s_j$，则 $q_t(h)=h$，且 $q_t$ 固定所有添加的参数。尤其 $H$ 因为在 $E^*$ 中而自动固定，故 $q_t$ 固定定义这一最小临界点的全部资料，矛盾。于是 $t(s_j)=s_j<q_t(s_j)$。两图在 $[s_j,K)$ 上全分歧，因为保持同一 $\Pi$ 且在 $X$ 上相同。但 $t\circ q_t$ 从 $s_j$ 出发的普通迭代有界于 $h$，其上确界应被两图同时固定，矛盾。这次所有有关的有界可数序数列都直接在 $V_H$ 内。证得 (1)。

若只想要 $q_t$ 在给定区间共尾，也可在 $\mathcal T_H$ 中事先加入一批有限标记 $b\in T_{s_j}\cap V_H$，只要它们各自在 $V_L$ 中可由有限个序数和 $X$ 参数定义。在最小化步骤另加入 $p(g)(s_j)=b$ 的代表 $g$。若 $q_t(s_j)=s_j$，则 $q_t$ 自动保持 $b$。其余证明不变。

## 二　共同固定的高度不提供新的高序数定义

**引理。** 任给有限个 $H_k\in E^*$。若 $\beta<K$ 在 $V_L$ 中可由

$$
                d,\quad(B_j:j<i),\quad (H_k)_k,\quad
                     \text{有限个 }X\text{ 参数}
$$

唯一定义，则 $\beta<s_{i+1}$。

取第一节的图族时把下标 $i$ 提高到 $i+1$，使 $t$ 还固定 $B_i$，并加入所需的 $X$ 参数。所选高度可任意取一座足够高的 $E^*$ 成员。于是每个 $q_t$ 固定 $s_i$ 及更早种子，故固定每张 $B_j$ 对 $j<i$ 成立。还自动固定全部 $H_k$。所以 $q_t(\beta)=\beta$。若 $\beta\ge s_{i+1}$，因标准种子共尾于 $K$，有 $j\ge i+1$ 且 $s_j\le\beta<s_{j+1}$。但 (1) 表明这些 $q_t(\beta)$ 共尾于 $s_{j+1}$，矛盾。

这里允许另加有限个小于 $s_{i+1}$ 的序数参数。对每一个这样的 $\alpha$，取 $p(g)(s_i)=\alpha$，再要求 $t$ 固定 $g$ 即可。

## 三　同一低迹在两处表现出的共尾高度

在 $V_L$ 中定义

$$
                h_H=\min\{\beta<K:
                         \sup_{t\in\mathcal T_H}t(\beta)=K\}.
$$

则此最小值存在，并且

$$
                        s_i<h_H<s_{i+1}.                         \tag{2}
$$

先证存在。若没有这种 $\beta$，令 $f(\beta)=\sup\{t(\beta)+1:t\in\mathcal T_H\}<K$。该函数只用有限个序数和 $X$ 参数在 $V_L$ 中定义，因为有限张 $B_j$ 有同层隔离。任取起点，重复取更大的函数值并作可数上确界，所得序数仍严格小于 $K$。否则得到[旧稿 25 第六节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 禁止的可定义可数共尾列。于是所有 $t$ 有无界多共同固定点。

取 $Z=\bigcap_{t\in\mathcal T_H}t[K]$，它无界。由同一不可定义共尾结论，$Z$ 的序型为 $K$。否则其按序枚举和从 $X$ 的子集到该较小序数的允许参数满射复合，即会共尾到 $K$。用 24 取更高处一张图 $w$ 固定全部定义参数及 $H$，临界点介于 $\zeta,d$ 之间。则 $w\restriction V_H\in\mathcal T_H$，且 $w(Z)=Z\subseteq w[K]$。令 $e:K\to Z$ 为递增枚举，$w(e)=e$。每个 $e(\alpha)$ 都等于某个 $w(\gamma)$。由 $w(Z)=Z$ 得 $\gamma\in Z$，写 $\gamma=e(\xi)$，便有 $\alpha=w(\xi)$。故 $w[K]=K$，与临界点矛盾。这一步亦见[同组 24 第二节](../rank-forks/24-recursive-screen.md) 的像集论证。

各 $t$ 固定 $s_i=R(B_{i-1})$，所以 $s_i<h_H$。上界由第二节直接得到，因为 $h_H$ 的定义只使用该节列出的参数。于是任意给定 $\mu<K$ 和 $\lambda<s_{i+1}$，可使**同一张** $t$ 满足

$$
                    t(h_H)>\mu,\qquad q_t(h_H)>\lambda,
                          \qquad q_t(h_H)<s_{i+1}.
$$

前两项先分别取图再复合，第三项由 57 第一节。两张作用图在 $X$ 上完全一致。若还要求 $q_t(s_i)>s_i$，再用一次 (1) 和复合即可。

这里没有宣称 $h_H$ 由 $d$ 及 $X$ 参数单独定义，式 (2) 可依赖 $H$ 和先前的测度。也没有得到一张图同时使所有坐标都任意接近各自上界。
