# 67　一个任意高的序数种子在 $K_h$ 中能到哪一层

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

接续[第 25 篇](../obstructions/25-canonical-regular-ladder.zh-CN.md)关于 $K=K_h$ 的计算。以下使用其假设和结论。记 $p:V_a\to V_b$ 的临界点为 $h$，$L=p(h)$。另有一张高处的低临界点自图固定 $h$。再要求 $h+\omega\cdot 2<a$。设 $\gamma$ 为非零序数，$\gamma+\omega\cdot 2<a$，且

$$
\gamma+\omega<L.
$$

高处的单个序数种子是指 $\eta<p(\gamma)$。所有 $h$ 值函数的图都在源中。记

$$
J_\eta=\{p(f)(\eta): f:\gamma\to h\}\subseteq L.
$$

**定理。** 如果 $h\in J_\eta$，存在唯一 $n<\omega$ 使

$$
J_\eta\cap K=s_{n+1}
$$

其中 $s_0=h$，$s_{i+1}=\rho(D_{s_i})$ 是由 $p$ 构造的正则基数列，$D_\xi=\{A\subseteq h:\xi\in p(A)\}$。即使 $\eta$ 允许高于 $L$，也只能取得这列中的一个有限层。对于不一定有 $h\in J_\eta$ 的种子，$J_\eta\cap K$ 仍在 $K$ 中有界。

## 一　小范围同时取代表

设 $\langle F_i:i<\nu\rangle$ 是长度 $\nu<h$ 的非空集合族，每个 $F_i$ 都是一组 $\gamma\to h$ 的函数。存在 $\xi<h$ 和一个从 $V_\xi$ 的子集到 $\bigcup_iF_i$ 的函数，其像与每个 $F_i$ 相交。

事实上，令 $Y=\bigcup_iF_i$，则 $Y$ 的秩小于 $L$。在目标中，$p[Y]$ 由 $Y$ 编号，且与每个 $p(F_i)$ 相交。所用图的秩低于 $b$，因为 $a$ 同时在 $\gamma,h$ 以上留有充足余量。将该结论沿 $p$ 拉回，注意 $p(\nu)=\nu$。这一步不保证有一个选择函数。

记这个函数列为 $(f_x:x\in Z)$，$Z\subseteq V_\xi$。令

$$
c(\alpha)=(f_x(\alpha):x\in Z)\qquad(\alpha<\gamma).
$$

所有剖面都在 $V_h$，因为 $Z$ 在 $h$ 下按秩有界，且 $h$ 封闭。给每个剖面标上其秩 $\rho<h$ 和同秩剖面中首次出现的序号，该序号小于 $h$，否则 $V_{\rho+1}$ 的一个子集能映满 $h$。用序数配对得到一个 $\gamma\to h$ 的函数 $g$，每个 $f_x$ 都能写成 $u_x\circ g$，其中 $u_x:h\to h$ 在没有相应剖面时填零。

## 二　排除共尾读取

先假定 $h\in J_\eta$。假设 $J_\eta\cap K$ 共尾，令

$$
F_i=\{f:\gamma\to h:s_i\le p(f)(\eta)<K\}\qquad(i<\omega).
$$

它们均非空。即使使用外图 $p$ 来定义，整个族的秩仍在 $a$ 以内。另加一项，强求某个代表给出 $h$。

按第一节取得 $g$。令 $z=p(g)(\eta)<L$。则每个入选的值都具有形式 $p(u_x)(z)$。所以

$$
B_z=\{p(f)(z):f:h\to V_h\}
$$

含有 $h$，且 $B_z\cap K$ 共尾。此处允许 $z\ge K$。

$B_z$ 包含 $V_{h+1}$ 的每个元素，且对在 $V_L$ 中有限参数的唯一可定义运算封闭。因而 $B_z\cap K$ 是初段，沿用第 25 篇的层隔离与函数商读数论证。故 $\rho(D_z)\in B_z$，由层隔离 $D_z\in B_z$。写 $D_z=p(w)(z)$ 且 $h=p(v)(z)$，$v:h\to h$。按

$$
\alpha\in A\iff A\cap\min(\alpha,v(\alpha))\notin w(\alpha)
$$

递归，搬运至 $z$ 即矛盾。

若无 $h\in J_\eta$，就把种子改为有序对 $(\eta,h)$，其原像域取 $\gamma\times h$。第一节直接用该积的字典序即可。现在可以读 $h$ 并读出原先所有值，刚才的证明仍适用。

## 三　恰好到达某个有限层

若 $h\in J_\eta$，令 $n$ 为满足 $s_n\in J_\eta$ 的最大整数。它存在且有限。若 $\beta\in J_\eta$，将任意 $h\to h$ 的函数与一个给出 $\beta$ 的代表复合，可见 $B_\beta\cap L\subseteq J_\eta$，因为给出序数的代表可在非序数处改为零。于是

$$
s_{n+1}=B_{s_n}\cap K\subseteq J_\eta\cap K .
$$

若右端还有不小于 $s_{n+1}$ 的 $\beta$，则 $B_\beta\cap K$ 包含 $s_{n+1}$ 这个元素，与 $n$ 的最大性矛盾。

即使在高处容许把有限个序数打包，也无法在一张序数种子给出的函数商中同时读出全部 $s_n$。把种子域改成 $h^\omega$ 后，剖面集合没有给定良序，第一节的压缩步骤不能再用。
