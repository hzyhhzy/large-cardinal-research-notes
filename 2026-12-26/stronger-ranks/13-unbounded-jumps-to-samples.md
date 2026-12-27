# 13　只用首个幂集上的等式，同时实现任意长的取样切点列

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

背景为 ZF。这一结果连接两条独立研究路线。使用 [01 的封闭高度](01-common-support.md)、[任意秩取样](../principles/04-arbitrary-ranks.md) 和 [不可分切点](../principles/08-indiscernible-cuts.md) 的记号，无需相容性假设以外的选择原则。第一节的界函数论证由两条路线独立得出。

## 假设比 05 弱

设 $\Theta$ 封闭，$K$ 是 $V_\Theta$ 上的一族初等自嵌入，有相同临界点 $a$，且

$$
 \sup S=\Theta,\qquad S=\{i(a):i\in K\},\qquad
 i(a)<k(a)\Longrightarrow\forall X\subseteq V_a\quad i(k(X))=k(X).       \tag{1}
$$

不需要 $S$ 命中自己的极限点，不需要 [05](05-coherent-family.md) 的测度条款，亦不需要 [07](07-stationary-equations.md) 的第二条方程。只要这一次响应，以下就在 $V_\Theta$ 中得到 $a$ 的结论。

临界点 $a$ 及每个 $i(a)$ 都封闭。若有低秩定义域上的共尾函数，沿 $i$ 移动后定义域和每一项都不变，矛盾。并且对 $i<k$，由 $k(X)\cap V_a=X$ 有

$$
             i(X)=k(X)\cap V_{i(a)} .
$$

特别地同跳点时两个限制相同，可用更高的跳点比较。写 $P(X)=\bigcup_{i\in K}i(X)$。

## 一　一对图已能产生任意高的低处首跳

对任意 $A\subseteq V_a$，存在一个共同临界点 $\kappa<a$，其在 $(V_a,\in,A)$ 的初等自图下的像在 $a$ 无界。甚至可以要求图来自 $V_{a+\omega}$ 上固定 $a,A$ 的初等自图。

若后一结论失败，令 $f(\xi)$ 是此类图中以 $\xi$ 为临界点者首跳的最小严格上界，无图时取零。于是 $f:a\to a$，其图为 $V_a$ 的子集。任取 $i<k$，记 $b=i(a),\,d=k(a)$。由于 $i$ 固定 $d,k(A)$，它限制到 $V_{d+\omega}$ 的图是 $k(f)$ 在 $a$ 处所需估计的候选者。于是

$$
 b<k(f)(a)=i(f)(a)<b .
$$

中间等式来自 (1) 对函数图的截断。所有涉及自图、满足关系和最小界的计算均位于 $V_\Theta$。这就证明了断言。

如果 $U=\{Y\subseteq a:a\in k(Y)\}$ 并且 $F_i\cap d\in k(U)$，则完全相同的证明还允许低处图 $t$ 满足 $F_t\cap a\in U$。只需在定义 $f$ 时加入这一项。特别地，[04](04-one-power-set.md) 只用一张高处 $r$ 就足以给出同一测度的 [01 条件](01-common-support.md)。将上面的 $k,i$ 换成 04 的 $p,r$ 即可，两个 $\omega$ 区块有足够秩余量。这里没有把 04 中要同时固定整批低处图的后续结论也降到单张 $r$。

## 二　切点对每一个低处关系同时不可分

令 $I=\{a\}\cup S$。取任意 $m<\omega$ 及 $R\subseteq a^m$。对来自 $I$ 的两个递增 $m$ 元组，是否属于 $P(R)$ 的答案相同。

每张 $i$ 将 $a$ 送到 $i(a)$ 并固定所有更大的跳点。若 $b=j(a)<c=k(a)$，则 $e=j\cdot k$ 的临界点是 $b$，且 $e(b)=j(c)=c$。它固定所有小于 $b$ 的序数和 $S$ 中大于 $c$ 的点。为直接检查后一项及谓词的保存，取 $l>k$。由 (1) 及 $e\circ j=j\circ k$，

$$
          e(l(X))=e(j(l(X)))=j(k(l(X)))=l(X)\qquad(X\subseteq V_a).
$$

这里也可在高于 $l(a)$ 的更大跳点截断，因而仅使用有界图上的初等性。任何所需的一步移动都能选取高于所涉及元组的 $l(a)$，并同时保留 $l(R)$。先把最后一个坐标送到更高的目标，再逐个向前移动。两元组可送到同一个更高元组。这给出结论，包括第一坐标为 $a$ 的情形。没有要求选出 $S$ 上的一列嵌入。

## 三　任意高的单一种子

固定 $A\subseteq V_a$，取第一节的 $\kappa$。对任意 $\kappa<\alpha<a$，选 $t:V_a\prec V_a$ 保持 $A$ 作谓词，临界点为 $\kappa$ 且 $t(\kappa)>\alpha$。令 $\nu>a+\omega$ 是任意给定的目标高度，$\nu<\Theta$。取 $i\in K$，使 $b=i(a)>\nu+\omega$。把 $t$ 当作图，记

$$
       r=i(t):V_b\prec V_b,\qquad
       J=i\circ r:V_b\prec V_{i(b)}.
$$

$r$ 延伸 $t$，$J\restriction V_a=t$，故 $\operatorname{crit}(J)=\kappa$，$J[a]\subseteq a$，且 $J(a)\ge b>\nu$。对每个 $Y\subseteq V_a$，有

$$
 \begin{split}
    r(Y)\cap V_a &=t^+(Y)=\bigcup_{\xi<a}t(Y\cap V_\xi),\\
    J(Y)\cap V_b &=i(t^+(Y))=P(t^+(Y))\cap V_b .
 \end{split}                                                         \tag{2}
$$

第一式用 $r[\!a]=t[\!a]$ 在 $a$ 共尾，此处方括号表示逐点像。第二式沿 $i$ 搬运第一式。特别地 $J(A)\cap V_a=A$。这里允许 $r(a)>a$。

以 $N=J[V_\nu]$ 作种子，在 $\mathcal P(V_\nu)$ 上定义

$$
                    W_\nu=\{D\subseteq\mathcal P(V_\nu):N\in J(D)\}.
$$

这些集合均在 $V_\Theta$ 内。以下逐条核对 [任意秩取样](../principles/04-arbitrary-ranks.md) 的条件。

* 对每个 $y\in V_\nu$，$J(y)\in N$，故细。若一个任意关系在像中对 $N$ 有见证 $u\in N$，则 $u=J(y)$，故 $y$ 就是要求的共同见证。这给出多值正规性。
* 由 $N\cap V_{J(a)}=J[V_a]\subseteq V_a$，其秩在 $J(a)$ 以下有界。$N\cap J(a)$ 的序型是 $a$，大于每个 $J(\xi)$，$\xi<a$。$N\cap J(\nu)$ 的序型为 $\nu<J(a)$。
* 若 $\eta\in N\cap J(\nu)$，写成 $\eta=J(\xi)$。则 $N\cap V_\eta=J[V_\xi]$。这个集合的每个子集都是某个 $z\subseteq V_\xi$ 的逐点像，等于 $N\cap J(z)$，且 $z\in V_\nu$。
* $N$ 的坍缩把 $J(y)$ 送回 $y$，故染色条件恰为 $J(A)\cap V_a=A$。间隙条件由

$$
             \operatorname{otp}(N\cap(J(\alpha)+1))=\alpha+1\le J(\kappa)
$$

给出。每个 $\xi<\kappa$ 都被逐点固定。

附带可验证 [可数序列多值正规性](../incoming/02-countable-normality.zh-CN.md)。更一般地，若 $\zeta<\kappa$，任一关系在像中对 $N$ 给出一条长度 $J(\zeta)=\zeta$ 的取值于 $N$ 的序列，就能逐点取唯一原像，得到 $s:\zeta\to V_\nu$。由于 $J$ 逐点固定 $\zeta$，$J(s)$ 是给定见证。这里无需假设 $s\in V_\nu$，有 $s\in V_b$ 即够。对 $J$ 移动的序数索引，不能用同一理由。

至此 $V_\Theta$ 已满足 [04 的 $\mathsf B(a)$](../principles/04-arbitrary-ranks.md)。即使指定同一 $\nu$ 内若干较小目标，所有相应样本都可从 $W_\nu$ 按交集投影，因为 $J[V_\nu]\cap V_{J(\gamma)}=J[V_\gamma]$。

## 四　对同一切点序列的所有有限分布

在 $I$ 中固定任意一条首项为 $a$ 的严格递增序列 $(a_\xi:\xi<\tau)$，$\tau<\Theta$ 为非零极限，$\Gamma=\sup_{\xi<\tau}a_\xi$。可以取任意指定的这种序型，并在第二项起越过任何指定的低于 $\Theta$ 的界，因 $S$ 无界且 $\Theta$ 正则。各切点封闭且充分分离。序列事先给定，之后 $A,\kappa,\alpha$ 仍按第三节的量词顺序处理。

在第三节取 $\nu\ge\Gamma$，将样本投影到 $V_\Gamma$。记 $\rho_\xi(M)=\operatorname{otp}(M\cap a_\xi)$。对每个 $R\subseteq a^m$，

$$
 \big\{M:(\rho_{\xi_1}(M),\ldots,\rho_{\xi_m}(M))\in R\big\}\in W_\Gamma
 \quad\Longleftrightarrow\quad
 (a_{\xi_1},\ldots,a_{\xi_m})\in J(R).
$$

这里是给定的各 $a_{\xi_i}$ 作常量后逐项搬运。由 (2) 和第二节，右边对所有严格递增的下标元组取值相同。因为 $t^+(R)\subseteq a^m$，第二节确实适用。这一等式还表明取样的有限分布只取决于 $t$、$P$ 和切点，与选取的高处 $i$ 无关。

给定闭无界集 $C\subseteq a$，$J(C)$ 在 $J(a)$ 中闭且含 $t[C]$，故 $a\in J(C)$。由单点分布相同，每个 $a_\xi\in J(C)$，故 $\Gamma\in J(C)$。所以最终目标上的 $\operatorname{otp}(M\cap\Gamma)\in C$ 几乎处处。对每个中间极限切点也成立。

特别取 $\tau=\omega$，得到 [08 的完整原则](../principles/08-indiscernible-cuts.md)。取任意 $\tau$ 则为它的任意集合长度版本。由此 [交叉核查中的 Q](../cross-checks/incoming/02-club-cuts.zh-CN.md) 以及 [来图分支的扩张](../incoming/02-countable-normality.zh-CN.md) 也能作为下界使用。每次只有有界高处的一张 $J$，尚未在 $V_\Theta$ 中把所有目标的完整测度选成一座真类塔。

## 五　下界的精确范围

只给一族满足 (1) 的 $K$，就得到 $V_\Theta$ 是上面各取样断言的传递模型，见证高度同为 $a$。若对每个低处谓词都能给出这样的族，按闭无界集标记法得平稳多个这样的 $a$。特别地，05、07 和 10 都给出这个模型下界。此证明没有从取样分布反推出 (1)，亦没有建立 (1) 的相容性。
