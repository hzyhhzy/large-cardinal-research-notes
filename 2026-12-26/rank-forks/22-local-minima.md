# 22　局部最小临界点与选择见证的代价

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

以下在 ZF 中。令 $\delta$ 为最小 rank Berkeley 基数。像 [06 §5](06-cofinal-indiscernibles.md) 那样固定一组有限序数标记，使充分高的真图所保留的常元包括 $\delta$ 及较小基数的 rank Berkeley 反例表。把所需定义的正确秩段也点名。真图指保留这些标记的非平凡秩段初等自嵌入，临界点小于 $\delta$。其普通临界序列上确界为 $\delta$。因此真图临界点为 $d$ 时，在 $[d,\delta)$ 没有不动点。

对充分高的极限基数 $\alpha$，令 $m(\alpha)$ 为 $V_\alpha$ 真图的最小临界点。由[有限标记引理](../../2026-12-25/Rank-Berkeley-Mahlo.md)，它存在。若 $\beta<\alpha$ 也是允许高度，$p$ 是 $V_\alpha$ 的真图，则

$$
                    m(p(\beta))=p(m(\beta)).
$$

只用到 $\alpha$ 留出全部图、满足性判定及参数定义的秩余量。

## 1　平稳颜色的上界

取足够大的正则极限基数 $\Omega$，使其 club 滤子 $\delta^+$ 完备。也可以只取足够大且极限基数在其下共尾的不可数正则基数。这里采用 [Goldberg, Theorem 3.3](https://arxiv.org/pdf/2106.05916#page=12) 给出的高正则处的完备性及[旧稿 106](../../2026-12-25/Rank-Berkeley-Mahlo.md)给出的任意大弱 Mahlo 基数。

记 $E$ 为 $\Omega$ 以下允许高度中共尾性 $\omega$ 的点，$B_c=\{\alpha\in E:m(\alpha)=c\}$。则

$$
              B_c\text{ 平稳}\quad\Longrightarrow\quad
                     c<m(\Omega).                         \tag{1}
$$

取一张临界点为 $m(\Omega)$ 的 $V_\Omega$ 真图 $p$。在 $p$ 的极限封闭点 club 上，所有共尾性 $\omega$ 的允许高度都被 $p$ 固定。在与 $B_c$ 的交中取一点就有 $p(c)=c$，推出 (1)。因而有一个 club $C$ 使每个 $\alpha\in C\cap E$ 均满足 $m(\alpha)<m(\Omega)$。这是同时删除 $\delta$ 个非平稳例外的地方。

若 $B_c$ 平稳，$\alpha\in B_c\cap\operatorname{acc}(B_c\cap C)$，取一张临界点为 $c$ 的 $V_\alpha$ 真图 $p$。存在一个自然数 $n$ 使 $p^n(c)\ge m(\Omega)$，故

$$
 p^n[B_c\cap C\cap\alpha]\subseteq E\setminus C.
$$

这里 $p^n$ 是普通复合。$C\cap\alpha$ 不必被 $p$ 保持，也不必作为集合属于 $V_\alpha$。不能由此直接反证。

## 2　弱正规已足够，缺少的是同一张图

令 $U$ 是 $\Omega$ 上含全部 club、包含 $E$、$\delta^+$ 完备的超滤。可用 [Goldberg, Theorem 4.11](https://arxiv.org/pdf/2106.05916#page=21) 在 $E$ 上的一个 club 原子。于是唯一的 $c$ 满足 $B_c\in U$。本节**另假设** $U$ 弱正规，即每个在 $U$ 大集上回落的函数都在某个 $U$ 大集上被一个常数严格界住。这里不把弱正规性归给引用的原子性结论。

令 $P_\alpha$ 是 $V_\alpha$ 上临界点为 $c$ 的真图全体，$\alpha\in B_c$。不存在一族非空 $Q_\alpha\subseteq P_\alpha$，在 $U$ 大集上给出，且对每个 $\xi<\Omega$ 满足

$$
      \text{对 } U\text{ 几乎所有 }\alpha>\xi,\qquad
                \sup_{p\in Q_\alpha}(p(\xi)+1)<\alpha .  \tag{2}
$$

特别不能同时选出一张 $p_\alpha\in P_\alpha$。

若有这样的族，对各 $\xi$ 用弱正规性，令 $F(\xi)<\Omega$ 为最小的界，使在 $U$ 大集上 $Q_\alpha$ 的全部成员都满足 $p(\xi)<F(\xi)$。取 $F$ 的一个极限封闭点 $\gamma\in B_c$，并取一条共尾列 $\langle\xi_n:n<\omega\rangle$ 于 $\gamma$。只对这条列作可数交，即有一个 $\alpha>\gamma$，$Q_\alpha$ 中的每张图均满足

$$
              p(\xi_n)<F(\xi_n)<\gamma\quad(n<\omega).
$$

取其中一张，就有 $p(\gamma)=\gamma$。于是 $p(c)=c$，矛盾。逐个 $\xi$ 取最小可能值仅给出每个条件各有一张图，不能给出同一张图。

## 3　正规化后浓缩点的变化

若 $U$ 良基，可以在 $\Omega^\Omega/U$ 的良序中取最小的在常数以上的类，选其代表 $f$。由 [Goldberg, Lemma 3.6](https://arxiv.org/pdf/2106.05916#page=13) 前后的良基性结论，可把 $\Omega$ 及前述完备度取足够大。以下也可单独以良基性为假设。则 $W=f_*U$ 弱正规、含全部 club 且保留 $U$ 的完备度。

事实上 $W$ 含所有尾段。若 $g$ 是 $W$ 几乎处处回落的函数，则 $[g\circ f]_U<[f]_U$，由最小性 $g$ 在 $W$ 大集有常数界。若 club $D$ 的补集属于 $W$，则 $\alpha\mapsto\sup(D\cap\alpha)$ 在该补集上回落，却没有常数界。

若 $U$ 取自 club 原子，则每个充分高且固定 $\Omega$ 的秩段初等自图 $j$ 都满足

$$
                   \{\beta<\Omega:j(\beta)=\beta\}\in W. \tag{3}
$$

因为 $U$ 集中在共尾性 $\omega$ 的点，又延伸 club 滤子，$j$ 逐点固定 $U$ 大集。对任意 $A\subseteq\Omega$，$j(A)$ 与 $A$ 在这大集上一致，所以 $j(A)\in U$ 当且仅当 $A\in U$。若 $U$ 取自一个 club 原子 $T\subseteq E$，则 $j(T)$ 与 $T$ 模非平稳相等，故 $j(U)=U$。这时 $j([f]_U)=[f]_U$，在 $U$ 几乎所有 $\alpha$ 上

$$
            f(\alpha)=j(f)(\alpha)=j(f(\alpha)),
$$

推出 (3)。对一般的 $U$，只要再假设 $j(U)=U$，证明相同。

即使 (3) 对所有这样的高图都成立，也没有得到 $E\in W$。所以此法没有把第 2 节的弱正规假设消去。第 2 节还要求保留逐高度的选择或共同上界，这与全局的低标签稳定化是两个不同的要求。
