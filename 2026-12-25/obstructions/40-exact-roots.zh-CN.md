# 40　频繁迹的精确反向分解

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

沿用[第 39 篇](39-first-frequency.zh-CN.md)，固定 $Y,\delta,b,H$。这里的点乘是[第 38 篇](38-history-of-traces.zh-CN.md)的应用运算，普通复合另记 $\circ$。计算只用 ZF。以下结论不等于已证明 rank Berkeley 矛盾。

## 一　一个确定的变换

对 $T\in H$，置

$$
S_T=T\cdot T,\qquad F(T)=S_T\cdot T,\qquad a(T)=T(b).
$$

$S_T$ 在 $V_Y$ 上的临界点为 $a(T)$，$F(T)$ 在 $V_Y$ 上的临界点为 $b$。若在一个位置 $\beta$ 取合格图 $t$ 实现 $T$，令 $s=t\cdot t$，则 $s$ 在 $V_Y$ 上的限制为 $S_T$，且 $s(T)=F(T)$。后一式用 $s(Y)=Y$，将 $T$ 的图按 $Y$ 以下的截段取并。$s\cdot t$ 在同一位置合格，所以

$$
T\in H\implies F(T)\in H,\qquad
a(F(T))=T(a(T))>a(T).\tag{1}
$$

实际上 $T$ 的每个实现位置都是 $F(T)$ 的实现位置。由同样的应用等式，$F(T)$ 把 $b$ 的第一次像改成 $T$ 的第二次像，第三次及以后依次前移。精确地，

$$
F(T)^n(b)=T^{n+1}(b)\qquad(1\le n<\omega).
$$

## 二　稳定迹有正规测度多的根

称 $T$ 在此处稳定，若有一次实现 $t$ 使得 $s(H)=H$。第 39 篇第二节给出这种 $T$，并可同时要求 $s$ 固定任意预先给定的有限多个 $I$ 以下序数。只在给定的一次实现上取

$$
a=a(T),\qquad
D=\{X\subseteq b:b\in t(X)\},\qquad
E=\{X\subseteq a:a\in s(X)\}=t(D).
$$

这里 $E$ 是 $a$ 上的正规测度。等式由 $s\restriction V_Y=t(t\restriction V_Y)$ 和 $b,a<\delta\le Y$ 得到，$D$ 与 $E$ 都可以在 $Y$ 以下足够秩余量中定义。

写

$$
P_T=\{u<a:\exists U\in H\ (U(b)=u,\ F(U)=T)\}.
$$

那么

$$
\boxed{P_T\in E.}\tag{2}
$$

事实上 $s(P_T)$ 的定义中，目标图为 $s(T)=F(T)$，候选集为 $s(H)=H$。于是 $T$ 自己就见证 $a\in s(P_T)$。

还能给见证 $U$ 附加更强的条件。若 $A$ 是 $s$ 固定的 $H$ 的子集且 $T\in A$，在 (2) 内可以要求 $U\in A$。特别地 $T$ 在 $b$ 处导出的测度 $D$ 的秩小于 $a$，故可要求 $U$ 在 $b$ 处导出同一个 $D$。还可令

$$
U\circ U\restriction V_u=T\restriction V_u.
$$

这里指普通复合限制在 $V_u$。实际上 $F(U)\circ S_U=S_U\circ U=U\circ U$，而 $S_U$ 逐点固定 $V_u$。因而对任何 $X\subseteq V_b$，有 $U(U(X))=T(X)$ 和 $U(X)=T(X)\cap V_u$。第二式用 $U(b)=u$ 及 $U(X)\cap V_b=X$。

## 三　树秩达到允许的最大值

在 $H$ 上令 $U\prec T$ 当且仅当 $F(U)=T$。由 (1)，该关系良基，定义

$$
r(T)=\sup\{r(U)+1:U\prec T,\ U\in H\}.
$$

归纳有 $r(T)\le a(T)$。若 $T$ 稳定，则

$$
\boxed{r(T)=a(T).}\tag{3}
$$

因为 $s$ 固定整张秩表，故

$$
r(T)<r(F(T))=s(r(T)).
$$

小于 $a(T)$ 的序数均被 $s$ 固定，给出 (3)。这个证明也可换用任意 $s$ 固定且包含 $T$ 的子族上的秩，无须子族对 $F$ 全局封闭，因为 $F(T)=s(T)$ 仍在其中。

还可以递归剪除所有不满足 (3) 的点。置 $B_0=H$，$B_{\alpha+1}$ 留下在 $B_\alpha$ 的限制关系上秩恰为 $a(T)$ 的那些 $T$，极限取交。对上述特定 $s$ 和 $a$，有 $T\in B_\alpha$ 对所有 $\alpha\le a$ 成立。确实每个 $\alpha<a$ 逐点固定，故 $B_\alpha$ 本身固定，前段论证可重复。到了 $a$，$s$ 只保证送 $B_a$ 至 $B_{s(a)}$。不能据此判定 $T\in B_{a+1}$。

## 四　不借助频率时的一个反射

设 $t:V_{\gamma+\omega}\to V_{\gamma+\omega}$ 初等，固定 $\gamma$，临界点 $b<\gamma$，并设 $\gamma$ 为极限序数。记 $a=t(b)$，$s=t\cdot t$，$D,E$ 如上。给定任意 $P\in V_\gamma$，则对于 $D$ 几乎所有 $y<b$，存在一张 $V_\gamma$ 的初等自图 $W$，若 $\xi=\operatorname{crit}W$，则

$$
\xi<y,\qquad W(\xi)=y,\qquad W(y)=b,\qquad P\in\operatorname{ran}(W\circ W).
$$

并可让 $W$ 固定任何预先给定的有限个 $t$ 不动的 $V_\gamma$ 元素。

验证时令 $A\subseteq b$ 为有此见证的 $y$ 全体。由于 $s(t(P))=t(t(P))$，以及 $s(t(b))=t(t(b))$，$t\restriction V_\gamma$ 本身见证 $a\in s(t(A))$。故 $t(A)\in E=t(D)$，即 $A\in D$。对给定的额外参数重复同一项检查即可。若有一列有限层高度 $\gamma+n$ 需要同样的结论，也可分别量化在 $V_{\gamma+n}$ 上的图，取 $W$ 仍固定 $\gamma$。对单个 $t$，取所有 $n<\omega$ 的相应 $D$ 大集之交仍是 $D$ 大的。

这里的限制是，从一张 $V_{\gamma+\omega}$ 上的真图，只能直接得到在每个 $V_{\gamma+n}$ 上的存在性，不能宣称得到同一个 $W$ 同时实现这些限制，也不能断言取得的各 $W$ 均给出同一导出测度。
