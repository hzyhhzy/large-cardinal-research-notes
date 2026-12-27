# 自下标原则的第二轮反证检验

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

背景为纯 ZF。沿用[第一次检验](diagonal.zh-CN.md)的定义及引理。尚未推出矛盾，也没有证明一致性。第 3 节算出不变闭无界集避开高层的精确界限，第 6、7 节检验临界序列的极限与有限拼接，第 8 至 11 节检验能否让超滤无穷下降。

## 1　设定

$P_0$ 无条件。$P_{\xi+1}(\delta)$ 要求 $\delta$ 不可数正则，且对每个以 $\delta$ 为元素的传递集 $M$ 和每个 $\delta$ 上的闭无界集 $C$，有初等自嵌入 $M\to M$，其临界点 $\mu\in C$ 且满足 $P_\xi(\mu)$。非零极限步取交。

假设 $\kappa$ 不可数正则且 $P_\kappa(\kappa)$。只考虑 $\kappa$ 以下的不可数正则基数，用 $S_\xi$ 表示满足 $P_\xi$ 的集合，$T_\xi=S_\xi\setminus S_{\xi+1}$。让 $R$ 编码整张 $S$ 表。第 1 至 3 节的高秩自嵌入都固定 $\kappa,R$，作用于足够高的极限秩。

先取嵌入 $j$，临界点为 $\gamma<\kappa$。令 $\alpha<\kappa$，满足 $j(\alpha)>\alpha$。最直接的例子是 $\alpha=\gamma$。令

$$
\alpha_n=j^n(\alpha),\qquad \lambda=\sup_{n<\omega}\alpha_n .
$$

这里用复合幂。因为 $\kappa$ 正则，$\lambda<\kappa$。由 $j$ 固定 $\omega$ 有 $j(\lambda)=\lambda$。

根据[第一次检验的命题 3 及其加强](diagonal.zh-CN.md)，可以选取

$$
\lambda<\beta<\kappa,\qquad
\beta\in T_\alpha,\qquad j[\beta]\subseteq\beta,
$$

以及在更高秩上的初等自嵌入 $k$，使

$$
\operatorname{crit}(k)=\beta,\qquad k(j)=j,\qquad
k(\beta)>\sup_{n<\omega}j^n(\beta).
$$

选 $\beta$ 时把 $j$ 列为参数，并让临界点落在 $j$ 的闭合点集里。再用同一个 $\beta$ 的像无界这一性质选 $k$。从 $k(j)=j$ 可知 $j[k(\beta)]\subseteq k(\beta)$，实际上仅需 $k(\beta)>\beta$ 就能归纳得出每个 $j^n(\beta)<k(\beta)$。

对 $X\subseteq\beta$ 定义

$$
F(X)=j(X)\cap\beta .
$$

它把闭无界集送到闭无界集，因为 $j[X]$ 对无界的 $X$ 仍在 $\beta$ 中无界。它保持包含关系和已给定的可数交、可数并，且 $F^n(X)=j^n(X)\cap\beta$。

## 2　每次搬动后能准确读出最高层

**引理。** 任给 $\beta$ 上的闭无界集 $C$，每个 $n<\omega$ 都有

$$
F^n(C)\cap T_{\alpha_n}\text{ 在 }\beta\text{ 内无界}.
$$

证明。$\beta$ 是 $k(C)$ 的极限点，故 $\beta\in k(C)$。对这个事实施行 $j^n$，得到

$$
j^n(\beta)\in j^n(k(C))\cap k(\beta)=k(F^n(C)).
$$

又 $j^n(\beta)\in T_{\alpha_n}$，且 $k$ 固定 $\alpha_n<\beta$ 和整张表。对每个 $\zeta<\beta$，上述点均大于 $k(\zeta)=\zeta$。以 $\zeta$ 为参数单独拉回交点的存在性，得到所需的无界性。$\square$

若 $\xi<\eta$ 且 $\rho\in T_\eta$，那么 $T_\xi\cap\rho$ 在 $\rho$ 内平稳。事实上 $P_{\xi+1}(\rho)$ 使 $S_\xi\cap\rho$ 平稳。对任给闭无界集 $B\subseteq\rho$，取 $S_\xi\cap\operatorname{acc}(B)$ 的最小元 $\nu$。若 $\nu\in S_{\xi+1}$，则 $S_\xi\cap\nu$ 平稳，必再次碰到 $\operatorname{acc}(B)\cap\nu$，与最小性矛盾。

将引理用于 $\operatorname{acc}(C)$，并注意 $F^n(\operatorname{acc}(C))=\operatorname{acc}(F^n(C))$，可知每个 $\xi<\alpha_n$ 也都在 $F^n(C)$ 中无界地出现。

另一方面，$\beta\notin S_{\alpha+1}$，故 $S_{\alpha+1}\cap\beta$ 非平稳。这是因为 $S_{\alpha+1}\cap\beta$ 若平稳，则在它与任一给定闭无界集的极限点的交中找一个点，在该点使用 $P_{\alpha+1}$，就会得到 $P_{\alpha+1}(\beta)$。因此可以选取单个闭无界集 $C$ 使

$$
C\cap S_{\alpha+1}=\varnothing .
$$

对这个 $C$ 有 $F^n(C)\cap S_{\alpha_n+1}=\varnothing$。合起来得到精确等式

$$
\{\xi<\beta:F^n(C)\cap T_\xi\ne\varnothing\}=[0,\alpha_n].
$$

这些交均无界，无需断言它们在 $\beta$ 中平稳。尤其 $n>0$ 时，$T_{\alpha_n}\cap\beta$ 本来就是非平稳集。

## 3　不变闭无界集能避开哪一层

**定理。** 对任意 $\xi<\beta$，以下两条等价。

1. 存在 $\beta$ 上的闭无界集 $E$，使 $F(E)=E$ 且 $E\cap S_\xi=\varnothing$。
2. $\xi\ge\lambda$。

必要性直接来自第 2 节。若 $E$ 不变，则对每个 $n$，$E=F^n(E)$ 都遇到 $T_{\alpha_n}$，从而对每个 $\xi<\lambda$ 都无界地遇到 $T_\xi$。

为证充分性，取第 2 节避开 $S_{\alpha+1}$ 的那个 $C$。令

$$
D=\bigcap_{n<\omega}F^n(C),\qquad
D_m=F^m(D)=\bigcap_{n\ge m}F^n(C).
$$

每个 $D_m$ 都是闭无界集。整个序列已经给定，可以从任意起点反复对各个集合取下一点，再取共同上界，迭代 $\omega$ 步取上确界。正则性保证所得点低于 $\beta$，不需要可数选择。$D_m\subseteq D_{m+1}$，且由于 $D\subseteq C$，上一节的等式也适用于 $D_m$，最高层恰好是 $\alpha_m$。

取 $U=\bigcup_{m<\omega}D_m$，令 $E$ 是 $U$ 在 $\beta$ 内的闭包。因为 $F(U)=\bigcup_m D_{m+1}=U$，而且取闭包与限制到 $\beta$ 交换，所以 $F(E)=E$。

每个 $D_m$ 都避开 $S_\lambda$。闭包不会新增不可数正则点，理由如下。若不可数正则 $\rho<\beta$ 是 $U$ 的极限点，则必有一个 $D_m\cap\rho$ 无界，否则各个上确界组成的可数序列在 $\rho$ 内有界。由闭性 $\rho\in D_m$。故 $E\cap S_\lambda=\varnothing$。这就证明了充分性。$\square$

这里 $F(E)=E$ 指 $j(E)\cap\beta=E$。由于 $j(\beta)>\beta$，它不能替换成 $j(E)=E$。

证明给出的 $E$ 同时满足

$$
\{\xi<\beta:E\cap T_\xi\ne\varnothing\}=[0,\lambda).
$$

因此，即使只要求 $j(E)\cap\beta\subseteq E$ 也无法同时避开 $S_{\alpha+1}$。每次搬动都会强制更高的层出现，取闭包时却恰好不会额外碰到分界层。这说明了这一反证为何不能用可数次搬动直接完成。

## 4　去掉交换条件，允许所有局部嵌入

第 2 节的证明其实可以简化。只在 $n=0$ 时用 $k$，得到 $T_\alpha\cap\beta$ 平稳。其余各步直接搬运交点即可。因此下列结论对局部嵌入也成立。

假设 $\beta\in T_\alpha$，$\alpha+1<\beta$，且 $T_\alpha\cap\beta$ 平稳。记

$$
\mathcal A_\beta=(V_\beta,\in,R\cap\beta^2),\qquad
\mathcal E_\beta=\{e:e\colon\mathcal A_\beta\prec\mathcal A_\beta\}.
$$

允许恒等映射。这里 $\prec$ 表示初等嵌入。对 $e\in\mathcal E_\beta$ 和 $X\subseteq\beta$ 定义

$$
F_e(X)=\bigcup_{\nu<\beta}e(X\cap\nu).
$$

当 $\nu<\rho<\beta$ 时，右边的对应两项在 $e(\nu)$ 以下相同。由于 $e[\beta]$ 无界，$F_e(X)\cap e(\nu)=e(X\cap\nu)$。这说明 $F_e$ 把闭无界集送到闭无界集，保留闭包、已给定的可数交并，以及所有点的像。可数交并的验证只用到每个 $\nu$ 上的截断序列属于 $V_\beta$。若 $e=j\restriction V_\beta$ 且 $j[\beta]\subseteq\beta$，该公式恰好给出 $j(X)\cap\beta$。

对任意闭无界集 $C$，从 $C\cap T_\alpha$ 中的无界多个点取像，就得到 $F_e(C)\cap T_{e(\alpha)}$ 无界。若 $C$ 避开 $S_{\alpha+1}$，则每个截断也避开它，在 $\mathcal A_\beta$ 中对截断用初等性便知 $F_e(C)$ 避开 $S_{e(\alpha)+1}$。与第 2 节一样，考虑 $C$ 的极限点可得所有较低层。于是

$$
\{\xi<\beta:F_e(C)\cap T_\xi\ne\varnothing\}=[0,e(\alpha)] .
$$

若 $e(\alpha)>\alpha$，第 3 节的证明原样适用，把 $\lambda$ 换成 $\sup_{n<\omega}e^n(\alpha)$ 即可。并未假设 $e$ 可向上延拓，也未要求某个大嵌入固定 $e$。

还有一个直接后果。$T_\alpha\cap\beta$ 平稳，但

$$
F_e(T_\alpha\cap\beta)=T_{e(\alpha)}\cap\beta
$$

在 $e(\alpha)>\alpha$ 时非平稳。因此 $e$ 不可能扩张为 $V_{\beta+1}$ 的初等自嵌入。这样的扩张必须固定最大序数 $\beta$，并把 $T_\alpha\cap\beta$ 送到上述由截断唯一确定的集合，而平稳性在 $V_{\beta+1}$ 上能正确检验。这准确指出了向上延拓若能成立，反证会在哪里完成。

## 5　把问题化为一个轨道是否有界

选定 $\gamma<\kappa$，使得对某个给定的充分高的 $V_\theta$，以 $\gamma$ 为临界点、固定 $\kappa,R$ 的初等自嵌入 $j$ 可以把 $\gamma$ 送到 $\kappa$ 以下任意高处。这样的 $\gamma$ 由第一次检验的命题 3 及其加强得到。以下任取 $\gamma\le\alpha<\kappa$，不要求 $\alpha$ 本身是一个临界点。

令

$$
H_\alpha=\{\beta\in T_\alpha:\beta>\alpha+1,\quad T_\alpha\cap\beta\text{ 在 }\beta\text{ 内平稳}\}.
$$

这是平稳集。实际上，任给闭无界集，在其中取临界点 $\beta\in T_\alpha$，使对应的嵌入 $k$ 固定 $\alpha,\kappa,R$。由 $\beta\in k(C)$ 对所有 $\beta$ 上的闭无界集 $C$ 成立，可知 $\beta\in H_\alpha$。

对每个 $\beta\in H_\alpha$ 令

$$
b_\alpha(\beta)=\sup\{e(\alpha):e\in\mathcal E_\beta\}\le\beta .
$$

**命题。** 对每个 $\xi<\kappa$，集合

$$
\{\beta\in H_\alpha:b_\alpha(\beta)\le\xi\}
$$

在 $\kappa$ 中非平稳。

证明。只取一个 $j$ 使 $j(\gamma)>\xi$。在 $\kappa$ 上取 $j$ 的闭合点集，再交上使 $\mathcal A_\beta\prec\mathcal A_\kappa$ 的闭无界集。后一个闭无界集的存在可直接验证。对每个 $\rho<\kappa$，给所有使用 $V_\rho$ 中有限参数的存在公式取见证的最小秩。这些秩有共同的严格上界小于 $\kappa$，因为 Club Berkeley 的 $\kappa$ 不允许任何低秩集的子集共尾映到 $\kappa$。取最小上界函数的闭合点并用 Tarski–Vaught 判据即可。

在所得闭无界集中的 $\beta\in H_\alpha$ 处，$j\restriction V_\beta$ 的值仍在 $V_\beta$。它是 $\mathcal A_\beta$ 的初等自嵌入，因为 $j$ 在 $\mathcal A_\kappa$ 上初等，且小结构是大结构的初等子结构。因此

$$
b_\alpha(\beta)\ge j(\alpha)\ge j(\gamma)>\xi .
$$

这就给出了所需的一个闭无界集。$\square$

**逐个下标的二择。** 令 $B=\{\beta\in H_\alpha:b_\alpha(\beta)<\beta\}$。

- 若 $B$ 非平稳，则在 $H_\alpha$ 上除去一个非平稳集，对剩下的每个 $\beta$，都有局部嵌入能把 $\alpha$ 送到 $\beta$ 以下任意高处。对这样的 $\beta$，若闭无界集 $E$ 满足对所有 $e\in\mathcal E_\beta$ 都有 $F_e(E)\subseteq E$，则 $E$ 无界地遇到每个 $T_\xi$，$\xi<\beta$。普通闭无界集仍可避开 $S_{\alpha+1}$。
- 若 $B$ 平稳，则 $b_\alpha\restriction B$ 是一个具体的回落函数，每一个有界初段的原像都非平稳。特别地，$\kappa$ 上的 Fodor 引理失败。这还说明下面的指定集合族没有无界部分选择。

具体地，令 $\mathscr C_\xi$ 是所有避开 $\{\beta\in B:b_\alpha(\beta)\le\xi\}$ 的 $\kappa$ 上的闭无界集组成的非空集合。若能在某个无界 $I\subseteq\kappa$ 上同时选取 $C_\xi\in\mathscr C_\xi$，对每个 $\eta<\kappa$ 令 $s(\eta)=\min(I\setminus\eta)$。取序列 $\langle C_{s(\eta)}:\eta<\kappa\rangle$ 的对角交。它是闭无界集，因为序列已经给定，逐次对有界多个指定的闭无界集取下一点的共同上界即可。取 $B$ 中的对角交点 $\beta$，令 $\eta=b_\alpha(\beta)<\beta$，便同时有 $\beta\in C_{s(\eta)}$ 和 $\beta\notin C_{s(\eta)}$，矛盾。

同理，即使每个位置只需选出一个非空的候选族，只要能将各族内的闭无界集取交而保持闭无界，仍然不行。例如各族均为某个 $V_\nu$ 的子集的像，$\nu<\kappa$ 可以随位置变化。每一处可单独证明交是闭无界集，随后这些交唯一确定。

这里不能把“每个 $\xi$ 各有一个闭无界集”换为“有一条指定这些闭无界集的序列”。也不能把第一种情形里的“所有嵌入共同保持的闭无界集”换成“任意闭无界集”。两种替换都会超出目前的证明。

## 6　不同层可以共用一整条分段序列

另一条反证路线是在余终性为 $\omega$ 的点上区分不同层。一个自然尝试是按临界序列的极限分类。以下给出它失败的强形式。第 6 节独立于第 5 节的二择。

预先固定充分高的极限秩 $V_\eta$、参数 $p\in V_\eta$ 和 $\kappa$ 上的闭无界集 $C$。本节的见证 $f$ 是 $V_\eta$ 的初等自嵌入，固定 $p,\kappa,R,C$，临界点 $\rho_f\in C\cap\kappa$。记

$$
\rho_{f,m}=f^m(\rho_f),\qquad L_f=\sup_{m<\omega}\rho_{f,m}.
$$

若 $\rho_f\in T_\xi$ 且 $\xi<\rho_f$，则每个 $\rho_{f,m}$ 也在 $C\cap T_\xi$，因为 $f$ 固定 $\xi$。$L_f<\kappa$ 的余终性为 $\omega$。

**定理。** 给定任意 $\tau,\chi<\kappa$，可以找到 $\mu>\tau$，$\mu\in T_\chi$，以及 $\mu$ 上的正规非主超滤 $U$，有如下性质。对平稳多个 $L<\kappa$，存在严格递增的分界序列

$$
\mu<d_0<d_1<\dotsb,\qquad \sup_{m<\omega}d_m=L,\qquad
d_m\in C,\quad\operatorname{cf}(d_m)=\omega .
$$

定义 $X$ 为所有满足下述条件的 $\xi<\kappa$ 组成的集合。存在一个见证 $f$ 使

$$
\begin{aligned}
&\xi<\rho_f,\qquad \rho_f\in T_\xi,\qquad L_f=L,\\
&\mu<\rho_f<d_0,\qquad d_m<\rho_{f,m+1}<d_{m+1}\quad(m<\omega),\\
&f(d_m)=d_{m+1}\quad(m<\omega).
\end{aligned}
$$

则 $\mu\in X$，且 $X\cap\mu\cap T_\chi\in U$。特别地，在 $\mu$ 以下平稳多个不同层都能共用这一串分界点，每个嵌入还以相同方式把分界点向后平移。这里每个层分别存在一个见证，并未同时选出这些见证。

**证明。** 取比 $\eta$ 高出足够多的极限秩 $V_\theta$。在其上取初等自嵌入 $j$，固定 $\eta,p,\kappa,R,C$，临界点 $\mu>\max(\tau,\chi+1)$ 在 $T_\chi$ 中。令

$$
U=\{A\subseteq\mu:\mu\in j(A)\},\qquad a=\sup_{n<\omega}j^n(\mu)<\kappa .
$$

$U$ 是正规非主超滤。补集与交由初等性处理，小于 $\mu$ 的指标逐点固定，故有 $\mu$ 完备性。对 $U$ 中集合上的回落函数 $g$，$j(g)(\mu)<\mu$ 被 $j$ 固定，从而对应的一条纤维属于 $U$。每个闭无界集都在 $U$ 中，且 $T_\chi\cap\mu\in U$。另有 $j(a)=a$。

为了得到平稳多个 $L$，在 $j,U$ 已固定之后任给闭无界集 $D\subseteq\kappa$。在更高秩上取 $k$，固定 $j,\theta,\eta,p,\kappa,R,C,D$，临界点 $\rho>a$ 满足

$$
\rho\in C\cap D\cap T_\mu,\qquad j[\rho]\subseteq\rho .
$$

这里再次使用第一次检验的命题 3，可把临界点指定在精确层 $T_\mu$。因为 $j(\mu)>\mu$，$j(\rho)\in T_{j(\mu)}$，所以 $j(\rho)>\rho$。令

$$
d_0=\sup_{n<\omega}j^n(\rho),\qquad
d_m=k^m(d_0),\qquad \rho_m=k^m(\rho).
$$

由 $k(j)=j$ 和 $j[\rho]\subseteq\rho$ 得 $j[k(\rho)]\subseteq k(\rho)$。可在选取 $\rho$ 时用命题 3 的加强，随后指定 $k(\rho)>d_0$。于是

$$
a<\rho_m<d_m<\rho_{m+1},\qquad k(d_m)=d_{m+1}.
$$

这里每个 $d_m$ 的余终性为 $\omega$。又 $j(d_0)=d_0$，而 $k$ 与 $j$ 在 $V_\theta$ 上交换，所以 $j(d_m)=d_m$。$C$ 被 $j,k$ 固定，故 $d_m\in C$。共同上确界 $L=\sup_m d_m=\sup_m\rho_m$ 属于 $D$，因为 $k$ 固定 $D$ 且 $\rho\in D$。

最后一步须小心。上面定义 $X$ 时写了下界 $\mu<\rho_f$，但 $\mu$ 并不被 $j$ 固定。先将这一个下界加强成 $a<\rho_f$，记所得集合为 $Y\subseteq X$。定义 $Y$ 的全部参数，包括分界序列和 $a$，都被 $j$ 固定。$V_\theta$ 足够高，能正确检验 $V_\eta$ 上所有这些集合映射的初等性，故 $j(Y)=Y$。

取 $f=k\restriction V_\eta$，可见 $\mu\in Y$。于是

$$
\mu\in j(Y\cap\mu)=Y\cap j(\mu),\qquad Y\cap\mu\in U .
$$

再交上 $T_\chi\cap\mu$ 就得到结论。由于 $D$ 任意，这样的 $L$ 平稳。$\square$

同一证明还给出 $j^n(\mu)\in Y$ 对所有 $n<\omega$ 成立。这里每一个 $L$ 只使用一次取 $k$。没有把只固定 $D$ 的 $k$ 错当成同时固定任意多个后来指定的闭无界集。

## 7　有限前缀全部可实现，整条临界序列却不可实现

继续使用第 6 节的构造。预先留出两个高度 $\nu,\eta$，使 $p,\kappa,R,C\in V_\nu$ 且 $\nu+\omega<\eta$。要求第 6 节的见证还固定 $\nu$ 即可，把 $(p,\nu)$ 当作原来的参数。以下要区分在 $V_\eta$ 上施行反射的映射和被反射的 $V_\nu$ 上的映射。

**定理。** 存在 $a<s<d_0$ 及 $\xi<\mu$，使 $s\in T_\xi$。考察以下指定的一类 $h:V_\nu\to V_\nu$。

1. $h$ 初等，固定 $p,\kappa,R,C$。
2. $t=\operatorname{crit}(h)\in C\cap T_\mu$，$a<t$。
3. $\sup_{i<\omega}h^i(t)=L$，且每个 $m$ 均有 $h(d_m)=d_{m+1}$。

则可以在 $s$ 以下任意高处开始一条严格递增的无穷序列 $\langle t_i:i<\omega\rangle$，使每个非空有限前缀都恰好是某个上述 $h$ 的临界序列的前缀。然而整条序列不是任何上述 $h$ 的临界序列，甚至有

$$
\sup_{i<\omega}t_i<s<d_0<L .
$$

这里的 $h$ 要平移分界点，但不要求每段只有一个临界序列项。实际上它可以在第一段内走任意多步。

**第一步，取得较低层的反射点。** 在第 6 节定义 $Y$ 的全部见证中，只考虑层号小于 $a$ 的，取其临界点的最小值 $s$。原先 $k\restriction V_\eta$ 就是候选，因为层号是 $\mu<a$。$s$ 从 $j$ 固定的参数唯一确定，故 $j(s)=s$。它的精确层号 $\xi<a$ 也被 $j$ 固定。在 $[\mu,a)$ 中没有 $j$ 的不动点，否则由 $\mu$ 开始的各次迭代都不超过该点，与 $a$ 的定义矛盾。故 $\xi<\mu$。特别地 $s<\rho$，因为 $s\le\rho$ 且两者精确层号不同。

取一个实现 $s$ 的第 6 节见证 $f:V_\eta\to V_\eta$。于是

$$
\operatorname{crit}(f)=s,\qquad
s<\rho<d_0<f(s),\qquad \sup_n f^n(s)=L .
$$

$f$ 固定 $a,\mu$，也固定 $L$，后者可由分界序列取上确界得到。它把分界序列整体送到删去首项的尾序列。

**第二步，把更高层的临界点拉到 $s$ 以下。** 固定任意 $\zeta<s$。要证明上面第 1 至 3 条的某个 $h$ 满足 $\zeta<t<s$。在 $V_\eta$ 上对这个存在命题施行 $f$。其像把上界 $s$ 换成 $f(s)$，要求平移的分界序列换成从 $d_1$ 开始的尾序列。其余参数都固定。此时 $h=k\restriction V_\nu$ 就是见证，因为 $\zeta<s<\rho<f(s)$ 且 $k$ 平移整条分界序列。由初等性得到原命题。

从而 $s$ 下有无界多个这样的临界点。但它们组成非平稳集，因为都在 $S_\mu\subseteq S_{\xi+1}$ 中，且 $s\in T_\xi$。这一步精确地区分了无界和相交于每个闭无界集。

**第三步，延长任意已实现的前缀。** 设 $\sigma$ 是一个已由某个 $h$ 实现的临界序列前缀，长度为 $r\ge1$，且所有项都小于 $s$。目标是找到一个仍然实现 $\sigma$ 的见证，使第 $r$ 项（从 0 编号）也小于 $s$。

只为本次延长取一个实现 $\sigma$ 的 $h$。它的第 $r$ 项 $u=h^r(t)$ 小于 $L$，故可取 $n$ 使 $u<f^n(s)$。对目标存在命题施行 $f^n$，前缀 $\sigma$ 逐点固定，要求平移的序列换为从 $d_n$ 开始的尾序列。原来的 $h$ 已平移整条序列，又满足新的上界，故见证像命题。拉回即得所需的延长。

每一次都只选择可行的下一项中的最小序数，因而普通的 $\omega$ 递归便给出了整条序列。不需要选出实现所有前缀的嵌入序列。每个有限前缀的实现保证了严格递增。由于 $s$ 不可数正则，各项的上确界严格小于 $s$，而每个允许的 $h$ 都要求上确界为 $L$。这证明了定理。$\square$

**推论。** 有一个固定的 $t\in C\cap T_\mu\cap s$，使得对任意自然数 $N$ 都能找到上述 $h$ 满足

$$
\operatorname{crit}(h)=t,\qquad h^N(t)<s,\qquad
\exists m>N\quad h^m(t)>s .
$$

这样的 $t$ 在 $s$ 以下无界。事实上任取第二步得到的 $t$，第三步都能从它继续。因此让临界点保持同一个值、让嵌入固定同样的参数、规定好分界点的每一步像和最终极限，仍无法得到一个统一的有限越界步数。

这给出一个精确的拼接障碍。把允许的临界序列视为离散空间 $\kappa$ 的可数乘积中的点，则它们组成的集合不闭。证明没有排除某个**其他**嵌入实现构造出来的序列，也没有证明不同有限前缀的见证能在整个低秩集合上彼此相容。

### 去掉对最终极限的指定

还有一种写法，能把最后一步的冲突完全放在可数多个局部条件中。令 $b=\sup_i t_i<s$，考虑对同一个初等自嵌入提出的条件

$$
h(t_i)=t_{i+1}\quad(i<\omega),\qquad h(b)>b .
$$

每个有限子系都有上述指定类中的见证。取足够长的前缀，所得见证的临界点为 $t_0$，在 $[t_0,L)$ 上没有不动点，故也满足关于 $b$ 的严格不等式。

全体系却连任意一个 $V_\nu$ 的初等自嵌入都不能满足，即使不再限制它的临界点、最终极限、分界序列和所固定的参数。因为 $\langle t_i:i<\omega\rangle\in V_\nu$ 且 $\omega$ 被逐点固定，故必有

$$
h(b)=\sup_{i<\omega}h(t_i)=\sup_{i<\omega}t_{i+1}=b .
$$

这个反例限制的是在**同一个指定的传递集**上把有限见证合成为单一映射的操作。它没有违背允许改变底层模型的一阶紧致性定理。

## 8　同一个超滤反复拉回，究竟能改变多少次

本节回到第 1 节的 $j,k,\gamma,\alpha,\beta$。令

$$
W_0=\{A\subseteq\beta:\beta\in k(A)\},\qquad
W_{n+1}=\{A\subseteq\beta:F(A)\in W_n\}.
$$

$W_0$ 是 $\beta$ 上的正规非主超滤。$F$ 保持相对补、有限交和已给定的可数交，把闭无界集送到闭无界集。因此所有 $W_n$ 都是可数完备超滤，包含 $\beta$ 上的所有闭无界集。并未假设 $W_n$ 全部正规。

区分对集合施行 $j$ 的复合幂和对映射的图施行 $j$。写

$$
u_0=j\restriction V_\kappa,\qquad u_n=j^n(u_0).
$$

每个 $u_n$ 都是 $V_\kappa$ 上的初等自嵌入。定义

$$
N=\min\{n:u_n(\beta)=\beta\}.
$$

**定理。** $N$ 存在且为正整数。$W_0,\ldots,W_N$ 两两不同，从 $W_N$ 开始恒定。固定第一个嵌入 $j$ 不变，允许改变第二个临界点 $\beta$ 时，这个有限的 $N$ 没有统一的自然数上界。

**证明。** 先说明 $N$ 存在。以下为对映射的图作迭代时的最小移动点论证，也可参看 [Mohammd，Lemma 4.7](https://arxiv.org/pdf/2505.00637#page=7)。在 $\kappa$ 内取

$$
B=\{\xi<\kappa:\forall n<\omega\quad u_n(\xi)>\xi\}.
$$

$j$ 将整个序列左移一项，故 $B\subseteq j(B)$。若 $B$ 非空，令 $b=\min B$，则 $j(b)=\min j(B)\le b$，与 $u_0(b)>b$ 矛盾。因此每个序数都被某一个 $u_n$ 固定。又

$$
u_{n+1}\circ u_n=u_n\circ u_n
$$

由 $n=0$ 的等式施行 $j^n$ 得到。所以固定一次后就始终固定。由于 $\beta\in T_\alpha$ 且 $j(\alpha)>\alpha$，$j(\beta)>\beta$，故 $N>0$。

对 $n\ge1$ 有精确公式

$$
A\in W_n\quad\longleftrightarrow\quad\beta\in j^n(A).
$$

事实上，左边等价于 $\beta\in k(F^n(A))$，即 $\beta\in j^n(k(A))\cap k(\beta)$。由于 $k(A)\cap\beta=A$，$j^n(k(A))$ 与 $j^n(A)$ 在 $j^n(\beta)$ 以下相同，而 $\beta<j^n(\beta)$。这个公式不适用于 $n=0$。

当 $n\ge N$ 时，$u_n$ 固定 $\beta$，而 $j^{n+1}(A)=u_n(j^n(A))$。因此 $W_{n+1}=W_n$。为证明更早没有重复，取

$$
Z=\{\rho<\beta:j(\rho)=\rho\}.
$$

由 $k(j)=j$，$Z\notin W_0$。对于 $n\ge1$，$Z\in W_n$ 当且仅当 $u_n(\beta)=\beta$。因此 $Z$ 恰好从 $W_N$ 开始属于这些超滤。若 $W_i=W_l$ 且 $i<l\le N$，把同一个拉回操作再施行 $N-l$ 次，会得到 $W_{i+N-l}=W_N$，矛盾。

最后写 $\gamma_i=j^i(\gamma)$。给定 $m<\omega$，将第 1 节的 $\alpha$ 取成 $\gamma_m$，再选 $\beta,k$。对于 $0\le i\le m$，

$$
T_{\gamma_{m-i}}\cap\beta\in W_i .
$$

$i=0$ 用 $k$ 固定 $\gamma_m$ 及 $\beta\in T_{\gamma_m}$。$i>0$ 用上面的精确公式。另一方面，令 $A=\beta\setminus S_\gamma$。由于 $\beta\notin S_{\gamma_{m+1}}$，有 $A\in W_{m+1}$。所以 $W_{m+1}$ 又与前面各项不同，必有 $N\ge m+1$。$\square$

这给出了一条可以强迫发生任意多次变化的路线，同时精确排除了固定同一配置后发生无穷多次变化。

## 9　允许每一步换一个嵌入，超滤仍然最终稳定

本节只用 ZF，不需要自下标假设。与前一节相比，这里不再给出精确的停止时刻。相关背景是 [Goldberg 关于超滤的 Ketonen 序和嵌入序的研究](https://arxiv.org/abs/2106.05916)。以下论证直接处理本题中的截断运算。

**定理。** 令 $\beta$ 为不可数正则基数，$U_0$ 为 $\beta$ 上任意可数完备超滤。给定任意序列 $\langle e_i:i<\omega\rangle$，每个 $e_i$ 都是 $V_\beta$ 的初等自嵌入。定义

$$
F_i(A)=\bigcup_{\nu<\beta}e_i(A\cap\nu),\qquad
U_{i+1}=\{A\subseteq\beta:F_i(A)\in U_i\}.
$$

则存在 $N<\omega$ 使得所有 $i\ge N$ 都满足 $U_i=U_N$。不要求嵌入彼此交换，不要求它们有共同的高秩延拓，甚至不需要初始超滤包含所有闭无界集。

**证明。** 第 4 节的截断公式保证 $F_i$ 保持相对补和已给定的可数交，故所有 $U_i$ 都是可数完备超滤。若 $e_i(\delta)=\delta$，则对每个 $A\subseteq\beta$ 有

$$
\delta\in F_i(A)\quad\longleftrightarrow\quad\delta\in A .
$$

因此在 $U_i\ne U_{i+1}$ 的步骤，移动点集 $\{\delta<\beta:e_i(\delta)>\delta\}$ 必在 $U_i$ 中。否则不动点集在 $U_i$ 中，两个超滤对每个 $A$ 都会给出相同的判断。

令 $M_i$ 在发生变化时取上述移动点集，其他时候取整个 $\beta$。于是 $M_i\in U_i$。把未来所有 $M_n$ 的条件一起拉回第 $i$ 步，定义

$$
A_i=\bigcap_{n\ge i}(F_i\circ F_{i+1}\circ\cdots\circ F_{n-1})(M_n).
$$

$n=i$ 时约定空复合为恒等。交中的每一项都在 $U_i$ 中。可数完备性给出 $A_i\in U_i$，而保持可数交给出

$$
A_i=M_i\cap F_i(A_{i+1}).
$$

令 $b_i=\min A_i$。对任意非空 $A$，截断公式给出 $\min F_i(A)=e_i(\min A)$。因此

$$
b_i\ge e_i(b_{i+1})\ge b_{i+1}.
$$

若 $U_i\ne U_{i+1}$，还有 $b_i\in M_i$，故 $e_i(b_i)>b_i$。这时若 $b_i=b_{i+1}$，上式会立刻矛盾。所以每次超滤变化都会让 $b_i$ 严格下降。序数的非增序列只能严格下降有限次，结论得证。$\square$

整个论证唯一确定每个 $M_i$，不需要为每对不相等的超滤另选区分它们的集合。定理针对任意一条实际存在的可数序列。在无选择的背景下，若只知道一个非空集合的每个状态都存在某个继续变化的嵌入，还不能凭此自动产生一条无穷序列。

这个证明也说明反证必须补什么。如果能从原原则构造出一条明确的嵌入序列，使得上述拉回在无穷多步确实改变超滤，那将直接证明矛盾。只在每个预定的有限长度上另选一套初始数据，则完全符合第 8 节和本节的结论。

**有限个可用嵌入。** 固定 $U_0$ 和有限个允许的嵌入后，存在一个适用于所有选取顺序的自然数上界，限制超滤严格改变的次数。把没有变化的步骤删去，考虑每一步都改变超滤的有限串组成的树。若高度无界，从根起每次取仍有任意长后继的第一个子节点，就产生一条无穷分支，与定理矛盾。对有限个嵌入只需预先固定一个枚举。该上界可以依赖于起点和这批嵌入。

## 10　任意多个局部嵌入有一个共同不变的可达超滤

这里可进一步消去“已经给定一条序列”的限制，代价是回到第 1 节可选择的特殊 $\beta$。本节使用 [Goldberg，Lemma 4.1、Theorem 4.2 和 Corollary 4.4](https://arxiv.org/pdf/2106.05916#page=17)。

**定理。** 设 $\beta$ 是第 1 节中可以让 $k(\beta)$ 在 $\kappa$ 以下任意高的临界点。固定其中一个 $k$ 并取它导出的 $W_0$。给定任意集合 $\mathcal J$，其成员是 $V_\beta$ 的初等自嵌入。则有一个从 $W_0$ 经过有限次来自 $\mathcal J$ 的拉回得到的超滤 $W_*$，满足

$$
\forall e\in\mathcal J\quad F_e^{-1}[W_*]=W_*,
\qquad
\{\rho<\beta:e(\rho)=\rho\}\in W_* .
$$

第二个式子同样对每个 $e$ 分别成立。$W_*$ 包含所有闭无界集和不可数正则基数集。$\mathcal J$ 可以取全体局部初等自嵌入。没有要求它可良序化，也没有声称所有嵌入的共同不动点集在 $W_*$ 中。

**证明。** 在 $V_\kappa$ 中使用 Goldberg 的定理。[第一次检验第 7 节](diagonal.zh-CN.md)给出 $V_\kappa\models\mathsf{ZF}$。这里涉及的 $\beta$ 上所有超滤、局部嵌入、它们的族和有限操作均在这个模型里，$\beta$ 的幂集也没有改变。关键是先验证该模型所要求的良基性，不能直接用可数完备性代替。

一个超滤 $W$ 在此称为良基，指对每个序数 $\tau$，按 $W$ 比较的 $\tau$ 值函数的约化积是良基的。在 $V_\kappa$ 中只需处理 $\tau<\kappa$。$W_0$ 满足这一条件，因为 $g\mapsto k(g)(\beta)$ 把相应的严格序保持到序数上。这个检验可在外部作出。对模型中任意非空的函数集合，取评价值最小的成员即可。

固定 $e\in\mathcal J$。对 $\rho<\beta$ 令

$$
D_\rho=\{A\subseteq\beta:\rho\in F_e(A)\}.
$$

这是超滤，包含 $\rho+1$，因为 $\rho<e(\rho+1)$。若 $e(\rho)>\rho$，它甚至包含 $\rho$。现在逐个证明 $D_\rho$ 在 $V_\kappa$ 中良基。固定 $\tau<\kappa$，选另一个临界点仍为 $\beta$ 的嵌入 $\ell$，使 $\ell(\beta)>\max(\beta,\tau)+\omega$。这个选择只依赖本次检验，不需要同时选一整族。

$q=\ell(e)$ 是 $V_{\ell(\beta)}$ 的初等自嵌入，在 $V_\beta$ 上与 $e$ 一致，因为 $\ell$ 逐点固定 $V_\beta$。对每个 $A\subseteq\beta$，

$$
\rho\in q(A)\quad\longleftrightarrow\quad
\rho\in q(A\cap(\rho+1))
\quad\longleftrightarrow\quad \rho\in F_e(A).
$$

这里 $\rho<q(\rho+1)=e(\rho+1)$。因此 $g\mapsto q(g)(\rho)$ 把按 $D_\rho$ 比较的 $\beta\to\tau$ 函数的严格序保持到序数上。取高于 $\max(\beta,\tau)+\omega$ 的秩正是为了保证所有这些函数都在 $q$ 的定义域中。这就证明所需的良基性。注意 $q$ 不必固定 $\beta$，故不与第 4 节关于 $V_{\beta+1}$ 的结论冲突。

每次拉回可以写成超滤极限

$$
F_e^{-1}[W]=\{A\subseteq\beta:\{\rho:A\in D_\rho\}\in W\}.
$$

根据上述 Lemma 4.1，若 $W$ 良基，拉回仍良基。由 $\rho+1\in D_\rho$，拉回在非严格 Ketonen 序中小于等于 $W$。由 Corollary 4.4，若发生变化就是严格下降。Theorem 4.2 给出这个严格序的良基性。因此在从 $W_0$ 有限次可达的超滤集合中，取一个极小元 $W_*$。再作任何一次允许的拉回仍在该集合里，只能等于 $W_*$。这个证明无须递归地从不可良序的嵌入集合中选取下一步。

若某个允许的 $e$ 的移动点集 $M$ 在 $W_*$ 中，则由不变性与可数完备性，$A=\bigcap_{n<\omega}F_e^n(M)$ 也在 $W_*$ 中，且 $A\subseteq F_e(A)$。取最小元便得 $\min A\ge e(\min A)$，与 $\min A\in M$ 矛盾。因此每个允许的 $e$ 的不动点集都在 $W_*$ 中。最后，$F_e$ 保持闭无界性，也保持 $\beta$ 以下不可数正则基数这个可由内部一阶公式正确检验的集合。$W_0$ 包含这些集合，故 $W_*$ 也包含它们。$\square$

这一结论说明，在这个起点上甚至不能证明“每个可达状态都还有一个能让超滤继续变化的局部嵌入”，即使完全不要求把选择串成序列。要据此反证自下标原则，可以尝试独立排除这样的共同不变超滤。仅指出每个足够大的点都可能被某个嵌入移动，并未排除每个嵌入分别在测度一的集合上固定。

## 11　终点超滤的正规性会丢失，而且能算出丢失的程度

在第 1 节取 $\alpha=\gamma=\operatorname{crit}(j)$，并要求 $\mathcal A_\beta\prec\mathcal A_\kappa$。这可以由第 5 节的闭无界集保证。令 $\mathcal J$ 包含第 4 节的所有逐点固定 $\gamma$ 以下序数的局部初等自嵌入，且只包含这些映射。特别地，$e_0=j\restriction V_\beta\in\mathcal J$，其临界点恰为 $\gamma$。

**定理。** 这个 $\mathcal J$ 的每一个从 $W_0$ 有限次可达的共同不变超滤 $W_*$ 都是 $\gamma$ 完备的，但不具有 $\gamma^+$ 完备性，而且不正规。层号函数把它投影到 $\gamma$ 上的一个正规非主超滤。若指定第一步使用 $e_0$，那么这个投影恰好是 $j$ 在 $\gamma$ 上导出的正规超滤。

**证明。** 令 $p$ 为有限次拉回对应的复合嵌入，顺序按

$$
W_*=F_p^{-1}[W_0],\qquad
F_{e\circ f}=F_e\circ F_f
$$

约定。后一个恒等式只需在每个 $e(f(\nu))$ 以下用截断公式检验。空复合取恒等映射。每个因子都固定 $\gamma$ 以下序数，故 $p$ 同样固定它们。

由于 $k$ 固定 $\gamma,R$ 且 $\beta\in T_\gamma$，$W_0$ 包含 $T_\gamma\cap\beta$。若 $p(\gamma)=\gamma$，则 $F_p$ 将 $T_\gamma\cap\beta$ 送到自身，所以 $W_*$ 也包含它。但 $e_0$ 把每个该层的点送到不同的层 $T_{j(\gamma)}$，与第 10 节证明的 $e_0$ 的不动点集属于 $W_*$ 矛盾。因此

$$
\operatorname{crit}(p)=\gamma .
$$

对 $X\subseteq\gamma$，记 $A_X=\{\rho<\beta:\exists\xi\in X\ (\rho\in T_\xi)\}$。逐个截断应用初等性，有

$$
F_p(A_X)=\{\rho<\beta:\exists\xi\in p(X)\ (\rho\in T_\xi)\}.
$$

这里 $X\in V_\beta$，故使用 $p(X)$。由于 $W_0$ 集中在层号恰为 $\gamma$ 的点上，

$$
A_X\in W_*\quad\longleftrightarrow\quad \gamma\in p(X).
$$

取 $X=\gamma$ 可知 $W_*$ 集中在层号小于 $\gamma$ 的点上。于是其上的层号函数 $r$ 几乎处处有定义，在 $\rho>\gamma$ 时 $r(\rho)<\rho$。上式说明 $r$ 的投影超滤正是由 $p$ 在临界点 $\gamma$ 导出的正规非主超滤。因此 $r$ 没有一条纤维在 $W_*$ 中，排除了正规性。$\gamma$ 条纤维的补集都在 $W_*$ 中，交却不在，排除了 $\gamma^+$ 完备性。

另一方面，$F_p$ 保持长度小于 $\gamma$ 的已给定的交，证明与第 4 节的可数交相同，因为指标逐点固定。$W_0$ 为 $\beta$ 完备，故 $W_*$ 为 $\gamma$ 完备。

可以先用 $e_0$ 拉回一次，再在这个起点的可达集合中取 Ketonen 极小元。这时 $p=e_0\circ q$，其中 $q$ 固定 $\gamma$ 以下的序数。任意 $X\subseteq\gamma$ 都有 $q(X)\cap\gamma=X$。由于 $\gamma<e_0(\gamma)$，得到

$$
\gamma\in p(X)\quad\longleftrightarrow\quad\gamma\in e_0(X)
\quad\longleftrightarrow\quad\gamma\in j(X).
$$

投影因而可以预先指定成这个正规超滤。$\square$

所以这条路线同时产生两种性质。大超滤在所选的整族嵌入下都不变，层号却始终不能在大超滤意义下取一个常值。把不变性误当成正规性，就会误报矛盾。

## 12　还缺的推论

以上没有在 ZF 中推出矛盾，也没有给出一致性模型。现在可以把一条充分的反证路线具体写成下面的问题。

取第 1 节的 $\alpha=\gamma$，再要求 $\mathcal A_\beta\prec\mathcal A_\kappa$。这个额外条件可以用第 5 节给出的闭无界集实现。令 $e=j\restriction V_\beta$。它是局部初等自嵌入，而且 $\beta$ 本身可以是高秩嵌入的临界点。然而第 4 节表明 $e$ 将平稳的 $T_\gamma\cap\beta$ 送成非平稳的 $T_{j(\gamma)}\cap\beta$。因而只要能从该配置的其他性质独立推出这个特定的平稳集在截断映射下仍平稳，就会得到矛盾。

这里不必证明所有平稳集都被保持，也不必把局部嵌入延拓到整个 $V_{\beta+1}$。目前缺失的正是对这个集合的保持性。第 3 节的闭无界集运算、第 6 节的极限编码和第 7 节的有限前缀拼接都还不能给出该步。
