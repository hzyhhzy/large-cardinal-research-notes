# 交叉嵌入与 Berkeley 基数

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

本文在不假设选择公理的 $\mathsf{ZF}$ 中提出一个候选原则。“交叉 Berkeley 基数”是本文的暂名。下文给出由该原则推出的条件定理，尚无一致性证明。文中的全部嵌入都是集合。$V_\lambda$ 表示秩小于 $\lambda$ 的集合组成的累积层级。

## 1　定义

不可数正则基数 $\kappa$ 称为**交叉 Berkeley 基数**，如果对每个极限序数 $\lambda>\kappa$、每个 $a\in V_\lambda$ 和每个闭无界集 $C\subseteq\kappa$，都有某个极限序数 $\eta$ 和两个初等嵌入

$$
j:V_\lambda\longrightarrow V_\lambda,\qquad
i:V_\lambda\longrightarrow V_\eta
$$

满足

$$
\operatorname{crit}(j)=\operatorname{crit}(i)=\mu\in C,\qquad
j(a)=a,\qquad j(\kappa)=\kappa,
$$

$$
i(\mu)=\kappa,\qquad i(j(\mu))>\lambda .
$$

临界点是被移动的最小序数。所提公理是存在这样的 $\kappa$。把 $\kappa$ 与 $a$ 打包成一个有序对，即可省略显式条件 $j(\kappa)=\kappa$。

令 $\nu=j(\mu)$。两个嵌入的相互位置由下式概括。

$$
\mu<\nu<\kappa=i(\mu)<\lambda<i(\nu)<i(\kappa)<\eta .
$$

同一个 $\mu$ 在第一张图中只能向 $\kappa$ 内部移动。第二张图把 $\mu$ 送到边界 $\kappa$，又把它在第一张图中的像送过原来的整个高度。只要求第一张图固定参数。所有见证都允许依赖于本次的 $\lambda,a,C$。

## 2　足够多的临界点可以反复送到同一个目标

固定一个见证 $\kappa$。记 $S$ 为所有 $\mu<\kappa$ 中满足下述性质的点。对任意大的极限序数 $\theta$ 都能找到一个初等嵌入

$$
i:V_\theta\longrightarrow V_\zeta,\qquad
\operatorname{crit}(i)=\mu,\quad i(\mu)=\kappa ,
$$

其中 $\zeta$ 也是极限序数。“任意大”意指可超过每个预先指定的界。

**引理 1。** 给定传递集 $M\ni\kappa$、闭无界集 $C\subseteq\kappa$ 和任意附加参数，可以在任意高处找到固定 $M,\kappa$ 和这些参数的秩自嵌入，临界点属于 $S\cap C$。特别地，$S$ 平稳。

对每个不在 $S$ 的点，能作为上述定义域的高度都有界。由替代公理，把各点的最小严格上界统一界住即可。将新原则用于超过这个界并能容纳全部参数的高度，所得临界点必在 $S$ 中。将第一张图限制到 $M$，就得到 $M$ 的初等自嵌入。因为 $\mu<\kappa\in M$ 且 $M$ 传递，临界点未变。这里没有同时选择一族嵌入。

## 3　旧原则及其整段迭代都能推出

先回顾[自下标 Berkeley 基数的定义](self-indexed-berkeley.zh-CN.md)。$P_0$ 恒真。$P_{\alpha+1}(\delta)$ 要求 $\delta$ 不可数正则，且任给传递集 $M\ni\delta$ 和闭无界集 $C\subseteq\delta$，都能找到临界点属于 $C$ 并满足 $P_\alpha$ 的初等自嵌入 $M\to M$。非零极限步取交。记

$$
D(\delta)\iff \delta\text{ 不可数正则且 }P_\delta(\delta).
$$

**引理 2。** 若 $\mu\in S$、$\alpha<\mu$，则 $P_\alpha(\kappa)$ 蕴含 $P_\alpha(\mu)$。此外 $D(\kappa)$ 蕴含 $D(\mu)$。

关键是对这套旧性质，可以在充分高的极限秩内正确检验指定实例。具体地说，取要用到的基数界和下标界，考虑界内所有为假的后继步实例。每个因嵌入不存在而失败的实例都有一对反例 $M,C$。把所需反例的最小秩统一界住。其他失败只涉及正则性等有界高度内便能检查的条件。此后在任意更高的极限秩内，对于属于该秩的 $M$，所有 $M\to M$ 的映射及其满足关系都已在内。对下标归纳，真例有见证，假例保留反例。非零极限步直接取交。这个推理只选最小秩。

现取引理 2 所需全部实例的正确高度以上的 $i:V_\theta\to V_\zeta$，其中 $i(\mu)=\kappa$。有 $\zeta\ge\theta$，所以两端都正确。$i$ 固定 $\alpha$。在目标端检验 $P_\alpha(\kappa)$，由初等性拉回即得 $P_\alpha(\mu)$。对 $D$ 的公式也完全相同，此时下标和参数一起移动。

**定理 1。** $\kappa$ 与 $S$ 中的每一点都满足 $D$。

对 $\alpha<\kappa$ 归纳证明 $P_\alpha(\kappa)$。若 $P_\alpha(\kappa)$ 已成立，给定 $M,C$，由引理 1 在 $S\cap C$ 中取临界点 $\mu>\alpha$。引理 2 给出 $P_\alpha(\mu)$，正好完成后继步。极限步和零层直接成立。于是得到 $D(\kappa)$，再用引理 2 即得 $S$ 的结论。

**更强的比较。** 可以把整个自下标构造当成一步，再重复这个步骤。给定性质 $X$，把 $P_0$ 改成 $X$，其余两步照旧，写作 $P^X_\alpha$。定义

$$
D_0(\delta)\equiv\top,\qquad
D_{\xi+1}(\delta)\iff
\delta\text{ 不可数正则且 }P^{D_\xi}_\delta(\delta),
$$

非零极限步令 $D_\lambda=\bigcap_{\xi<\lambda}D_\xi$。于是 $D_1=D$。记 $D^*(\delta)$ 为 $\delta$ 不可数正则且 $D_\delta(\delta)$。

同样的结论对 $D^*$ 成立。固定外层下标界和基数界后，内层只需做到基数界，所有待检验的实例仍组成一个集合。按外层、内层下标的字典序作递归，在每一层的后继检验中仍然只需上述反例秩界。因此引理 2 同样适用于 $D_\xi$ 和 $P^{D_\xi}_\alpha$，使用额外的固定下标时让 $\mu$ 大于这些下标即可。由外层归纳假设 $D_\xi(\kappa)$ 出发，内层重复定理 1 的归纳，得到 $D_{\xi+1}(\kappa)$。做完所有 $\xi<\kappa$，再将 $D^*(\kappa)$ 拉回到每个 $\mu\in S$。

## 4　交叉条件使目标基数自己成为临界点

**定理 2。** 对每个序数 $b>\kappa$，都存在极限序数 $\sigma>b$ 和初等自嵌入

$$
e:V_\sigma\longrightarrow V_\sigma,\qquad
\operatorname{crit}(e)=\kappa,\qquad e(\kappa)>b .
$$

取极限序数 $b<\tau<\lambda$。在定义中令 $a=\tau$，于是 $j(\tau)=\tau$。先把 $j$ 限制到 $V_\tau$ 得到 $h$，它本身是 $V_\lambda$ 中的元素。现在可取

$$
\sigma=i(\tau),\qquad e=i(h).
$$

初等性给出 $\operatorname{crit}(e)=i(\mu)=\kappa$，以及

$$
e(\kappa)=i(h(\mu))=i(j(\mu))>\lambda>b .
$$

这是定义中最后一个不等式的用途。不能直接写 $i(j)$，因为整张 $j$ 的图未必在 $i$ 的定义域里。这里得到的是任意高的集合秩上的嵌入，没有把它们拼成一个 $V\to V$ 的类嵌入。

称 $\delta$ 可扩展，若对任意 $\xi>\delta$，存在 $\upsilon$ 和初等嵌入 $u:V_\xi\to V_\upsilon$，其临界点为 $\delta$，且 $u(\delta)>\xi$。

**推论。** $\kappa$ 和 $S$ 中的每一点均可扩展。对 $\kappa$，把定理 2 的 $e$ 限制到 $V_\xi$ 即可。对 $\mu\in S$，先取定义域高于 $\xi$ 的 $i$，再取定义域高于 $i(\xi)$ 且把 $\kappa$ 送过 $\xi$ 的 $e$。复合 $(e\circ i)\restriction V_\xi$ 的临界点为 $\mu$，目标为 $V_{e(i(\xi))}$，并将 $\mu$ 送到 $e(\kappa)>\xi$。

## 5　一个严格的一致性强度下界

**定理 3。** 新原则推出

$$
V_\kappa\models\mathsf{ZF}+
\text{“有无界多个同时满足 }D^*\text{ 且可扩展的基数”}.
$$

先证 $V_\kappa\models\mathsf{ZF}$。不存在从某个 $V_\rho$ 的子集到 $\kappa$ 的满射，其中 $\rho<\kappa$。否则用引理 1 固定这个满射，并让临界点 $\mu$ 大于 $\rho$。$\mu$ 的任一原像被逐点固定，故其函数值也应固定，矛盾。由正则性，也不存在从该子集共尾映到 $\kappa$ 的函数，否则可将共尾值域按递增次序重新编号成 $\kappa$。若 $V_\kappa$ 违反替代公理，利用集合结构的满足关系，在外部收集输出的秩即得到这种共尾函数。其余公理由极限秩的封闭性和外部 ZF 得到。

对 $\mu\in S$，$D^*(\mu)$ 向下传给 $V_\kappa$。按两重下标归纳，任何模型内的挑战 $M,C$ 在外部得到的自嵌入仍在模型内，临界点所需的低层性质由归纳假设给出。

可扩展性要另外证明。给定 $\mu<\xi<\kappa$，由第 4 节在外部取一个可扩展性见证。再由定理 2 取一个 $e$ 使 $e(\kappa)$ 高到能容纳整个见证和相关秩。于是 $V_{e(\kappa)}$ 满足“对 $\mu,\xi$ 存在这样的见证”。由于 $e\restriction V_\kappa:V_\kappa\to V_{e(\kappa)}$ 初等且固定 $\mu,\xi$，原来的 $V_\kappa$ 也满足这句话。最后用 $S$ 无界。

特别地，令 $T=\mathsf{ZF}+$“有无界多个同时满足 $D^*$ 且可扩展的基数”。新理论证明 $T$ 有传递集模型，因而证明 $\operatorname{Con}(T)$。若 $T$ 一致，则由第二不完备定理，$T$ 不能反过来证明这个新原则。这个分离比只和“存在一个 $D$”作比较更强。

## 6　反证检查

- 若把第二个嵌入也限制成原高度上的自嵌入，则 $i(j(\mu))>\lambda$ 立即不可能。这里允许第二个目标高度变化。
- 若要求两个嵌入都固定 $\kappa$，则 $\mu<\kappa=i(\mu)$ 与单调性冲突。只有 $j$ 需要固定 $\kappa$。
- 若额外要求 $i,j$ 在 $\mu$ 处交换，则 $i(j(\mu))=j(i(\mu))=j(\kappa)=\kappa$，与定义冲突。这里的两个作用次序刻意不同。
- 取最小新见证 $\kappa$ 时，不能把第 3 节的正确性引理直接用于新原则。新原则一次成功见证中的目标 $V_\eta$ 没有预定的高度上界。即使 $V_\zeta$ 包含给定的挑战，也可能没有容纳相应目标秩。旧原则的每次成功见证都只是给定集合上的自映射，因而没有这个问题。

### 最小见证强迫目标秩在何处误判

假设 $\kappa$ 是最小的新见证。对每个不可数正则 $\rho<\kappa$，令 $b(\rho)$ 是新原则在 $\rho$ 处首次出现失败挑战的定义域高度。其余位置填 $0$。

**第一步。** 对每个 $\rho<\kappa$ 有 $b(\rho)<\kappa$。先注意对参数都在 $V_\kappa$ 中的单个挑战，是否有成功见证在 $V_\kappa$ 与外部之间绝对。若外部有见证，用定理 2 把 $\kappa$ 送到整个见证之上，再由初等性拉回 $V_\kappa$，如同第 5 节。逆向是因为给定的两个集合映射是否满足要求有绝对的检验。

现在对一个外部失败的挑战，同样用定理 2 把 $\kappa$ 送到足以容纳该挑战的高度。即使那里只有部分可能的目标秩，它仍看得见这个挑战的失败，因外部都没有成功见证。于是 $V_\kappa$ 也看到 $\rho$ 有失败挑战。由前一段，这个小挑战确实在外部失败。故 $b(\rho)<\kappa$。

**第二步。** 取任意高的极限 $\lambda>\kappa$，使 $V_\lambda$ 包含 $\kappa$ 处每个定义域高度低于 $\lambda$ 的挑战的某个成功见证。这样的 $\lambda$ 无界。对每个高度界，只需给界内所有挑战取成功见证的最小秩的共同严格上界，由任意起点迭代这个上界函数并严格增加，取 $\omega$ 步上确界即可。没有同时选取具体见证。

令 $C$ 为 $b$ 在 $\kappa$ 上的闭合点集，选择定义中的参数使 $j$ 固定 $C$。因为 $\mu\in C$，也有 $j(\mu)\in C$，故 $b(\mu)<j(\mu)$。$V_\lambda$ 正确看到 $\mu$ 在 $b(\mu)$ 处有失败挑战。施行 $i$，$V_\eta$ 便认为 $\kappa$ 在 $i(b(\mu))$ 处有失败挑战。而对于高度小于 $\lambda$ 的挑战，第二步开头的闭合条件使其成功见证都已在 $V_\lambda$ 内，故也在 $V_\eta$ 内。于是

$$
\boxed{\lambda\le i(b(\mu))<i(j(\mu))<i(\kappa)<\eta .}
$$

这个失败在外部不会成立。$V_\eta$ 缺少解决该挑战所需的高度。若能证明同样的见证可以让 $V_\eta$ 对 $\kappa$ 处所有高度小于 $i(j(\mu))$ 的挑战都看到成功，就会推出矛盾。定义没有要求目标秩具有这种正确性。

这些检查没有给出相对一致性上界。也没有据此判定它与其他所有无选择大基数的大小关系。
