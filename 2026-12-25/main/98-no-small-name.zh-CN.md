# 98　普通 Berkeley 已排除用一个序数和任意低秩参数给全部子集编号

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

本篇把[第 96 篇](96-escaping-graphs.zh-CN.md)第五节的结论推广到普通 Berkeley。**不假定正则、club 版本或 $V_\lambda$ 存在，也不要求幂集公理。** 加入 $L$ 中的幂集当然不影响结论。

工作于 $T^-$，即 ZF 除去幂集、保留完整收集。设 $\lambda$ 是 Berkeley，$X$ 是任一集合，满足每个 $x\in X$ 的秩都小于 $\lambda$。可把 $X$ 取作低秩参数的任意一批，无须 $X$ 本身秩小于 $\lambda$。

**定理。** 对任意序数 $\tau$ 和任意表

$$
A\subseteq \tau\times X\times\lambda,\qquad
A_{\zeta,x}=\{\xi<\lambda:(\zeta,x,\xi)\in A\},
$$

都存在一个 $\lambda$ 的子集不等于任何 $A_{\zeta,x}$。特别地，若 $V_\lambda$ 存在，可以取 $X=V_\lambda$。若 $\mathcal P(\lambda)$ 存在，可以取 $X=\bigcup_{\xi<\lambda}\mathcal P(\xi)$。这里只需对每一行给出所有低秩参数的取值，没有要求选代表。

反设存在覆盖表。于是 $\mathcal P(\lambda)$ 是集合，这由替代得到。下面一切函数集合都只涉及 $\lambda$ 上的有限元序数函数、可数序列及其子集，图本身可编码成 $\lambda$ 的子集。超滤仅按需要收集。允许 $\tau$ 高过 $\lambda$。

## 一　乘积与临界点记录

按[第 92 篇](92-bounded-witnesses.zh-CN.md)，在 $\lambda$ 下任意高处有 $B(b)$，即 $b$ 是不可数正则基数，且秩低于 $b$ 的任何集合都不能共尾映到 $b$。递归定义

$$
P_i=\prod_{\xi<i}\theta_\xi,\qquad
\theta_i=\Theta(P_i)\qquad(i<\lambda).
$$

这里 $\Theta$ 是最小不能由该集合的子集满射的序数。若 $B(b)$，则 $\theta_i<b$ 对每个 $i<b$ 成立。证明见[第 94 篇第六节](94-ordinal-tests.zh-CN.md)。归纳时 $P_i$ 及其子集上的预良序均有同一低于 $b$ 的秩界。若长度无界至 $b$，则对各长度收集预良序，按取长度便会由一个低秩集映满 $b$。所以表在 $\lambda$ 以下都有定义且值小于 $\lambda$。

对 $i<\lambda$ 上的超滤 $D$，记 $R_i(D)=\operatorname{otp}(P_i/D)$，只在商良序时使用。称极限 $a<\lambda$ 合格，若 $\theta_i<a$ 对所有 $i<a$ 成立。每个 $B$ 高度合格。

按合格 $a$ 递归定义一张偏函数表 $m_a$。令 $Q_a$ 为所有非恒等严格增图 $t:a\to a$ 中满足下列条件的图。对每个合格 $k<a$ 和 $F:\omega\to\theta_k$，必须有

$$
t(k)=k,\qquad t\circ F=F,\qquad m_k(F)\text{ 有定义}
\quad\Longrightarrow\quad t(m_k(F))=m_k(F).
$$

给 $F:\omega\to\theta_a$，在 $Q_a$ 中仅保留下列图：

$$
T_a(F)=\{t\in Q_a:\forall D\
 [R_a(D)\in\operatorname{ran}F\implies\operatorname{Fix}_a(t)\in D]\}.
$$

量词只涉及序型有定义的超滤，$\operatorname{Fix}_a(t)=\{i<a:t(i)=i\}$。若 $T_a(F)$ 非空，令 $m_a(F)$ 为其中最小临界点。否则留空。所有图集、记录、对应的不动点集等均为集合，由分离、替代和递归得到。与第 94 篇不同，这里不要求事先证明每个 $m_a(F)$ 有定义。

## 二　预先收集两种超滤

令 $X_\rho=\{x\in X:\operatorname{rank}(x)<\rho\}$。对以下每个可行问题收集至少一份带标签的超滤见证，不要求唯一。$a<\lambda$ 合格，$\gamma<\theta_a$。

1. 给定 $S\subseteq a$，找 $R_a(D)=\gamma$ 且 $S\notin D$ 的超滤。
2. 给定 $\zeta<\tau$、$\rho<a$、$\beta<\lambda$，找 $R_a(D)=\gamma$ 且满足下列模式的超滤：

   $$
   \forall x\in X_\rho\quad
   A_{\zeta,x}\cap a\in D\ \longleftrightarrow\
   \beta\in A_{\zeta,x}.
   \tag{1}
   $$

输入都是集合。用收集和分离取得两份记录，只留真实见证。这里的关键是第二种记录。以后从一张新图得到的超滤本身可能不在任何旧记录中，但它的模式和秩若已指定，就一定存在可以取像的替身。

## 三　有限记录和可数多个序数轨迹

在一个传递集 $M$ 中放入 $\lambda,\tau,X,A$ 和全部上述表，要求自图固定这些参数。也放入 $\mathcal P(\lambda)$、$\lambda^\lambda$、合格点集、各个 $\mathcal P(i)$、各乘积、限制运算与比较集运算等。将这些集合整体作为一组有限参数 $b$ 固定。凡用到函数、取值与限制关系都可显式放入同一组。给定一个 $\lambda\to\lambda$ 的图 $r$ 和一个 $\zeta<\tau$，记录

$$
H(r,\zeta)\quad\Longleftrightarrow\quad
\text{有初等 }w:M\to M\text{ 固定 }b,\zeta
\text{ 且 }w\restriction\lambda=r .
$$

$H$ 为集合，无须把全体 $w$ 装成集合。

固定 $\omega\times\lambda$ 到 $\lambda$ 的可定义单射，例如按最大坐标再按字典序排列的序号。可用它把每个 $\lambda$ 子集视作一列子集。两列若各自删去有限个前项后相等，便视为等价。令 $b_0(Y)$ 为最小的 $\zeta$ 使某个 $A_{\zeta,x}$ 与 $Y$ 等价。因为表假定覆盖，此函数在全部 $\mathcal P(\lambda)$ 上有定义，且在等价类上常值。

再取更大的传递集，用 Berkeley 取得一个初等自图 $v$，固定 $M,b,H,b_0$、编解码表及以下所需的操作。对任何有限元组 $d$ 均可用传递 $y\ni d$ 外加 $y,\{y,d\}$ 的方式保证固定，详见第 92 篇。所需操作包括在 $\lambda^\lambda$ 上的取不动点集、在 $(\lambda^\lambda)^\omega$ 上的逐项求值、取尾列及从一列函数取不动点集序列的编码。它们的自变量范围均由 $\mathcal P(\lambda)$ 构成集合。若 $\lambda$ 奇异，额外固定一条长度为 $\operatorname{cf}(\lambda)$ 的共尾列，并取临界点严格高于其长度。

令 $r_0=v\restriction\lambda$，$r_{n+1}=v(r_n)$。因所有 $\lambda\to\lambda$ 的图都在域内，$r_n$ 和整个序列均可取像，且 $v$ 把它送到自身尾列。各 $r_n$ 的临界点均低于某个共同的 $\nu<\lambda$。正则时这由正则性得出。奇异时共尾列的各项固定，选一项严格超过 $r_0$ 的临界点即可。

每个 $i<\lambda$ 从某项起被所有 $r_n$ 固定。否则被无穷多项移动的最小序数不因去掉首项而改变，故被 $v$ 固定，因而被 $r_0$ 固定。逐次取像知它被每项固定，矛盾。可将从函数列读出这个最小序数的运算也事先放入外层参数。

令 $Y$ 编码序列 $\langle\operatorname{Fix}_\lambda(r_n):n<\omega\rangle$，则 $v(Y)$ 编码它的尾列。因此对 $\zeta=b_0(Y)$，有

$$
v(\zeta)=b_0(v(Y))=\zeta.
$$

由 $v\restriction M$ 见证 $H(r_0,\zeta)$。沿 $v$ 搬运给出每个 $H(r_n,\zeta)$。这里没有假定 $v$ 能作用于自己在 $M$ 上的限制。

取一个 $x$ 使 $A_{\zeta,x}$ 编码的列与 $Y$ 等价。为简化记号，以下直接将 $A$ 的各自然数行视作额外截面，在第二节和 $M$ 的各张表中都预先允许这种解码。即对每个 $j$ 将

$$
A^j_{\zeta,x}=\{\alpha<\lambda:\langle j,\alpha\rangle\in A_{\zeta,x}\}
$$

也纳入 (1) 的问题，$\zeta$ 外多一个自然数标签。

## 四　第二张高图和一项晚期轨迹

取 $\rho<\lambda$ 使 $x\in X_\rho$。用 Berkeley 和第 92 篇取另一张初等自图 $p$，固定 $b,\zeta$ 和整列 $\langle r_n:n<\omega\rangle$，使

$$
\nu,\rho<h=\operatorname{crit}(p)<L=p(h)<\lambda,\qquad B(h).
$$

把合格点表也固定，故 $h,L$ 均合格，$\theta_h<L$。可把 $X$ 的秩函数以及所有 $X_\rho$ 的表一起命名，以保证 $p$ 逐个固定 $X_\rho$ 中的元素。事实上 $p(X_\rho)=X_\rho$ 且秩函数一致，按秩归纳即可。各个 $r_n$ 都被 $p$ 固定。

取足够大的 $n$ 使 $r=r_n$ 固定 $h$，且某个自然数行号 $j$ 实现

$$
A^j_{\zeta,x}=\operatorname{Fix}_\lambda(r).
$$

于是 $r(L)=L$。由 $H(r,\zeta)$ 取 $w:M\to M$ 见证，特别地 $w(\rho)=r(\rho)<h$ 且 $x\in X_{r(\rho)}$。注意这里不要求 $w(x)=x$。

给定 $\beta<L$，置

$$
D_\beta=\{U\subseteq h:\beta\in p(U)\},\qquad
g(\beta)=R_h(D_\beta).
$$

该超滤的商由 $[f]\mapsto p(f)(\beta)$ 保序嵌入 $\theta_\beta$，所以 $g(\beta)$ 有定义且小于 $\theta_h$。

**关键断言。** 如果 $r(\beta)=\beta$，则 $r(g(\beta))=g(\beta)$。

因为对每个 $y\in X_\rho$ 都有

$$
p(A^j_{\zeta,y}\cap h)=A^j_{\zeta,y}\cap L,
$$

故 $D_\beta$ 正好满足 (1) 的第 $j$ 行版本。对于 $a=h,\gamma=g(\beta)$ 的这个问题，取一份已收集的替身 $D$。令 $E=w(D)$。它也是真实见证，但 $\gamma$ 改为 $r(\gamma)$，$\rho$ 改为 $r(\rho)$，而 $h,\zeta,j,\beta$ 均不变。代入 $x\in X_{r(\rho)}$，由 $\beta\in A^j_{\zeta,x}$ 得

$$
\operatorname{Fix}_h(r)=A^j_{\zeta,x}\cap h\in E.
$$

故 $E=D$。事实上对每个 $U\subseteq h$，$U$ 与 $w(U)$ 在 $r$ 的不动点上一致，于是

$$
U\in D\ \Longleftrightarrow\ w(U)\in E\
\Longleftrightarrow\ U\in E.
$$

这便证明 $r(\gamma)=R_h(E)=R_h(D)=\gamma$，如所需。

## 五　最小临界点矛盾

递归取

$$
\beta_0=h,\qquad \beta_{n+1}=g(\beta_n),\qquad F(n)=\beta_{n+1}.
$$

各项均低于 $L$。第四节给出 $r$ 固定所有项。现在证明 $m_h(F)$ 已定义。

首先 $r\restriction h$ 属于 $Q_h$，因为 $w$ 保持最小临界点表，并且对每条逐项固定的序数列保持该列本身。$r$ 的临界点小于 $\nu<h$。若它不属于 $T_h(F)$，取 $S=\operatorname{Fix}_h(r)$ 和对应的 $\gamma=F(i)$，由第二节第一种记录取得超滤 $D$，满足 $R_h(D)=\gamma$ 及 $S\notin D$。

其像 $E=w(D)$ 的实际序型仍是 $\gamma$。由[乘积移动引理](93-product-rank.zh-CN.md)，$E=D$。该引理只用 $w$ 保持各乘积表与比较集、限制和取值。它适用于任意含这些记录的传递集，见[第 127 篇第一节](../extensions/127-one-closed-height.zh-CN.md)。最后按序数递归取 $U\subseteq h$ 满足

$$
i\in U\ \Longleftrightarrow\ i\notin w(U\cap i).
$$

于是 $U,w(U)$ 在 $h\setminus S$ 上相反，违反 $w(D)=D$ 且 $S\notin D$。所以 $r\restriction h\in T_h(F)$。

取 $t\in T_h(F)$ 临界点为 $c=m_h(F)$。沿 $p$ 搬运得到 $u=p(t)\in Q_L$，其临界点仍为 $c$。对所有 $n$，

$$
R_h(D_{\beta_n})=F(n),\qquad
\operatorname{Fix}_h(t)\in D_{\beta_n}.
$$

所以 $u$ 固定所有 $\beta_n$。特别是它固定 $h$ 及 $F$ 的每一项。由 $Q_L$ 定义，$u$ 必须固定 $m_h(F)=c$，与临界点矛盾。证毕。

## 六　范围

关键不在于表长太短。任意集合序数长度都不够。即便把每个候选的未固定参数从一个低秩对象换成某个任意固定的集合 $X$ 中的一员，结论也不变，只要每一员的秩低于 $\lambda$。证明第二节的替身只按输入逐批收集，第四节并没有把实际所有超滤当成集合使用。

定理没有排除 $\mathcal P(\lambda)$ 本身存在，也没有证明一般的 Berkeley 与 $T^-$ 矛盾。在[第 95 篇的条件模型](95-ordinal-powers.zh-CN.md)中，$\mathcal P(\lambda)$ 存在，因而得到该集合无法以上述参数族覆盖的实质限制。
