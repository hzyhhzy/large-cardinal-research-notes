# 用小块内的成员数判定更高集合族

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [143](143-all-small-rank-parameters.md)，$\mathscr A=\{x\in V_\gamma^M:I_0(x)=B(x)\}$。下文在 $M$ 中工作，取 $\xi<\gamma$ 和

$$
                             T\subseteq[\xi]^{\le\lambda}.
$$

则下列条件等价。

$$
 \begin{array}{rl}
    \mathrm{(a)}& T\in\mathscr A,\\
    \mathrm{(b)}& J(T)=U(T),\\
    \mathrm{(c)}& (\forall c\in[\xi]^{\le\lambda})\
                          |T\cap\mathcal P(c)|\le\lambda,\\
    \mathrm{(d)}& (\forall c\in[\xi]^{\le\lambda})\
                          |\{t\cap c:t\in T\}|\le\lambda .
 \end{array}                                                       \tag{1}
$$

特别 (c) 只问已整个落进小块的成员，(d) 却控制任意交出的截面。没有假定 $T$ 本身可良序。

## 1. 从像相同到所有截面小

若 (a)，给 $c$ 取单射 $c\to\lambda$，将 $t\cap c$ 映成 $\lambda$ 子集，因此给出 $T\to X$。由 143 式 (3) 或第 3 节的单值结论，它的像大小至多 $\lambda$，即 (d)。

若 (b)，对任意 $f:T\to X$，因 $J(f)=E(U(f))$，$E$ 在 $U(T)$ 的成员上逐点固定。具体地 $U(\xi)=J(\xi)<\beta$，$U(T)$ 成员都是该序数的子集。$E$ 也固定 $U(X)$ 中的每个成员，故 $J(f)=U(f)$，其值域满足 [142](142-small-base-classification.md)，仍给 (d)。而 (d) 显然给 (c)。

## 2. 从块内的小性回到像相同

对 (a) 用 $\mathcal L_0$，对 (b) 用 $\mathcal A_0$，统一记两种比较为

$$
  b:M\longrightarrow W,\qquad q:W\longrightarrow W',
$$

其中 $(b,q,W,W')=(B,q_0,\mathcal L_0,P)$ 或 $(U,E,\mathcal A_0,M)$。令 $\rho=b(\lambda)$，分别是 $\lambda_*$ 或 $\lambda$。$q$ 的临界点都是 $\beta$，且 $b(\xi)<\beta$。因此 $q$ 逐点固定 $b(T)$ 的所有成员，先有 $b(T)\subseteq qb(T)$。

给 $y\in qb(T)$，它在 $W'$ 中是 $b(\xi)$ 的大小至多 $\rho$ 的子集。两种情形下 $|\rho|^M=\lambda$。由 [64 §2](64-intersection-cover.md)、[109 §3](109-external-normal-factor.md) 的覆盖，取 $c\in W$ 使

$$
               y\subseteq c\subseteq b(\xi),\qquad
                       |c|^W\le\rho .
$$

由于 $q$ 固定 $b(\xi)$ 及其中每个序数，$q(c)=c$。在 $W$ 中用 (c) 的 $b$ 像，得 $D=b(T)\cap\mathcal P^W(c)$ 大小至多 $\rho$。用短枚举有 $q(D)=q[D]=D$。而

$$
                   y\in qb(T)\cap\mathcal P^{W'}(c)=q(D),
$$

故 $y\in b(T)$。这证明反包含。

## 3. 对所有函数的统一约束

若 (c) 成立，则

$$
        f:T\to[X]^{\le\lambda}\quad\Longrightarrow\quad
                                  \left|\bigcup f[T]\right|\le\lambda
$$

由 143 立即得到。于是不能有 $M$ 中的函数

$$
        x\in X\ \longmapsto\ a_x\in[\xi]^{\le\lambda}
$$

使每个大小至多 $\lambda$ 的 $c\subseteq\xi$ 仅包含至多 $\lambda$ 个输入的完整 $a_x$。否则令 $T$ 为值域，由假设得 (c)。给每个值取其整个逆像作 $f$ 的值，结论矛盾。

若只要求 $T\subseteq\mathcal P(\xi)$，不再要求每个成员小，仍有 (a) 或 (b) 推出 (d)。第 2 节的反向会在寻找覆盖整个 $y$ 的小块时失效。
