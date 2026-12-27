# 40　种子不必正规，落在整个比较秩上界以内就足够

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [39](39-rank-criterion-for-simultaneous-support.zh-CN.md)。本篇把该文三项等价中的真实性要求换成以下条件。表中每张超滤 E 或为主超滤，或有某张足够长的外图 p 和一个 $\beta\le\eta<K$ 使

$$
          E=\{X\subseteq\beta:\eta\in p(X)\},\qquad
          \operatorname{crit}(p)=\beta,\qquad p(\beta)=L .
\tag{1}
$$

可统一以 $p:V_{\beta+\omega\cdot 3}\prec V_{L+\omega\cdot3}$ 为例。每张图可不同，无需选择一列。实际在 $\beta$ 处还已有 [29](29-true-cofinal-forks.zh-CN.md) 的本底图，用于所有比较秩层的隔离。本篇没有把 (1) 理解成所有 $\beta$ 完备超滤自动满足的条件。固定一张 p 虽能在 L 以下表示它们全部，未必能在 K 以下表示它们全部。

## 一　每张图的种子按等长的可读初段分块

对 (1) 的任一实现写

$$
     H_\eta^p=\{p(f)(\eta):f:\beta\to V_\beta\},\qquad
     \sigma_\eta^p=\min(\mathrm{Ord}\setminus H_\eta^p).
$$

用 $p$ 的标准种子列 $s_j^p$ 及相应 $D_j^p$。由 [旧稿 25 第二至四节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，有

$$
\begin{gathered}
      H_\eta^p\cap K=\sigma_\eta^p>\eta,\qquad
      \sigma_\eta^p\le\rho(E),\\
      s_0^p=\beta,\qquad s_{j+1}^p=\rho(D_j^p)=\sigma_{s_j^p}^p,
      \qquad \sup_j s_j^p=K .
\end{gathered}
$$

对任一 $s_j^p\le\eta<s_{j+1}^p$，有

$$
             H_\eta^p=H_{s_j^p}^p,\qquad \sigma_\eta^p=s_{j+1}^p .
\tag{2}
$$

事实上两个种子互在对方的可读初段内，分别取一个 $\beta\to\beta$ 的代表函数并作复合。由此还有 $E=f_*D_j^p$ 及 $D_j^p=g_*E$ 的双向表示，故同一块内各超滤在 39 第五节的支撑转移中等价。

旧稿 25 所需的低临界点图只要固定 $\beta$ 并作用在比较表及有关代码以上的秩段。本底假设已给出这样的图，即使 L 超出本底首跳族的上端也不影响。具体地，在需要应用尾图时可统一取 $\Theta(V_{\beta+2})+\omega\cdot2$ 这座由 $\beta$ 指定的高度，它同时低于每个 L。其余种子计算在相应封闭的 $V_L$ 中按低处同一张比较表进行。

## 二　可读长度共尾恰好等于秩共尾

对任意一批有上述实现的 E，不要求下标小，有

$$
       \sup_E(\rho(E)+1)=K
       \quad\Longleftrightarrow\quad
       \sup_{E,p,\eta}\sigma_\eta^p=K .
\tag{3}
$$

从右到左由 $\sigma_\eta^p\le\rho(E)$。反向设所有可读长度都不超过 $\delta<K$。用固定的本底图 i 取一个本底标准种子的包 B，使 $B\cap K$ 包含 $\delta$。由 (2)，每个 E 都是某张 $D_j^p$ 的函数像，而所有这些 $D_j^p$ 的秩都不超过 $\delta$。每张 $D_j^p$ 都在 B 内，因为该秩及一个同层隔离集即可唯一读出它。所有 $\beta\to\beta$ 的函数也都在 B 内，故全部 E 都在 B 内。于是所有 $\rho(E)\in B\cap K$，统一有界。主超滤只有有界秩，可另行加入。

## 三　完整的支撑判据

在 (3) 的左边成立时，以本底标准种子列 $s_m$ 为准。对每个 m 用全部完备超滤的一次良序指定一张 E，使其有 $\sigma_\eta^p>s_{m+1}$ 的实现。按 39 第二、三节编码

$$
                 X_m=\{f:\beta\to\beta:[f]_E=s_{m+1}\}.
$$

若 t 保持此低处谓词，且 $F_t$ 属于所有给定的 E，固定 m 再取相应 p、$\eta$，记 $r=p(t)$。则 r 固定 $\eta$，故固定 $\beta$。后一步可用旧稿 25 第二节的计算，$\beta$ 是首个使 $\Theta(\mathcal P(\alpha))>\eta$ 的 $\alpha$。于是对任何一个为 m 标出的 f 有

$$
         r(s_{m+1})=r(p(f)(\eta))
                    =p(t^+(f))(\eta)=s_{m+1}.
$$

末式用商序号在可读初段上的正确性。余同 39，推出 $F_t\in D_m$ 对全部 m 成立，矛盾。

故在第一段限定的表中，[39 第一节](39-rank-criterion-for-simultaneous-support.zh-CN.md) 三项等价完整保留。更一般地，表中其余超滤可以完全任意，只要满足本篇条件的子族秩共尾，就已经有一个阻止同时支撑的低处谓词。

## 四　允许先作任何给定有限次低处操作

若对原表的每张超滤保持固定点集，39 第五节允许用一个低处谓词同时把支撑转移到任意已指定的可数多张函数像或地方求和因子。对有限元组的任一耦合也成立。具体地，若 H 是 $\beta^m$ 上各投影分别为 $E_{x_0},\ldots,E_{x_{m-1}}$ 的超滤，$F_t^m\in H$。又 t 逐点固定 $F_t^m$，所以 H 在 t 的逆作用下不变。对函数像再用 39 的标记论证。若 H 可数完备，该论证适用于 $\beta^\omega$ 上各投影已受支持的耦合，这里以 $\beta^\omega\subseteq V_\beta$ 及相应函数图的低处代码为准。

因而即使原表的成员都没有指定的小种子表示，只要一批这样的低处操作后能读出共尾长的初段，仍然触发第三节的反证。不能为了应用这一结论而预先假定每张非真实正规测度都有真实正规的非主函数像。
