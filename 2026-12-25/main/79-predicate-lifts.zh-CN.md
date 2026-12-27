# 79　向任意高度提升时的两个界

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

本篇与 [X₂](../extensions/88-crossed-heights.zh-CN.md) 是并行思路。只在 ZF 下作条件推导。封闭高度指不可数正则 $\lambda$，且从较低任一 $V_\xi$ 的子集到 $\lambda$ 的函数都有界像。

## 1. 一个看起来很强的方案

记 $Q(\lambda)$ 为如下条件。$\lambda$ 封闭，给定 $P\subseteq V_\lambda$、闭无界集 $C\subseteq\lambda$ 和 $\theta>\lambda+\omega$，存在

$$
t:V_\theta\longrightarrow V_\theta,\qquad
\operatorname{crit}(t)\in C,\qquad t(\lambda)=\lambda,\quad t(P)=P
$$

初等。也可要求另外固定任意有限多个域内的序数。这里只给一个低处谓词，不给高秩参数。

**上下界。** 沿用[第 80 篇](../extensions/80-predicate-window.zh-CN.md)的 $R$，

$$
R(\lambda)+\lambda\text{ extendible}\quad\Longrightarrow\quad
Q(\lambda)\quad\Longrightarrow\quad R(\lambda).
$$

第一箭头的结论允许附加上述有限个序数。因而这项看似跨越任意高处的条件已经被前一批方案覆盖。

右箭头只需限制到 $V_\lambda$。左箭头取保持 $P,C$ 的 $u:V_\lambda\to V_\lambda$，使临界点在 $C$。给定 $\theta$，取临界点为 $\lambda$ 的秩段间嵌入 $f$，其源高于 $\theta+\omega$，$H=f(\lambda)$ 高于源。定义应用尾项 $u_r=u^r\cdot u$，这里点乘表示对有界截段作像再取并，幂是普通复合。于是 $f(u_r)$ 是 $f(u)$ 的相同尾项。按照[第 86 篇第二节](../extensions/86-orbits-collapse.zh-CN.md)，取足够大的有限 $r$ 就能使 $f(u_r)$ 固定 $\theta,\lambda$ 和额外的有限个序数。因 $u_r$ 保持 $P$，$f(u_r)$ 在 $V_\lambda$ 上与 $u_r$ 一致且固定 $\lambda$，故固定 $P$。其临界点 $u^r(\operatorname{crit}(u))$ 属于 $C$。最后把该图限制到 $V_\theta$。

## 2. 低处参数与一枚种子能实现的全部序数

保留 $R(\lambda)+\lambda$ extendible。下文只用 $Q$ 的有限标记形式、一个高处外图和由它得到的小覆盖。令

$$
\mathcal W=\{D:D\text{ 是 }\lambda\text{ 上的超滤且 }{}^\lambda\lambda/D\text{ 良序}\},
\quad o(D)=\operatorname{otp}({}^\lambda\lambda/D),
\qquad K=\sup_{D\in\mathcal W}o(D).
$$

这里没有对 $D$ 附加 $\lambda$ 完备性。商按模 $D$ 的严格大小排列。

**给定 $\gamma<K$，长度 $\mu<\lambda$ 的任一序数列 $\langle a_i:i<\mu\rangle$，只要所有 $a_i\le\gamma$，就可以在 $Q$ 的同时逐项固定这列。** 实际还可以同时固定另外给出的有限多个序数。允许先把目标高度取得任意高，再固定原高度，最后限制。

取 $D\in\mathcal W$ 且 $o(D)>\gamma$。对每个 $i$ 令 $Y_i$ 为所有在该商中具有编号 $a_i$ 的函数的集合。不能假定存在选择函数，但有某个 $\xi<\lambda$ 及一张定义域为 $V_\xi$ 的某个子集的函数 $g$，其值域与每个 $Y_i$ 相交，并且值域含于 $Y=\bigcup_{i<\mu}Y_i$。

为证此点，取源高于全部有关对象的秩段嵌入 $p$，临界点 $\lambda$，把 $\lambda$ 送得高于源。在目标中以 $p\restriction Y$ 为所需函数，域 $Y$ 的秩严格小于 $p(\lambda)$，像与每个 $p(Y_i)$ 相交。该限制图属于目标，因为 $p(Y)$ 已在目标中且有足够有限余量。下标小于临界点，故沿 $p$ 拉回得到断言。这里不必从各交中统一取点。

将 $g$ 编成 $V_\lambda$ 上的三元关系，保存自变量及函数图上的输入、输出。把它并到原挑战 $P$，并要求临界点超过 $\xi,\mu$，同时用一个额外序数参数固定 $D$ 在[第 63 篇](63-countable-test.zh-CN.md)的比较秩 $\rho(D)$。该篇第三节保证整张超滤 $D$ 固定。每个 $g(z)$ 也固定，因 $z\in V_\xi$ 逐点不动。每个 $a_i$ 现由某个 $g(z)$ 在以 $D$ 取商后的编号定义，故全部固定。

## 3. 精确截点

对一个序数 $\alpha$，考虑命题

> 每个从 $\omega$ 到 $\alpha$ 的序列都可以由任意高处的初等自图逐项固定，同时保持 $\lambda$ 不动、临界点小于 $\lambda$。

**这条命题首次失败的序数恰好是 $K$。** 而且

$$
\boxed{\quad \operatorname{cf}(K)=\omega,\qquad
K=\sup\{o(D):D\in\mathcal W,\ D\text{ 为 }\lambda\text{ 完备}\}.\quad}
$$

低于 $K$ 的情形由第 2 节直接得到。对另一方向，取临界点为 $\lambda$ 的高秩段间嵌入 $p$，令 $H=p(\lambda)$ 更高于源，源可事先超过 $K$ 及所需全部计算。$H$ 封闭。令

$$
D_\beta=\{A\subseteq\lambda:\beta\in p(A)\},\qquad
s_0=\lambda,\qquad s_{n+1}=\rho(D_{s_n}).
$$

这些 $D_\beta$ 都是 $\lambda$ 完备的，属于 $\mathcal W$，因为 $[g]\mapsto p(g)(\beta)$ 保序嵌入序数。而且

$$
s_{n+1}\le o(D_{s_n})\le K.
$$

前一不等式来自第 63 篇第二节。固定 $D$ 后，每个真前驱在模 $D$ 的函数商中有一个临时编号，严格尊重前驱之间的比较。沿这些前驱作良基归纳，其实际秩不超过临时编号，故 $\rho(D)\le o(D)$。另由主超滤，$\lambda\le K$。

任何充分高的图只要固定 $\lambda$ 及每个 $s_n$，就固定每个 $D_{s_n}$。这被第 63 篇第四、五节排除。把 $s_n=K$ 的各项换成零，得列 $b:\omega\to K$。任何充分高的图只要固定 $\lambda$，就因 $K$ 的唯一定义而固定 $K$，所以同时固定 $b$ 仍不可能。

若这些 $b_n$ 有一个小于 $K$ 的共同上界，就能用第 2 节固定这一列，矛盾。因而 $K$ 是极限，$b_n$ 在其中共尾。$\lambda$ 和任意有限多个序数都可同时固定，所以 $K>\lambda$。去掉首项后余下的非零项仍共尾于 $K$，给出 $\lambda$ 完备商的等式。

这个证明还表明，没有任何 $D\in\mathcal W$ 能取到 $o(D)=K$。否则直接用这个 $D$ 对 $b$ 重做第 2 节的小覆盖就会矛盾。所以原列其实逐项小于 $K$。证明用不到各层的正则性，也不要求先把每个超滤表示成 $p$ 的种子。
