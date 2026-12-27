# 首次极限处混合共尾度的精确界限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是 ZFC + I0 的必要条件。采用 [06](../main/06-stationary-at-the-limit.md) 的基底和受限映射编码。外部假设 ZFC，取 proper I0 迭代，记

$$
  M=L(V_{\lambda+1}),\quad P=M_\omega,\quad G=P[j_\omega],\quad
  I_m=i_{m,\omega},\quad \lambda_*=I_m(\lambda),\quad
  \nu=\lambda^+=(\lambda_*^+)^P.
$$

有限阶段都是 $M$，$\kappa_m=\operatorname{crit}(I_m)\nearrow\lambda$，$I_m(\kappa_m)=\lambda$。$P\subseteq G\subseteq M$，$\lambda$ 在 $P$ 中是强不可达基数，在 $M$ 中共尾度为 $\omega$。这两模型的 $V_\lambda$ 相同。用到 [Schlutzenberg 的定理 4.2、引理 6.4 和定理 6.5](https://arxiv.org/pdf/2006.01077)。特别 $s=i_{\omega,\omega+\omega}$ 的临界点为 $\lambda$，对每个 $B\in P$ 有 $I_m(B)=s(B)$ 对充分大的 $m$ 成立。另外 $\langle I_m\restriction \nu:m<\omega\rangle\in M$，$s\restriction\nu\in P$，$I_m(\nu)=s(\nu)=\nu$。在 $M$ 对长度至多 $\lambda$、在 $P$ 对长度至多 $\lambda_*$ 的族可作选择。

## 1. 旧样本判据

取无限基数 $\chi<\lambda$。在每个模型中令 $Y$ 为 $\nu$ 中非零极限序数的非空子集，大小至多 $\chi$。用 $Y_{<\theta}$ 限制到每个坐标共尾度均小于 $\theta$ 的样本，另记

$$
  Y_{\rm bd}^M=\bigcup_{\theta<\lambda} Y_{<\theta}^M,\qquad
  Y_{\rm ub}^M=Y^M\setminus Y_{\rm bd}^M .
$$

在 $P$ 中 $Y_{<\lambda}^P=\bigcup_{\theta<\lambda}Y_{<\theta}^P$。对 $A\subseteq Y$，称其为零若存在 $\nu$ 中的 club $D$ 使 $A$ 中没有 $x\subseteq D$。零理想在相应模型中对 $<\nu$ 并封闭。下文的正性、等价、商都以此为准。

**判据。** 存在 $M$ 中的 club $E\subseteq\nu$，使对所有 $x\in Y^M$ 且 $x\subseteq E$，有

$$
  x\in P \quad\Longleftrightarrow\quad x\in Y_{\rm bd}^M
       \quad\Longleftrightarrow\quad x\in Y_{<\lambda}^P.
$$

因此旧样本在 $M$ 中模零恰为有界共尾度样本。

证明。取 $E$ 为所有 $I_m\restriction\nu$ 的共同极限闭点组成的 club。对 $\alpha\in E$，令 $\tau=\operatorname{cf}^M(\alpha)$，则 $\tau<\lambda$。取 $\kappa_m>\tau$，有 $I_m(\alpha)=\alpha$，故 $\operatorname{cf}^P(\alpha)=\tau$。若 $x\in Y_{\rm bd}^M$ 且 $x\subseteq E$，选一个同时大于 $\chi$ 和这些共尾度上界的 $\kappa_m$。搬运 $x$ 的枚举可知 $I_m(x)=x$，故 $x\in Y_{<\lambda}^P$。

反过来，若 $x\in P$ 且在 $M$ 的大小至多 $\chi$，则 $x$ 的序型小于 $\chi^+$。$P$ 与 $M$ 在此基数及更小基数上一致，故 $P$ 也计算 $|x|\le\chi$。用 $E$ 上共尾度相等和 $P$ 中 $\lambda$ 正则，得证。

## 2. 各有界部分的布尔商

**定理。** 对任意 $\chi,\theta<\lambda$，包含映射诱导同构

$$
 Q^P(Y_{<\theta}^P)\ \simeq\ Q^M(Y_{<\theta}^M).
$$

此外，对任一大于 $\max(\theta,\chi)$ 的 $\kappa_n$，这两个代数都是少于 $\kappa_n$ 个原子的全幂集代数。

证明。判据保证两个域在 $E$ 上一致。给定 $A\subseteq Y_{<\theta}^M$，选 $\kappa_m>\max(\theta,\chi)$，则 $I_m(A)$ 与 $A$ 在 $E$ 上一致。这给出满射。旧的零集仍为零。若 $B\in P$ 在 $P$ 中为正，在 $M$ 中却有 club $D$ 见证其为零，取 $I_m(B)=s(B)$。在 $P$ 中，$I_m(D)$ 和 $s\restriction\nu$ 的极限闭点 club 的交含有某个 $x\in B$ 的全部坐标。由 $\operatorname{crit}(s)=\lambda$ 及 $\chi,\theta<\lambda$，可知 $s(x)=x$，故 $x\in s(B)$，与 $I_m(D)$ 见证 $I_m(B)$ 为零矛盾。

小性按 [乙 03](../cross-checks/i0/03-simultaneous-partitions.md) 的同一论证。给定上述 $n$，有限 shift $j_n$ 逐点固定 $Q^M$，因为在 $j_n\restriction\nu$ 的极限闭点 club 上这些样本全固定。因此不存在 $\kappa_n$ 到该商的单射 $f$，否则 $j_n(f)(\kappa_n)$ 既固定又不在 $f$ 的值域中，违背初等性。$\lambda$-DC 给出该商的小良序枚举。取每类一个代表，根据全体代表的成员位串分区。位串数小于 $\kappa_n$，零的区合并仍为零，正的区决定每类，故商为其全幂集。$P$ 中的同样断言可按初等性由 $I_m$ 搬运，选择 $m>n$ 以固定所用的三个指标。

## 3. 合并全部有界部分

包含给出单射

$$
  Q^P(Y_{<\lambda}^P)\ \longrightarrow\ Q^M(Y_{\rm bd}^M).
$$

为证单射，只要注意 $P$ 中任一正集已有某个 $\theta<\lambda$ 的限制为正，因为只有 $\lambda<\nu$ 个限制。再用第二节即可。

**这个单射严格不满。** 具体地，两边的原子恰好一一对应，并可在 $P$ 中选出一个由 $\lambda$ 枚举的完整原子代表表。该表在 $M$ 中仍是完整原子代表表。用它标号，包含映射恰为

$$
  \mathcal P(\lambda)^P\ \subsetneq\ \mathcal P(\lambda)^M .
$$

事实上，每个正集都有正的有界部分，每个这样的部分的原子数小于 $\lambda$。用长度 $\lambda$ 的选择及 $\lambda\cdot\lambda=\lambda$，原子总数至多 $\lambda$。另一方面，按单点样本的共尾度取值可得 $\lambda$ 个互不相交的正集，故恰为 $\lambda$。每个有界域都是全域的一个相对区间，故在有界域中为原子的类在全域也为原子。由第二节，各旧原子仍为原子，且全体新原子都来自旧原子。零理想关于 $\lambda$ 长并封闭，故取原子任意子族的代表并实现了相应幂集同构。在 $P$ 中 $\lambda$ 正则而 $M$ 中可取一条共尾 $\omega$ 序列，这就给出一个缺失的原子子族。

旧域 $Y^P$ 还允许共尾度至少 $\lambda$ 的坐标。对整个旧域取包含时，应先删去这些样本。它们在 $M$ 中为零，而在 $P$ 中甚至有正的单点层。其余部分的像以 $Y_{\rm bd}^M$ 为单位。若全体样本都作单位，包含不保补。$Y_{\rm ub}^M$ 为正，因为在 $M$ 的任何 club 中可依次取共尾度分别为 $\kappa_m$ 的点组成可数样本。故 $\chi\ge\omega$ 时出现的是原子新子族和全新样本两种不同现象。

## 4. 对中间模型的说明

$P$ 与 $G$ 对 $V_{\lambda_*+2}$ 一致，故对本题中的样本及其任意族、club、样本的有界枚举一致。具体而言，在 $P$ 中每个样本可由至多 $\chi$ 个在 $\lambda_*$ 子集上的良序编码，合并成一个 $V_{\lambda_*+1}^P$ 的元素。反过来在 $G$ 中也可作同样编码，因为 $G$ 不新增 $\lambda_*$ 上的关系，保有 $\nu=(\lambda_*^+)^G$ 和所需选择。每个族通过取所有编码的逆像而回到 $P$。因此上述判据和商结论也给出 $G$ 到 $M$ 的答案。

这里没有得到 I0 的矛盾。任何企图把第二节的同构直接合并到第三节全域的论证，都需要额外解决原子子族的可用性。
