# 1　抽去若干标号后，剩下的点仍排成原来的图

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里研究一个组合问题。把集合看作点，成员关系看作有向边，给每个有限点列随意涂上两色之一。能不能挑出一列特殊的点，抽掉任意有界的一批标号后，总能在剩下的点里找到原图的一份副本？要求在一份副本里继续抽掉标号，得到的正是一次抽掉这两批标号后指定的副本。

以下只用 ZF。所有新原则都是待检验的假设。定义里的「封闭高度」见 [00](../main/00-baseline.zh-CN.md)。

## 1.1　副本系统

设 $d\le L$ 是两个封闭高度。点集是 $V_L$，边是 $\in$，颜色为 $c:V_L^{<\omega}\to 2$。下标集是 $d$。允许保留的下标集为

$$
\mathcal T_d=\{S\subseteq d:\exists\beta<d\ [\beta,d)\subseteq S\}.
$$

设 $\pi_S:d\to S$ 为递增枚举。它最终等于恒等。事实上若 $[\beta,d)\subseteq S$，令 $\alpha=\operatorname{otp}(S\cap\beta)$，则 $\pi_S(\alpha+\xi)=\beta+\xi$。取 $\beta$ 以上、$d$ 以下的加法不可分序数，即知从该处起不再变化。

一个副本系统由一列严格递增的封闭高度 $r_i<d$ 和一族点集 $X_S\subseteq V_L$ 组成，$i<d$，$S\in\mathcal T_d$。条件如下。

1. $D=\{i:r_i=i\}$ 在 $d$ 中平稳。$X_d=V_L$，$S\subseteq T$ 时 $X_S\subseteq X_T$。
2. 对任意 $S,T$，两份诱导图有保持边和全部有限点列颜色的同构。它把 $r_{\pi_S(i)}$ 送到 $r_{\pi_T(i)}$，并对每个 $R\in\mathcal T_d$ 把子图 $X_{\pi_S[R]}$ 送到 $X_{\pi_T[R]}$。

可另指定若干公共标记，要求这些点在每份图中都出现且同构保留它们。$d<L$ 时默认把 $d$ 作公共标记。这里没有要求选择同构。因每份图都与良基外延的 $(V_L,\in)$ 同构，两份图间的同构若存在必定唯一。

## 1.2　由图恢复初等性和复合

要取得 $(V_L,\in,Z)$ 上的初等图时，选择一种特定颜色即可。给每个带 $m$ 个自由变元的一阶公式分配一个至少为 $m$ 的不同自然数。对相应长度的点列按前 $m$ 项在全域的公式真值着色。外部存在这个集合结构的满足关系。

把 $d$ 上最终恒等的严格递增自映射组成的幺半群记为 $\operatorname{Inc}_{\rm bd}(d)$。每个成员 $f$ 都是某个 $\pi_S$。记从全图到 $X_S$ 的唯一同构为 $J_f$，把值看作全图的点。公式颜色给出初等性。复合 $J_f\circ J_g$ 由第 2 条恰好映到 $X_{f[g[d]]}$，故由唯一性等于 $J_{f\circ g}$。还有 $J_{\rm id}={\rm id}$ 和 $J_f(r_i)=r_{f(i)}$。

## 1.3　临界点从平稳性自动出现

设 $f$ 首次移动 $i$。对 $i\le\beta<d$，令 $g_\beta$ 固定 $i$ 之前，将 $i+\eta$ 送至 $\beta+\eta$。它最终恒等。取 $x\in V_{r_i}$，有

$$
y_\beta=J_{g_\beta}(x)\in V_{r_\beta}.
$$

某个值 $y$ 必在无界多个位置出现。否则每个值的出现位置有界。对每个 $\rho<d$，所有满足 $y_\beta\in V_\rho$ 的 $\beta$ 也有界，否则取各个值的出现位置上界就会得到从 $V_\rho$ 的子集到 $d$ 的共尾映射。取这些界函数的闭包点与 $D$ 相交，选一个大于 $i$ 的极限交点 $\gamma$。这时 $y_\gamma\in V_\gamma$，却应有 $\gamma<\gamma$，矛盾。

取 $\beta$ 使 $y_\beta=y$，再取更大的同值位置 $\gamma$，超过 $g_\beta$ 和 $f$ 的全部移动位置。于是 $g_\beta g_\gamma=g_\gamma$、$fg_\gamma=g_\gamma$。从而

$$
J_{g_\beta}(y)=y=J_{g_\beta}(x),\qquad J_f(y)=y.
$$

单射性给出 $x=y$，于是 $J_f(x)=x$。又 $J_f(r_i)>r_i$，所求临界点就是 $r_i$。这里既没预设短支持表示，也没对不可良序的对象使用压低引理。

## 1.4　只在下标与全域等高时，可以补齐无界抽法

若 $d=L$，则上面的作用在 $V_L$ 上唯一延长到全部递增自映射，保留临界点规则。给定 $f:L\to L$ 严增和 $x\in V_L$，取 $\gamma<L$ 使 $x\in V_{r_\gamma}$，并写 $\delta=\sup_{\xi<\gamma}(f(\xi)+1)$。令 $\tilde f$ 在 $\gamma$ 前与 $f$ 相同，把 $\gamma+\eta$ 送到 $\delta+\eta$。这是最终恒等的延伸。令 $J_f(x)=J_{\tilde f}(x)$。

任何最终恒等、同样延伸这个前段的 $g$ 都有 $g=q\circ\tilde f$，其中 $q$ 固定 $\delta$ 前的下标，并把 $\delta+\eta$ 送到 $g(\gamma+\eta)$。$J_{\tilde f}(x)\in V_{r_\delta}$，故 $J_q$ 固定它。这样定义与前段长度无关。初等性只需同时处理有限多个参数，复合只需在计算 $g(x)$ 的前段之外，再将 $f$ 的前段延长到覆盖这些下标的像即可。更准确地说，若计算 $J_g(x)$ 用到 $\gamma$，则计算 $J_f$ 时可取任何不小于 $\sup_{\xi<\gamma}(g(\xi)+1)$ 且标高超过 $\operatorname{rank}(J_g(x))$ 的前段长度。唯一性也由同一分解得到。

这里的「只在」表示本引理的适用范围。$d<L$ 时，秩不低于 $d$ 的参数找不到上述 $\gamma$。尤其在任意指定高处测度时，不能额外要求无界改写仍给出高处自图。

## 1.5　两种看似自然的加强都会失败

**精确相交不可能。** 取

$$
S=\{2n:n<\omega\}\cup[\omega,d),\qquad
T=\{2n+1:n<\omega\}\cup[\omega,d).
$$

令 $a=\sup_{n<\omega}r_n$。$r_\omega$ 不可数正则，所以 $r_0\le a<r_\omega$。两张图 $J_{\pi_S},J_{\pi_T}$ 都固定 $a$，因为初等图保持可数序列的上确界，这两个子列都共尾。故 $a\in X_S\cap X_T$。但 $J_{\pi_{S\cap T}}$ 把 $r_0$ 送到 $r_\omega$，遗漏整个 $[r_0,r_\omega)$。所以

$$
X_{S\cap T}\subsetneq X_S\cap X_T.
$$

事实上每个 $x\in V_{r_0}$ 都给出一个差集元素 $(a,x)$。若后者在小副本内，其可定义的第一分量 $a$ 也在内。

**单个缺口不能靠低秩参数生成。** 设 $j=J_{\pi_{d\setminus\{i\}}}$，$\kappa=r_i$，$Y=j[V_L]$。令

$$
U=\{A\subseteq\kappa:\kappa\in j(A)\}.
$$

则 $U\in V_{\kappa+2}$，却不在 $Y\cup V_{\kappa+1}$ 的一阶可定义闭包内。即使使用上述公式颜色所对应的谓词 $Z$ 也一样。

若 $Y$ 中参数和若干 $A\subseteq V_\kappa$ 能唯一定义 $U$，则存在 $w:\kappa\to V_L$ 使 $j(w)(\kappa)=U$。因为每个 $A$ 都可写成 $j(\xi\mapsto A\cap V_\xi)(\kappa)$，其余参数有常值表示。逐点取定义式的唯一解，不唯一时填空集，即得到 $w$。闭合高度保证所需的带谓词替代。

然而对每个 $X\subseteq\kappa$，$j(X)\cap\kappa=X$，这会给出

$$
X\in U\quad\Longleftrightarrow\quad
\{\xi<\kappa:X\cap\xi\in w(\xi)\}\in U.
$$

按序数递归取 $B$ 满足 $\xi\in B\Longleftrightarrow B\cap\xi\notin w(\xi)$，立即矛盾。这个反证只用单次删除。它解释了为什么不应把这些副本当作普通自由生成结构。
