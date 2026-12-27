# 57　单步提升在每个标准区间内恰好共尾

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇精确计算 [56](56-cofinal-realizations-at-the-full-height.md) 一步操作在标准种子处可以达到的上界。沿用该篇的 $d,L,p,\theta,\Lambda,s_i,B_i$。记

$$
             T_\eta=\{p(f)(\eta):f:d\to V_d\},\qquad
             D_\eta=\{Z\subseteq d:\eta\in p(Z)\}
                                 \quad(d\le\eta<K).
$$

则 $D_{s_i}=B_i$。

## 一　上界

若 $s_i\le\eta<s_{i+1}$，有

$$
                      T_\eta=T_{s_i},\qquad T_\eta\cap K=s_{i+1}.
                                                               \tag{1}
$$

据[旧稿 25 第二、四节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，每个 $T_\eta\cap K$ 都是包含 $\eta$ 的初段，且 $T_{s_i}\cap K=s_{i+1}$。所以两个种子都在对方的生成集中。若一个种子由另一个的代表函数得到，复合代表函数就给出相应的生成集包含。用于表示种子的函数可先改成 $d\to d$，错误类型处填零。故得 (1)。

取任一 $t:V_\theta\prec V_\theta$，要求 $t(d)=d$，且固定点集属于 $D=B_0$。令 $q_t=p^+(t)$ 如 56 第二节。对 $\eta$ 属于上述区间，记 $a_t=t\restriction d:d\to d$，则

$$
                 \eta\le q_t(\eta)=p(a_t)(\eta)
                                  =[a_t]_{D_\eta}<s_{i+1}.
                                                               \tag{2}
$$

这是因为 $q_t(K)=K$，故求值在 $T_\eta\cap K$，而在这里函数商的序位和真实值相同。故每个区间都被每张这样的图保持为子集。等式 (2) 并不要求 $q_t$ 固定区间的左端。

## 二　精确共尾性

固定 $n<\omega$，任意 $\zeta<d$，以及任意有限个 $X$ 参数。令 $\mathcal T$ 为满足下列条件的 $t:V_\theta\prec V_\theta$。

$$
        \zeta<\operatorname{crit}(t)<d,\qquad t(d)=d,\qquad
        t(B_j)=B_j\ (j\le n),
$$

并要求固定上述 $X$ 参数。该族由 [24](24-finite-ordinal-parameters.md) 非空，对通常复合封闭。由 $t(D)=D$ 满足第一节的固定点集要求，且由 $t(B_j)=B_j$，$q_t$ 固定 $s_j$ 对 $j\le n$ 成立。

**定理。** 对每个 $i>n$ 及 $s_i\le\eta<s_{i+1}$ 有

$$
                 \boxed{\quad
                   \sup_{t\in\mathcal T} [a_t]_{D_\eta}
                     =\sup_{t\in\mathcal T}q_t(\eta)=s_{i+1}.
                          \quad}                              \tag{3}
$$

此外任意有限多个这样的共尾要求可由同一张图满足。

只需证左端 $\eta=s_i$。固定 $s=s_i$，令

$$
                         h=\sup_{t\in\mathcal T}(q_t(s)+1).
$$

有 $s<h\le s_{i+1}$。由 $q_{t_1\circ t_2}=q_{t_1}\circ q_{t_2}$，对每个 $t\in\mathcal T$ 均有

$$
                                  q_t[h]\subseteq h.           \tag{4}
$$

这里的复合等式在每个 $\Lambda_j$ 截段上直接沿 $p$ 搬运即可。式 (4) 没有假设 $q_t(h)=h$。

假设 $h<s_{i+1}$。由 (1) 取 $f:d\to d$ 满足 $p(f)(s)=h$。在 $\mathcal T$ 中增添以下有限组固定条件，再在其中取临界点最小的 $t$。
* 固定 $B_j$ 对全部 $j<i$。
* 固定 [56 第四节](56-cofinal-realizations-at-the-full-height.md) 中的码 $G$，及其各项在种子 $d$ 处的代表函数。
* 固定 $f$，并固定 $J_h=\{C\in\mathcal A:r(C)<h\}$。

由 24 如前保证非空。记 $q=q_t$，$u$ 为 $t$ 在码上的作用。两图保持 $\Pi$，在 $X$ 上相同，且 $u(s)=s,\ u(h)=h$，因为 $t(B_{i-1})=B_{i-1}$ 且 $t(J_h)=J_h$。

必有 $q(s)>s$。否则由 $q(s)=s$ 及 $t(f)=f$，

$$
                         q(h)=p(t(f))(s)=h .
$$

又 $q$ 固定每个 $s_j$ 对 $j<i$，因而连同 $q(s)=s$ 可知它固定每个 $B_j$ 对 $j<i$。如 56 第四节，$q$ 还固定其他全部参数，包括 $J_h$。于是固定新候选族的最小临界点，矛盾。这里正是选入 $f$ 的用处。单凭 (4) 不足以这样证明。

由 $u(s)\ne q(s)$ 及公共的 $\Pi$ 和 $X$ 上作用，$u,q$ 在整个 $[s,K)$ 上没有等值点。令 $z=u\circ q$，由 (4) 及 $u(h)=h$，

$$
                        s\le z^m(s)<h\quad(m<\omega).
$$

这条列在 $K$ 中有界，按 [28](28-bounded-sequences.md) 属于 $W'$ 及 $H$。所以 $z$ 固定其上确界，这个序数也被 $u,q$ 同时固定，矛盾。这就证明 $h=s_{i+1}$，得到 (3)。有限多个要求各取一张图后作复合，用每张图都不减小序数即得共同见证。

## 三　给定步数的精确上界

在 [56 第三节](56-cofinal-realizations-at-the-full-height.md) 的 $S_m(p)$ 中，还可算出对每个 $m<\omega$ 均有

$$
                     \sup S_m(p)=s_{n+1+m}.                    \tag{5}
$$

零步时 $S_0(p)=\{s_{n+1}\}$，此处是普通上确界。一步时对所有可用图用 (2) 给出严格上界，再在第二节将指定的 $Y$ 作为固定参数，所得 $\mathcal T$ 的每张图都构成可用操作，故由 (3) 共尾。

对 $m>1$，取第一步产生 $p'$。由归纳假设，自 $p'$ 开始的剩余 $m-1$ 步有上确界

$$
                         s_{n+m}^{p'}=q_t(s_{n+m}).
$$

这里 $p'$ 仍见证同一最小目标的 10，且此前测度和要求保留的 $Y$ 仍然合格。对所有第一步再取上确界即得 $s_{n+m+1}$，由 (2)、(3)。这说明 56 的共尾性也可以按有限步数分层逐级证明。

同一计算允许在每次操作中额外固定任给的有限个 $X$ 参数。若在以上证明中加一个要求 $\operatorname{crit}(t)>\zeta$，则固定点转移和参数保持仍然成立。
