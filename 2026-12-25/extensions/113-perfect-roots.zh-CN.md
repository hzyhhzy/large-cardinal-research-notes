# 113　一个普通保图对已经给出根的完美分裂

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[主线第 88 篇](../main/88-nonisolated-roots.zh-CN.md)，$\Lambda$ 封闭，$p$ 为 $(V_\Lambda,\in,q)$ 的初等自图，$q$ 是非平凡初等自图，$h=\operatorname{crit}(p)>\sup q^n(\operatorname{crit}(q))$ 且 $q(h)=h$。应用写作 $\cdot$，普通复合写作 $\circ$。以下推导不使用选择。

## 1　可重复的局部分歧

令

$$
Q=q\cdot q,\quad h_i=p^i(h),\quad p_i=p^i\cdot p,
\quad P_i=q\cdot p_i,\qquad \theta=\sup_{i<\omega}h_i .
$$

这些图均固定 $\theta$。事实上当 $i\le j$，

$$
p_i(h_j)=P_i(h_j)=h_{j+1},\qquad q(h_j)=h_j.
$$

且 $P_i$ 的临界点为 $h_i$，$P_i\cdot Q=Q$。公式在充分高的共同固定秩段上对图的限制验证即可。

第 88 篇给出 $\eta\in[h_0,h_1)$，令 $\eta_i=p^i(\eta)$，则

$$
q(\eta_i)=\eta_i<(P_i\cdot q)(\eta_i).
$$

当 $j\ge i$ 时也有 $P_i(\eta_j)=\eta_{j+1}$，因为对 $p_i$ 成立且 $q$ 固定全部这些序数。

## 2　一棵树

对任意长 $n$ 的有限二进串 $\sigma$，令 $u_\sigma$ 为所有满足 $\sigma(i)=1$ 的 $P_{i+1}$ 按 $i$ 递增从左到右排列的普通复合。空复合为恒等。于是

$$
u_{\sigma 0}=u_\sigma,\qquad u_{\sigma 1}=u_\sigma\circ P_{n+1},\qquad
r_\sigma=u_\sigma\cdot q .
$$

选择从 $P_1$ 而非 $P_0$ 开始，使所有图都在 $V_{h_1}$ 上与 $q$ 相同。由左分配及应用与普通复合相容，

$$
r_\sigma\cdot r_\sigma=Q,\qquad r_\sigma\cdot Q=Q\cdot Q .
$$

写 $m$ 为 $\sigma$ 中 1 的个数，$j=n+1+m$。那么 $u_\sigma(h_{n+1})=h_j$，$u_\sigma(\eta_{n+1})=\eta_j$。$r_\sigma$ 固定 $h_j$ 和 $\eta_j$。在高度 $h_j$ 以下两个子节点都与 $r_\sigma$ 一样。对右子节点，这是把 $P_{n+1}\cdot q$ 在 $V_{h_{n+1}}$ 上与 $q$ 一致的事实沿 $u_\sigma$ 搬运。分歧恰有明确的标志：

$$
r_{\sigma 0}(\eta_j)=\eta_j<r_{\sigma 1}(\eta_j).
$$

再往下一代，已保留的高度至少为 $h_{j+1}$，所以后续不会取消这一分歧。上面并未断言右子节点固定 $h_j$ 本身。若 $\eta_j=h_j$，它恰好移动这个点。

## 3　每条路给一个根

给 $x\in2^\omega$，沿路取 $r_{x\restriction n}$ 在前述 $V_{h_j}$ 上限制的并，记为 $r_x$。高度共尾于 $\theta$。于是

$$
r_x:V_\theta\to V_\theta,\qquad
r_x\cdot r_x=Q\restriction V_\theta,\qquad
r_x\cdot(Q\restriction V_\theta)=(Q\cdot Q)\restriction V_\theta .
$$

初等性是因为每个有限参数列的像最终与同一张真正的 $V_\theta$ 初等自图一致。检验应用等式时，给定 $\alpha<\theta$，再取足够长初段，使 $r_x\restriction V_\alpha$ 的图本身已在当时保留的秩段中。这样对该限制图的作用与某张 $r_\sigma$ 完全相同，所有限制合在一起即给等式。

第二节的标志从根本身读出每个下一位，得到 $2^\omega$ 到这些根的一一嵌入。对每个给定的 $\gamma<\theta$，只要有限多位便可决定 $r_x\restriction V_\gamma$。因而以一致到指定秩为邻域时，这是一次连续的完美分裂，连读回各位也连续。

## 4　下方的另一种分歧

即使不去 $\theta$，$q\restriction V_h$ 也不是 $Q\restriction V_h$ 的孤立根。用[第 87 篇](../main/87-separating-subsets.zh-CN.md)的 $D,D'$，它们在 $B(q,h)$ 的所有 $h$ 子集上一致，但一个包含 $A=\operatorname{Fix}(q)\cap h$，另一个包含补集。

给 $\gamma<h$，把 $B_\gamma$ 和 $C_\gamma$ 分别定义为那些 $\xi<h$，使得存在 $Q\restriction V_h$ 的一张根延长 $q\restriction V_\gamma$，且分别固定、移动 $\xi$。这里的根要求是 $V_h$ 的初等自图。这两集合都在 $B(q,h)$ 中，因为 $Q\restriction V_h=q(q\restriction V_h)$，$h=q(h)$，而 $q\restriction V_\gamma\in V_h$，所用判据均为这几个参数的一阶定义。第一个集合含 $A$，第二个含其补，因此两集合的交同时在 $D,D'$ 里。

这条结论给 $h$ 下方每个指定秩的两种延长。第三节则一次给出较高的 $\theta$ 上的整棵树。没有证明所有分支都能再延长到 $V_{\theta+1}$ 或 $V_\Lambda$。
