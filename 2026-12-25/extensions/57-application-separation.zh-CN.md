# 57　保持一张表的新图，连有限次应用和复合也造不出来

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[第 56 篇](56-dictionary-separation.zh-CN.md)排除了只取给定表的有限复合来实现全部覆盖。这里另给一条更强的结构分隔。它适用于任意保持这张表的初等图，**不要求存在覆盖**。这次允许生成图时任意交替使用复合和 Laver 的应用运算。

## 57.1　定理

令 $L$ 封闭。给出若干[主线第 15 篇](../main/15-bounded-support.zh-CN.md)的 $\operatorname{Inc}(L)$ 作用，按 $\xi<L$ 编号，每行有严格递增的封闭高度列 $r^\xi$，首项大于 $\xi$。取谓词 $T\subseteq V_L$ 编码这些高度和有界查表。未要求各行有相同的平稳端点，也未要求行间相互保持。没用的行号可以留空。

若

$$
g:(V_L,\in,T)\to(V_L,\in,T)
$$

是非平凡初等图，$c=\operatorname{crit}(g)$，则 $g$ 不在下列图族中。取全部给定行的作用图 $J_f^\xi$ 作生成元，允许任何严格递增 $f:L\to L$，再对

$$
(u\circ v)(x)=u(v(x)),\qquad
u*v=\bigcup_{\beta<L}u(v\restriction V_\beta)
$$

作任意有限次运算。更强地，**整个生成族中没有一张图的临界点为 $c$**。

这里应用的定义对照共尾初等图的通常延拓即可直接检查。$L$ 封闭，每张图在 $V_\beta$ 上的限制都有秩小于 $L$，所以上式的每项都是集合。后项延伸前项。若 $u,v$ 初等，则 $u*v$ 初等。为看这一点，在 $L$ 下任取无界多个 $\beta$ 使 $V_\beta\prec V_L$；它们可由通常的见证秩闭包给出。初等性逐式搬运给出 $V_{v(\beta)}, V_{u(\beta)},V_{u(v(\beta))}\prec V_L$。而 $u(v\restriction V_\beta)$ 初等地把 $V_{u(\beta)}$ 映入 $V_{u(v(\beta))}$，故取并后仍初等。

## 57.2　先在每行找到临界点上方的空隙

若 $\xi<c$，必有

$$
r^\xi_c>c.
$$

若等号成立，由高度记录被 $g$ 保持及 $\xi$ 被固定，令 $D^\xi=\{i:r_i^\xi=i\}$，则

$$
c\in D^\xi\cap g(c)=g(D^\xi\cap c).
$$

把该行下标限制在 $c$ 以内，$c$ 起恒等，再限制到 $V_c$，如第 56 篇第三节即得到端点包含 $D^\xi\cap c$ 的一条吸收行。这与[外图端点禁令](../obstructions/15-one-row-projection-no.zh-CN.md)矛盾。另一种做法是把整行作用产生的吸收图作为从 $T,\xi$ 可定义的谓词，直接使用[主线第 47 篇](../main/47-no-tower.zh-CN.md)。

特别地，$r_c^\xi$ 是严格高于 $c+\omega^2$ 的封闭高度。若 $\xi\ge c$，则首项已经严格高于 $c+\omega^2$。

## 57.3　逐个生成元替换成用 $g$ 的值域参数给出的图

对任一极限 $\theta<L$，用

$$
u\simeq_\theta v
\quad\Longleftrightarrow\quad
\forall x\in V_L\quad u(x)\cap V_\theta=v(x)\cap V_\theta.
$$

这里**输入不限秩**，只截断输出。以下先取 $\theta=c+\omega^2$。

$\xi\ge c$ 的生成元都与恒等图在此意义下等价。若 $\xi<c$，略去上标，给定 $f$，构造 $f'$：

* 若 $f[c]\subseteq c$，将 $g(f\restriction c)$ 作为长度 $g(c)$ 的前缀，之后接恒等。这个前缀确实取值小于 $g(c)$，并且与 $f$ 在 $c$ 以下逐点相同。
* 否则取首个 $i<c$ 使 $f(i)\ge c$。保留 $f\restriction i$，再令 $f'(i+\zeta)=g(c)+\zeta$。首个前缀作为一个集合在 $V_c$ 中，因为 $c$ 正则。

两种 $f'$ 都能用 $g$ 值域中的参数在 $V_L$ 中定义。前者用 $g(f\restriction c)$，后者用 $f\restriction i$ 和 $g(c)$。整张 $J_{f'}$ 的求值即由这些参数、$\xi$ 和 $T$ 一阶定义。

现在有两个严格递增映射 $q,q':L\to L$，均逐点固定 $c$ 以下，且

$$
qf=q'f'.
$$

确实，前缀取值在 $c$ 以下的部分本来一致，接下来两列相对应的位置都不小于 $c$。从 $c$ 起照第 15 篇的共同改写构造，把两列剩余部分送到同一串位置。递归地每次在上一段值域的上确界之后，为两个待放区间都留足次序长度，使两端点落在同一位置；$L$ 正则保证每步仍在 $L$ 下。

由第 2 节，$J_q$ 和 $J_{q'}$ 逐点固定 $V_\theta$。故对任意 $x\in V_L$，

$$
J_f(x)\cap V_\theta
=J_q(J_f(x))\cap V_\theta
=J_{q'}(J_{f'}(x))\cap V_\theta
=J_{f'}(x)\cap V_\theta.
$$

于是每个生成元都已经在这个意义下换成了可用 $g$ 值域参数定义的图。

## 57.4　应用运算的有限秩损失

若 $u\simeq_\theta u'$，$v\simeq_\theta v'$，则

$$
u\circ v\simeq_\theta u'\circ v'.
$$

因为对任意 $z$，$u'(z)\cap V_\theta$ 只依赖 $z\cap V_\theta$。这由 $u'(V_\theta)=V_{u'(\theta)}\supseteq V_\theta$ 得到。

若 $\lambda+\omega\le\theta$，$\lambda$ 为极限，还可得

$$
u*v\simeq_\lambda u'*v'.
$$

取 $x\in V_L$，先把输入换成 $z=x\cap V_\lambda$，不影响欲检验的 $V_\lambda$ 内输出。令 $\eta=\lambda+2$，且

$$
Q_v=\{\langle w,y\rangle:w,y\in V_\eta,\ y\in v(w)\}.
$$

由 $v\simeq_\theta v'$，有 $Q_v=Q_{v'}$。又对 $y\in V_\lambda$，

$$
y\in(u*v)(z)
\quad\Longleftrightarrow\quad
\langle z,y\rangle\in u(Q_v).
$$

这是把 $v\restriction V_\eta$ 上的关系定义沿 $u$ 搬运，因 $z,y\in V_{u(\eta)}$。而 $\langle z,y\rangle\in V_\theta$，故右边可把 $u$ 换成 $u'$。再倒用同一等式得到结论。

由于初始高度为 $c+\omega^2$，任意有限表达式都可分配足够多个 $\omega$ 的余量。于是替换所有生成元后，原项 $t$ 与新项 $t'$ 至少满足 $t\simeq_{c+\omega}t'$。

## 57.5　结束证明

若原项的临界点为 $c$，则新项也如此。对每个 $\xi\le c$，图是否移动 $\xi$ 正好看 $\xi$ 是否属于其像，已经由上述等价保留。

但新项 $t'$ 可由 $T$ 和有限多个 $g$ 的值域参数在 $V_L$ 中一阶定义求值。应用步骤需要的有界限制可以用带 $T$ 的替代得到。因而它的临界点也是用这些参数唯一可定义的序数。由 $g$ 对带 $T$ 的结构初等，该序数属于 $g$ 的值域。这与 $c$ 为临界点冲突，证毕。

所以即使另有很强的多行表，允许把所有行的作用用 Laver 应用和复合任意有限次组合，也不会自动包含任何保持这整张表的非平凡新图。这个分隔是生成机制上的命题，不等于两个存在公理之间的一致性严格比较。

## 57.6　对覆盖图可以彻底去掉保表要求

回到第 56 篇第三节的 $R(a,L)$。给定上述整张表，哪怕它不必被覆盖图保持，仍有一个额外参数 $x\in V_L$，任何满足

$$
g(c)=a,\qquad c=\operatorname{crit}(g),\qquad x\in g[V_a]
$$

的 $V_L$ 初等自图，其临界点 $c$ 均不可能是该表经任意有限次应用和复合产生的图的临界点。

第一份参数取第 56 篇的 $(\operatorname{ran} r^\xi\cap a:\xi<a)$。捕获它后，$\xi<c$ 的各行都满足 $r^\xi_c>c$，无需 $g$ 保持表。

第二份参数是一张集合函数 $H$，对 $V_{a+\omega}$ 中的有限模板求值。模板只写运算树、恒等图、行号和下面两种规定下标映射的有限条目。

* 取一个严格增的有界前缀，符合条件时在其后接恒等。
* 给定一个长度 $i$ 的严格增前缀和一个序数 $v$，在 $i+\zeta$ 处接上 $v+\zeta$。

无效模板和给出恒等图的模板填零，其余输出给定表在此模板下产生的图的临界点。每个结果都是小于 $L$ 的序数。由 $L$ 封闭，所有结果在 $L$ 下有统一界，故 $H\in V_L$。

将两份参数合并为 $x$。若有某个有限项临界点为 $c$，执行第 3 至 4 节的替换。其中 $g(c)=a$，所以替换后的所有模板都落在 $V_{a+\omega}$；第一种前缀是 $g(f\restriction c)$，第二种的起点是 $a$。每个条目都在 $g$ 的值域中，整个有限树的编码 $z$ 也在值域中。于是

$$
c=H(z)\in g[V_L],
$$

因为 $H,z$ 同时在值域中。这就是矛盾。这里根本没有要求 $g$ 知道 $H$ 是如何计算的。
