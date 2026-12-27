# 59　多固定一个高序数后，原高度的真实图族就能逐层反复分歧

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇不使用 54 的博弈。相对于 [58](58-exact-game-traces-and-all-prefixes.zh-CN.md)，主要进展是把搬运后得到的记录逐条重新实现于原来的高度。所需上方假设只是一张自图和临界点处一张更低的自图。无需第二条方程、指定的测度支撑或任何形式的选择。

## 一　定义和结论

设 $\Lambda$ 是封闭高度，$d<\Lambda$ 封闭且有 [56 第四节](56-decreasing-real-supports-and-regular-gaps.zh-CN.md) 的 $R(d)$。给定 $z\in V_\Lambda$，对每个满足相同前提的 $a\le d$ 置

$$
  \mathcal A_a(z)=
  \{t:\text{有任意高的极限 }\Gamma<\Lambda\text{ 及初等自图 }
       F:V_\Gamma\to V_\Gamma,\
       \operatorname{crit}F=a,\ F(z)=z,\ t_F=t\}.
$$

$t_F$ 是 58 第一节的完整可数种子记录。无关高度填空。$\mathcal R_a(z)$ 为这些记录的首项测度族。仅指定首项并要求任意高的实际图，定义也相同。只要在该首项下把全部见证图按低秩记录分型，总有一型仍任意高。所有图只需是集合。

**定理。** 存在 $b(z)<\Lambda$，对每个 $\eta\in(b(z),\Lambda)$，每个

$$
                      t\in\mathcal A_d((z,\eta)),\qquad W=t(0)
$$

及每个 $X\in W$，有非空族

$$
              t\in\mathcal C\subseteq\mathcal A_d(z)
$$

使得每条记录的首项都含 X，且对每个 $u\in\mathcal C$、每个自然数 n，

$$
 \boxed{\quad
   \operatorname{otp}\{\rho_d(v(n)):v\in\mathcal C,\ v|n=u|n\}=K_d .
                         \quad}
\tag{1}
$$

此外对原记录 t 的每个 n，令 $\sigma_n=\rho_d(t(n))$，则

$$
  \operatorname{otp}\{\rho_d(v(n))<\sigma_n:
                         v\in\mathcal C,\ v|n=t|n\}=\sigma_n .
\tag{2}
$$

式 (2) 中集合的元素是满足显示限制的秩值。特别是 $\sigma_0=\rho_d(W)$ 以下有整个 $\sigma_0$ 序型的**实际**首项测度秩，且每张测度都能由原高度以下的任意高图实现，同时保留 z 并含 X。

若有一张 $j:V_\Lambda\prec V_\Lambda$，临界点 d，固定 z，则对任意高的 $\eta$ 定理适用于 $t=t_j$。取 j 的固定极限点作图的高度即可。这样的点无界，因为 $\Lambda$ 及 d 封闭，j 在可数递增上确界处连续。在首跳族中只需在充分晚的首跳 $\Lambda$ 上用较早的成员作 j，$R(d)$ 由 56 第四节给出。

## 二　把整条记录送回自己的低处表

低处表 $A=\langle\mathcal A_a(z):a<d\rangle$ 可编码在 $V_{d+1}$。计算用 $\Lambda$，沿图搬运只使用表。对所有 $a<d$ 满足前提的 a 和不在 $\mathcal A_a(z)$ 中的可能记录 u，取相应图的高度上界。所有下标在 $V_\Lambda$ 中，由 $\Lambda$ 封闭可统一取上界 $b(z)<\Lambda$，并包括计算低处 $R(a)$ 所需余量。

设 $\eta>b(z)$，t 如第一节。取一张实现 t、固定 $z,\eta$ 的 $F_*$，高度 $\Gamma_*>\eta$。对所有高度 $\Gamma>\Gamma_*+\omega\cdot4$ 的同类 F，均有

$$
                           t\in F(A)(d).
\tag{3}
$$

否则在 $V_\Gamma$ 中考虑存在一张较低高度的图 G，临界点 $a<d$ 满足 $R(a)$，固定 z，高度超过 $\eta$，却有 $t_G\notin A(a)$。该断言为假。沿 F 搬运后，$a=d,G=F_*$ 却给出一个见证，因为 F 固定 $z,\eta$ 且 $t_{F_*}=t$，矛盾。只须使用显式表 A 和低秩种子计算，没有将“任意高”作为 $V_\Gamma$ 的真值。

## 三　把整个截面逐条实现于原处

式 (3) 中 $F(A)(d)$ 的所有可能值都在 $V_\Lambda$ 内的一个固定集合中。各项是 d 上超滤的可数列，秩只需 $d+\omega$ 的余量。按 $\Lambda$ 封闭，有某个共同值 D，仍有任意高的 F 取得它。我们有

$$
                       t\in D\subseteq\mathcal A_d(z).
\tag{4}
$$

后一包含是关键。

任给 $\gamma<\Lambda$。对每个 $a<d$ 和 $u\in A(a)$，都有高度超过 $\gamma$、固定 z 的见证。把每个下标的最小可用高度取上确界，并预留余量，得共同界 $h_\gamma<\Lambda$。没有给每个下标选择图。取高度超过 $h_\gamma$ 足够多、$F(A)(d)=D$ 的 F。在 F 的定义域内同时为真的是

$$
  \forall a<d\ \forall u\in A(a)\
   \exists G\quad
      \operatorname{crit}G=a,\quad
      \operatorname{ht}G>\gamma,\quad
      G(z)=z,\quad t_G=u .
$$

沿 F 搬运，取 $a=d$ 及任意 $u\in D$，得到真实图 G，固定 $F(z)=z$，高度超过 $F(\gamma)\ge\gamma$。因为 $\gamma$ 任意，式 (4) 得证。这里不要求 $u\in D$ 有首个种子包内的代表，也未选择 D 上的见证函数。

## 四　求稳定集

取一张第二、三节给出的 F。记

$$
        H_n=\{F(f)(s_n^F):f:d\to V_d\},\qquad
        H_n\cap K_d=s_{n+1}^F=\sigma_n .
$$

由 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，每个 $H_n$ 包含 $V_{d+1}$，且在 $V_{F(d)}$ 内对有限个本集合参数的唯一定义封闭。这里 $D=F(A)(d)\in H_0\subseteq H_n$，因为 A 的每个值都在 $V_d$。$t|n\in H_n$ 由较早的秩及同层隔离集得到。

在 D 内首先只保留首项含 X 的记录。随后反复删除违反 (1) 的记录，极限取交，直至稳定。完全照 58 第三节的论证，t 不可能被删。若它因 n 首次被删，该前缀首次出现投影序型低于 $K_d$ 的阶段、投影和序型都由 $D,X,t|n,n$ 等参数唯一读出，故都在 $H_n$。序型低于 $\sigma_n$，投影的每一项亦可从序号读出，因而都低于 $\sigma_n$，与 t 仍给出 $\sigma_n$ 矛盾。

稳定集即所需 $\mathcal C$。其中 t 的第 n 个前缀的秩投影属于 $H_n$，且含 $\sigma_n$。于是 $\sigma_n$ 在该投影中的序号不能小于它自己，否则能在 $H_n$ 中由序号读出 $\sigma_n$。这证明 (2)。由 (4)，反复分歧全部发生在真实的 $\mathcal A_d(z)$ 内。

## 五　同一临界点上的严格上升列

有第一节的 j 时，定义

$$
         m(z)=\min\{\rho_d(W):W\in\mathcal R_d(z)\}
                   \qquad(j(z)=z).
$$

对每个超过 $b(z)$ 的 j 固定序数 $\eta$，

$$
                     m(z)<m((z,\eta))<\rho_d(U_j).
\tag{5}
$$

第一个严格不等式将 (2) 用于右侧最小值的见证。第二个再用一次定理，在 $(z,\eta)$ 后多固定一个足够高的序数，并取 $t_j$。

从任意固定 $z_0$ 出发，令 $z_{\alpha+1}=(z_\alpha,\eta_\alpha)$，取 $\eta_\alpha$ 为高于 $b(z_\alpha)$ 的最小 j 固定序数。极限 $\gamma<d$ 取 $z_\gamma=\langle z_\alpha:\alpha<\gamma\rangle$。每一项均被 j 固定，且任何临界点 d 的图若固定极限项就固定以前各项。故 $(m(z_\alpha):\alpha<d)$ 严格递增，始终在同一临界点 d 上、同一个 $\rho_d(U_j)$ 以下。这条列用最小序数递归，不需要在不同高度同时选图。

到长度 d 时，j 可能移动整个前缀，不能把上述极限步骤直接延长。另一个界限是得到的 $\mathcal C$ 要保留 z，未要求其中每条记录还能保留多出的 $\eta$。若对每个固定参数都能无条件免费增加任意高的这个额外固定点，式 (5) 会立刻排除这种加强。
