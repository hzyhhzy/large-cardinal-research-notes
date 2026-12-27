# 40　旧塔已经含有完整的测度序列

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

在 ZF 中取[第 38 篇第一节](38-tower-point.zh-CN.md)的吸收塔 $B$，高度 $L$，用 $K^\xi_i$、$d_\xi$、$S_\xi$ 和 $A$ 表示各图、临界点、分层端点和共同端点。不要求有共同测度，不要求 $A$ 平稳，也不要求对别的输入给出回应。以下两点常用。

* 每层的导出测度 $U_\xi=\{X\subseteq d_\xi:d_\xi\in K^\xi_t(X)\}$ 不依赖 $t$。这是[同行吸收](38-tower-point.zh-CN.md)的直接推论。
* 对 $\xi<\eta$，有 $d_\eta\in S_\xi$，且 $S_\eta\subseteq S_\xi$。因为每个 $K^\eta_t$ 在带前面整段塔的语言下初等，固定 $\xi$，可将 $d_\eta\in S_\xi$ 搬到 $K^\eta_t(d_\eta)\in S_\xi$。

## 一　还原前一层

对 $\alpha\in S_\xi$ 记

$$
F_\xi(\alpha)=K^\xi_\alpha(U_\xi).
$$

这是 $\alpha$ 上的正规测度。其他位置暂以空集填充。若 $D$ 是 $\gamma$ 上的正规测度，定义

$$
\Sigma_D F_\xi=\{X\subseteq\gamma:
   \{\rho<\gamma:X\cap\rho\in F_\xi(\rho)\}\in D\}.
$$

只读 $F_\xi$ 在 $\gamma$ 以下的值。若 $S_\xi\cap\gamma\in D$，则这是 $\gamma$ 上的正规测度。超滤判断在各 $\rho$ 处先作，再沿 $D$ 取值。非主性由各处忽略有界集得到。对角交封闭性先沿 $D$ 取对角交，在每个余下的 $\rho$ 处再对前 $\rho$ 项取对角交即可。

**定理。** 若 $\xi<\eta$，则

$$
F_\xi(d_\eta)=\Sigma_{U_\eta}F_\xi,\qquad
F_\xi(\lambda)=\Sigma_{F_\eta(\lambda)} F_\xi\quad(\lambda\in S_\eta). \tag{1}
$$

相应地 $S_\xi\cap d_\eta\in U_\eta$，$S_\xi\cap\lambda\in F_\eta(\lambda)$。

证明。取 $j=K^\eta_t$。前面各层及导出测度的计算都可在前层谓词中表示，$j$ 固定 $\xi$。对 $X\subseteq d_\eta$，

$$
\begin{aligned}
X\in\Sigma_{U_\eta}F_\xi
&\iff d_\eta\in j(\{\rho<d_\eta:X\cap\rho\in F_\xi(\rho)\})\\
&\iff j(X)\cap d_\eta\in F_\xi(d_\eta)\\
&\iff X\in F_\xi(d_\eta).
\end{aligned}
$$

对 $S_\xi$ 本身用 $d_\eta\in S_\xi$ 就得测度一。再沿 $K^\eta_\lambda$ 搬运以上两个有界结论，即得 $\lambda$ 处的结论。$\square$

每次还原都严格改变了测度。事实上，对任意 $\gamma$ 上测度 $D$ 和任何一列 $F(\rho)$，递归取

$$
\rho\in X\quad\Longleftrightarrow\quad X\cap\rho\notin F(\rho).
$$

便有 $X\in D$ 当且仅当 $X\notin\Sigma_D F$。故对 $\lambda\in A$，**同一高度 $\lambda$ 上有 $\lambda$ 个不同的正规测度** $F_\xi(\lambda)$。每个后来者都能按式 (1) 还原全部较早者。没有调用带选择的超幂理论，也不把任意无选择超幂直接视为良基。

## 二　支持能向前延伸多远

设 $A$ 在 $L$ 中无界。对每个 $\xi<L$，有唯一的序数 $t(\xi)$，使对**每个** $\lambda\in A$ 且 $\lambda>\xi$ 都有

$$
\xi\le t(\xi)<\lambda,\qquad
S_\eta\cap\lambda\in F_\xi(\lambda)\ \longleftrightarrow\
\eta<t(\xi)\qquad(\eta<\lambda). \tag{2}
$$

证明。先取 $\nu=\min(A\setminus(\xi+1))$。若 $F_\xi(\nu)$ 包含每个 $S_\eta\cap\nu$（$\eta<\nu$），对角交给出 $A\cap\nu$ 属于该测度，与 $\nu$ 是首个严格超过 $\xi$ 的共同端点矛盾。故有最早失败的 $\eta<\nu$，记为 $t(\xi)$。由 (1) 知 $t(\xi)\ge\xi$。

对任意 $\eta<\nu$，令 $\zeta=\max(\eta,\xi)+1<\nu$。判断

$$
S_\eta\cap z\in F_\xi(z),\qquad z\in S_\xi
$$

只读第 $\zeta$ 层以前的记录。分别沿 $K^\zeta_\nu$ 和 $K^\zeta_\lambda$，其在 $\nu,\lambda$ 处的真值都等于在 $d_\zeta$ 处的真值。因此最早失败处相同。由端点集递减得 (2)。$\square$

若只给一个 $\lambda\in A$，同一证明仍给出所有 $\xi<\lambda$ 的结论。还可将 (2) 的某个具体判断提前到 $d_\zeta$，其中 $\zeta=\max(\eta,\xi)+1$。例如 $t(\xi)>\xi$ 等价于

$$
S_\xi\cap d_{\xi+1}\in K^\xi_{d_{\xi+1}}(U_\xi).
$$

所以[两行一处检验](../extensions/21-crossed-point.zh-CN.md)在完整塔内的位置很明确。若要检验第 $\xi$ 层自己的端点能否在同行测度下成立，只要看后一层的临界点。

## 三　共同测度在整列之上

若 $W$ 是 $L$ 上正规测度且 $A\in W$，置 $D_\xi=\Sigma_W F_\xi$。有

$$
D_\xi=\Sigma_{D_\eta} F_\xi\quad(\xi<\eta<L),
\qquad
S_\eta\in D_\xi\ \longleftrightarrow\ \eta<t(\xi).
$$

第一式把右边的定义展开两次，对 $W$ 几乎所有的 $\lambda\in A$ 用 (1)。第二式逐点使用 (2)。每个 $D_\xi$ 均与 $W$ 不同。于是得到了 $L$ 层以及一个同时还原全部各层的顶测度。

[第 39 篇](39-no-early-support.zh-CN.md)排除的是某个过早给出的测度在同一处通过所有后层的检验。这里每层自己的测度已经内含，不必再加公理。新的问题是 $t(\xi)$ 是否能严格超过 $\xi$，以及给定一座塔后，是否还能用别的机制在同一高度产生覆盖这整列的共同测度。
