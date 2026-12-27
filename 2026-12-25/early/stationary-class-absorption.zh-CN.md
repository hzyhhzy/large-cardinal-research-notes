# 平稳类吸收原则的反证检验

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

背景是无选择的二阶集合论。集合部分满足 ZF，允许以给定类族为参数作分离、替代及初等类概括。每张图只要求对纯集合语言初等。以下是自拟条件的必要后果，尚未证明矛盾或相对一致性。

## 1　假设

有一个由全体序数下标的初等嵌入族 $j_i:V\to V$，共同临界点为 $\kappa$。写 $a_i=j_i(\kappa)$，要求

$$
j_i\circ j_t=j_t\quad(i<t),\qquad
S=\{i:a_i=i\}\text{ 与每个闭无界序数类相交}.
$$

各 $a_i$ 是不可数正则基数。由 $j_i(a_t)=a_t$ 得 $a_i<a_t$。以下大部分推导只用真类长度和至少一个自下标终点。平稳性用来推出关于不连续点的结论。

## 2　跳跃高度上的局部族可以延拓到全宇宙

采用[自下标文稿](self-indexed-absorption.zh-CN.md)的过渡映射。对 $i<t$ 令

$$
H_{it}=\bigcup_{\rho\in\mathrm{Ord}} j_i(j_t\restriction V_\rho).
$$

集合映射的限制相容，定义域高度无界。这里有

$$
V_{a_i}\prec V_{a_t}\prec V .
$$

第一步由 $V_\kappa\prec V_{a_t}$ 经 $j_i$ 搬运得到，第二步由整条初等链的并是 $V$ 得到。故每个 $H_{it}$ 初等，在任意高的 $V_{a_q}$（$q>t$）上直接使用 $j_i(j_t\restriction V_{a_q})$ 即可。对真类的初等性逐个公式理解。

由自下标文稿第 3 节的计算，

$$
\operatorname{crit}(H_{it})=a_i,\quad H_{it}(a_i)=a_t,\quad
H_{it}\circ j_i=j_t,\quad H_{tu}\circ H_{it}=H_{iu}\quad(i<t<u).
$$

它们还固定所有 $a_q$，$q>t$。

**延拓定理。** 设 $e:V_{a_i}\to V_{a_i}$ 是任意初等嵌入。令 $e_i=e$，$e_t=H_{it}(e)$（$t>i$）。则

$$
\widehat e=\bigcup_{t\ge i}e_t:V\longrightarrow V
$$

是初等嵌入。事实上，$H_{tu}(e_t)=e_u$，且 $H_{tu}$ 逐点固定 $V_{a_t}$。对 $x\in V_{a_t}$，$e_t(x)$ 也在 $V_{a_t}$，所以 $e_u(x)=e_t(x)$。最后用初等链即可。

同理，长度小于 $a_i$ 的局部族可同时延拓。下标、临界点和各个第一像都小于 $a_i$，故吸收等式及自下标终点均保留。过渡图已经指定了相容扩张，不用选择公理。

## 3　同一个最小值出现在所有足够高的跳跃处

取 $\delta=\min S$。固定 $\kappa,\delta$。对极限高度 $\theta>\delta+\omega$，定义 $b(\theta)$ 为在 $V_\theta$ 上满足下列条件的集合族中最小的 $e_0(\kappa)$。

$$
\begin{gathered}
e_r:V_\theta\to V_\theta\text{ 初等}\quad(r\le\delta),\qquad
\operatorname{crit}(e_r)=\kappa,\\
e_r\circ e_s=e_s\quad(r<s\le\delta),\qquad
e_\delta(\kappa)=\delta,\qquad r<e_r(\kappa)\quad(r<\delta).
\end{gathered}
$$

没有见证时填零，其他高度也填零。这是由 $\kappa,\delta$ 定义的一阶类函数。对每个 $i>\delta$ 都有 $a_i>\delta+\omega$ 且 $b(a_i)>0$，因为原族的前 $\delta+1$ 张图都固定 $a_i$。

**定理。** 有同一个 $\beta$ 使得

$$
\kappa<\beta<a_0,\qquad b(a_i)=\beta\quad(i>\delta).
$$

对 $\delta<i<t$，$H_{it}$ 固定 $\kappa,\delta$ 和 $b(a_i)<\delta$，并把 $a_i$ 送到 $a_t$，故两处取值相同。又 $H_{01}$ 固定 $\kappa,\delta,a_i$，却把 $a_0$ 送到 $a_1$。因此 $b(a_i)$ 不可能是 $a_0$，而原族限制已给出 $b(a_i)\le a_0$。

在任意一个这样的 $a_i$ 处取到最小值，再用第 2 节延拓，得到全宇宙上的族

$$
B_r:V\to V\quad(r\le\delta),\qquad
B_0(\kappa)=\beta,\qquad B_\delta(\kappa)=\delta.
$$

所以这一步的确在全宇宙上降低了第一跳。它保留到 $\delta$ 为止的自下标结构，没有产生一条新的真类长度的吸收族。

## 4　压低之后必然发生的跳跃

令 $c_r=B_r(\kappa)$，对 $0<r<\delta$ 定义

$$
G_r=\bigcup_{\rho\in\mathrm{Ord}} B_0(B_r\restriction V_\rho).
$$

各 $G_r$ 初等。可在 $B_r$ 任意高的序数不动点处检验，因这些点也被 $B_0$ 固定。对于给定公式，可交替向上取公式反射高度和超过当前 $B_r$ 像的高度，取可数上确界，得到同时满足这两项要求的高度。

这些图满足

$$
\operatorname{crit}(G_r)=\beta,\quad
G_r(\beta)=c_r,\quad G_r(\kappa)=\kappa,\quad G_r(\delta)=\delta .
$$

最后一式用到了 $r<\delta$。并且 $G_r\circ G_s=G_s$（$0<r<s<\delta$），可在任意高的共同不动点上对原吸收式施行 $B_0$ 得到。

令 $T=\{\theta:b(\theta)=\beta\}$。$T$ 包含 $S$ 的一个尾部，故平稳。对每个 $\theta\in T$ 和 $0<r<\delta$，

$$
b(G_r(\theta))=G_r(b(\theta))=c_r>\beta .
$$

所以 $G_r$ 移动 $T$ 的每个元素，各 $G_r$ 将 $T$ 的逐点像送到两两不相交的取值类中。

**更精确地**，对 $t\ge i$ 有 $G_r[a_t]\subseteq a_t$，方括号表示逐点像。由 $G_r\circ B_0=B_r$ 及序数单调性，对任意 $\xi<a_t$ 有

$$
G_r(\xi)\le G_r(B_0(\xi))=B_r(\xi)<a_t.
$$

于是

$$
\boxed{\sup G_r[a_t]=a_t<G_r(a_t)<a_{t+1}.}
$$

这给出一整族具有共同平稳不连续点的嵌入。对任意 $t\ge i$，还有 $a_t<G_r(a_t)<G_s(a_t)$（$0<r<s<\delta$），因为 $G_r$ 固定 $G_s(a_t)$。

## 5　排除两条看似直接的反证

**取闭包点。** 对全宇宙自嵌入 $G$，类 $\{\alpha:G[\alpha]\subseteq\alpha\}$ 闭无界。但闭包只给出 $\sup G[\alpha]=\alpha$（对极限 $\alpha$）。若 $\alpha$ 是可数余终性，初等性确实会再给出 $G(\alpha)=\alpha$。这里的 $a_t$ 都是不可数正则基数，不能使用那一步。

**重复同样的延拓。** 上述 $B$ 若固定任何一个足够高的原跳跃高度，就能再做下降。实际上连 $B_\delta$ 单独固定这样的高度也不可能。若 $B_\delta(a_t)=a_t$，由最后一张图支配所有前图，此时 $B_0,B_1$ 均固定 $a_t$，故 $G_1$ 也固定 $a_t$，与第 4 节矛盾。延拓保证 $B_r[a_t]\subseteq a_t$，没有保证 $B_r(a_t)=a_t$。

## 6　可另行检验的超滤条件

取 $G=G_1$，$\lambda=a_t$，$t\ge i$。在 $\lambda$ 上定义

$$
W_\lambda=\{X\subseteq\lambda:\lambda\in G(X)\}.
$$

由 $\sup G[\lambda]=\lambda<G(\lambda)$ 可知 $W_\lambda$ 是 $\beta$ 完备超滤，包含所有尾段，每个成员均与 $\lambda$ 等势。将 $b$ 限制到 $\lambda$，则

$$
G(b\restriction\lambda)(\lambda)=b(\lambda)=\beta.
$$

因此 $W_\lambda$ 集中在 $b(\xi)<\beta$ 的点上。把 $b(\xi)\ge\beta$ 时的函数值换成零，得到 $p:\lambda\to\beta$，则

$$
p_*(W_\lambda)=\{X\subseteq\beta:\beta\in G(X)\}.
$$

右边是与 $t$ 无关的正规测度。这也说明 $W_\lambda$ 不是 $\beta^+$ 完备的，不能直接把它当作 $\lambda$ 上的正规测度。

截至本次推导，原假设的矛盾性仍未解决。新的具体问题是，能否排除第 4 节中同时具有吸收关系、共同平稳不连续点和统一的一阶取值函数的嵌入族。
