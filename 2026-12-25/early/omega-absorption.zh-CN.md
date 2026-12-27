# 可数吸收嵌入列的反证检验

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

本稿研究一个自拟条件。背景是无选择的二阶集合论，集合部分满足 ZF，允许用给定的类列作参数进行分离和替代。每个嵌入都只须对纯集合语言初等。不能假定它对带有原嵌入列作谓词的扩张语言也初等。

假设有一列初等嵌入 $j_n:V\to V$，有共同临界点 $\kappa$，并且

$$
j_m\circ j_n=j_n \quad(m<n<\omega).
$$

原来的加强版还要求在同一 $\kappa$ 处让 $j_0(\kappa)$ 超过任意给定界。以下定理只用一列。本文没有证明原条件矛盾，也没有给出相对一致性证明。

## 1　共同极限

写 $\alpha_n=j_n(\kappa)$、$L=\sup_n\alpha_n$。当 $m<n$ 时，$j_m(\alpha_n)=\alpha_n$，故

$$
\alpha_m=j_m(\kappa)<j_m(\alpha_n)=\alpha_n .
$$

每个 $j_m$ 固定一整条尾序列，因而固定 $L$。外部有 $\operatorname{cf}(L)=\omega$。每个 $\alpha_n$ 都是不可数正则基数，因为 $\kappa$ 是这样的基数，且嵌入初等。$\kappa$ 的正则性来自临界点的标准论证。更强地，$\{X\subseteq\kappa:\kappa\in j_0(X)\}$ 是一个非主的正规 $\kappa$ 完备超滤。

## 2　一列就足以产生原来的交叉模型

**定理 1。** $V_\kappa\prec V_L$，且

$$
V_L\models\mathsf{ZF}+X_\omega(\kappa).
$$

$X_\omega$ 的精确定义见[交叉原则文稿第 1 节](omega-crossing.zh-CN.md)。

每个 $j_n$ 限制到 $V_\kappa$ 都给出 $V_\kappa\prec V_{\alpha_n}$。对 $m<n$，把这一结论中的 $V_\kappa\prec V_{\alpha_n}$ 经 $j_m$ 搬运，得到 $V_{\alpha_m}\prec V_{\alpha_n}$。取并得到所需初等关系。$V_\kappa$ 满足 ZF，因为不存在从 $V_\rho$ 的子集共尾映到 $\kappa$ 的函数，其中 $\rho<\kappa$。否则由正则性将值域递增重编号可得满射，而 $j_0$ 固定所有输入且把满射的目标变大。若替代公理失败，在外部收集输出的秩就得到这样的共尾函数。其余公理由极限秩的封闭性和外部 ZF 给出。

现在取 $V_L$ 内任意挑战 $(\lambda,a,C)$，选择 $m<n<p$ 使 $\lambda<\alpha_m$。记 $g=j_m,\ f=j_n$。先解决它在 $f$ 下的像，即在 $f(\kappa)$ 处、定义域高度 $f(\lambda)$ 的挑战。令

$$
i_0=g\restriction V_{f(\lambda)},\qquad
i_r=f^r\restriction V_{f(\lambda)}\quad(1\le r<\omega).
$$

$g$ 固定 $f(\lambda), f(a),f(\kappa)$。由 $C\subseteq f(C)$ 和闭性知 $\kappa\in f(C)$。共同临界点为 $\kappa$，令 $\nu=g(\kappa)>\lambda$。各目标高度为 $f^{r+1}(\lambda)$，并且

$$
i_{r+1}(\kappa)=i_r(f(\kappa)),\qquad
i_{r+1}(\nu)=f^{r+1}(\nu)>f^{r+1}(\lambda).
$$

关键在于 $f(\alpha_p)=\alpha_p$。所有有限次迭代的目标高度都低于 $\alpha_p$，整列映射的秩也小于 $L$。这就解决了 $L$ 的可数余终性可能造成的困难。最后沿 $f\restriction V_L:V_L\to V_L$ 拉回成功判断。这里没有要求 $f\restriction V_L$ 本身属于 $V_L$。

此外 $V_\kappa$ 认为有无界多个 $X_\omega$ 基数。事实上，对每个 $\xi<\kappa$，在 $V_L$ 中可用 $\kappa$ 见证“有一个大于 $\xi$ 的 $X_\omega$ 基数”，再由初等性拉回。

## 3　吸收等式给出的过渡映射

取任意高的共同不动点 $\theta>L+\omega$，为极限序数。这样的点无界。从足够高的起点反复取严格超过当前值和所有 $j_n$ 在该点的值的序数，做 $\omega$ 步取上确界。每个 $j_n$ 对可数递增序列的上确界连续。

设 $e_n=j_n\restriction V_\theta$，对 $m<n$ 定义

$$
h_{mn}=j_m(e_n).
$$

这里 $e_n$ 是集合，括号内的作用是取集合的像。$h_{mn}:V_\theta\to V_\theta$ 初等，临界点为 $\alpha_m$，把 $\alpha_m$ 送到 $\alpha_n$。对 $m<n<t$ 有

$$
h_{mn}\circ e_m=e_n,\qquad
h_{nt}\circ h_{mn}=h_{mt}.
$$

第一式是在 $x\in V_\theta$ 上计算 $j_m(e_n)(j_m(x))=j_m(j_n(x))$。第二式是把 $h_{nt}\circ e_n=e_t$ 经 $j_m$ 搬运，并使用

$$
j_m(h_{nt})=j_m(j_n(e_t))=h_{nt}.
$$

所以有一个额外的起点 $*$ 和各自然数节点，节点结构全是 $V_\theta$，起点到 $n$ 的映射是 $e_n$，其余过渡为 $h_{mn}$。删去任意有限个节点都不会改变直极限。

## 4　直极限确实良基

下面的最小坏序数论证借鉴了 Schlutzenberg 的 [Reinhardt cardinals and iterates of V，Lemma 3.3–3.4](https://arxiv.org/pdf/2002.01215#page=6)。这里各步来自不同嵌入，需要额外核对尾系统在取像后的变化。

**定理 2。** 第 3 节的集合直极限良基。记其传递坍缩为 $N_\theta$，起点及节点到它的嵌入分别记为 $I,I_n$。则

$$
I=I_n\circ e_n,\qquad I(\kappa)=L,\qquad
V_L\subseteq N_\theta.
$$

**证明。** 先只看各节点的序数部分组成的直极限线序。称某点坏，如果它的严格初段不良序。若存在坏点，起点的像共尾，故存在最小 $\beta<\theta$，使起点的 $\beta$ 在极限中的像坏。共尾性可由 $e_n(\xi+1)>\xi$ 直接看出。

固定任意 $m$，保留起点和所有 $n>m$ 的节点。把这个集合系统经 $j_m$ 搬运。原起点射出的 $e_n$ 变成 $h_{mn}$，以后的 $h_{nt}$ 全部不变。故新系统就是从节点 $m$ 出发的尾系统。由初等性，$j_m(\beta)$ 必是从节点 $m$ 看去的首个坏序数。

现在取原坏点之下的任意一点，在某个节点 $m$ 用 $\xi$ 表示它。必有 $\xi<j_m(\beta)$，故此点的初段良序。一个线序若每一点的严格初段都良序，则整个线序良序。对任意非空子集先取其中一点，再在不超过该点的部分取最小元即可。这与原坏点的定义矛盾。此处没有从不良基性直接抽取可数降链。

一般元素的成员关系由上述序数线序中的秩严格控制，所以整个直极限良基。外延性和各自然映射的初等性由初等直极限得到。取传递坍缩。

从节点 $n$ 出发的以后各步逐点固定 $V_{\alpha_n}$，所以 $I_n$ 也逐点固定它。$I(\kappa)$ 的每个元素可在某个节点 $n$ 表示为 $\xi<e_n(\kappa)=\alpha_n$，坍缩后仍是 $\xi$。反之每个 $\xi<L$ 都能这样出现。于是 $I(\kappa)=L$，同时所有秩小于 $L$ 的集合都在 $N_\theta$ 中。证毕。

## 5　可数共尾序列究竟丢在哪里

由 $I$ 的初等性，$N_\theta$ 认为 $L$ 是不可数正则基数，甚至有正规测度。这里的 $\theta$ 足够高，$V_\theta$ 已能正确检验 $\kappa$ 的这些性质。外部却有 $\operatorname{cf}(L)=\omega$。

**定理 3。** 对任意 $X\subseteq L$，

$$
X\in N_\theta
\quad\Longleftrightarrow\quad
\exists m\ \forall n>m\quad h_{mn}(X)=X.
$$

先证一个更一般的事实。若 $x=I_m(y)$，则对每个 $n>m$，过渡映射的全宇宙扩张 $H_{mn}$ 都固定 $x$。定义

$$
H_{mn}=\bigcup_{\xi\in\mathrm{Ord}} j_m(j_n\restriction V_\xi).
$$

由限制相容性，$H_{mn}$ 在 $V_\theta$ 上就是 $h_{mn}$。它是初等的，因为在无界多个共同不动点 $\rho$ 上它限制成 $V_\rho$ 的初等自嵌入，对任意固定公式可取对该公式正确的共同不动点。具体可交替作公式反射和对整列嵌入取闭包，再取可数上确界。还有

$$
H_{mn}\circ j_m=j_n.
$$

删除节点 $m$ 与 $n$ 之间的节点，把从 $m$ 出发的系统经 $H_{mn}$ 搬运。对 $t>n$，$H_{mn}(h_{mt})=h_{nt}$。对 $n<s<t$，由于 $j_m(h_{st})=j_n(h_{st})=h_{st}$，后继部分也不变。故 $H_{mn}$ 把从 $m$ 出发的系统变成从 $n$ 出发的系统。传递坍缩及其自然映射由系统唯一确定，所以

$$
H_{mn}(x)=I_n(h_{mn}(y))=I_m(y)=x .
$$

对 $x=X\subseteq L$ 即得正向。反之，若有上述稳定性，则

$$
h_{mn}(X\cap\alpha_m)=X\cap\alpha_n .
$$

故 $I_m(X\cap\alpha_m)$ 是 $L$ 的子集，在每个 $\alpha_n$ 以下都与 $X$ 一致，所以等于 $X$。

例如 $A=\{\alpha_n:n<\omega\}$ 不属于 $N_\theta$。若 $h_{mn}(A)=A$，则 $h_{mn}$ 固定 $A$ 的递增枚举，因其序型为 $\omega$，还必须逐项固定。但它把 $\alpha_m$ 送到 $\alpha_n$。

## 6　对反证的限制

每个序数 $\gamma$ 都被某条尾部的全部 $H_{mn}$ 固定，这里可先取 $\theta>\gamma$，此时传递坍缩含有 $\gamma$，再用第 5 节的稳定性。若某个节点 $m$ 的所有后继映射都固定 $\gamma$，则对所有 $m\le r<s$ 也有 $H_{rs}(\gamma)=\gamma$，由复合式在足够高的共同不动点处立刻得到。

因此，不能从有限个序数参数与有限个 $V_L$ 参数在 $V$ 中唯一地定义出一条长度小于 $L$ 的共尾序列。否则选足够晚的 $m$ 使这些参数被所有 $H_{mn}$ 固定，且序列长度小于 $\alpha_m$。于是整条序列被逐项固定。但任何 $\xi\in[\alpha_m,L)$ 都会被某个 $H_{mn}$ 移动，只需取 $\alpha_n>\xi$。这是一个可用于继续反证的具体限制。

甚至再允许一个额外参数也一样。令

$$
\mathcal E=\{B\subseteq L:A\mathbin{\triangle}B\text{ 有限}\}.
$$

对每个 $t>n$，有 $H_{mn}(\alpha_t)=\alpha_t$，因为 $j_m,j_n$ 都固定 $\alpha_t$ 且 $H_{mn}\circ j_m=j_n$。$A$ 的枚举长度为 $\omega$，故 $H_{mn}(A)$ 与 $A$ 仅差有限项，$H_{mn}(\mathcal E)=\mathcal E$。前一段论证于是允许额外使用 $\mathcal E$。特别地，虽然 $\mathcal E$ 非空，且给定 $A$ 后可用有限序数元组将它良序化，但从 $\mathcal E$ 本身和上述参数无法唯一指定其中任何一个成员。否则取那个成员的递增枚举即可。

这个例子也说明为什么定理 3 要求 $X\subseteq L$。$\mathcal E$ 被所有过渡映射固定，却不可能属于传递模型 $N_\theta$，否则其元素 $A$ 也在里面。

目前没有从原条件推出这种可定义的共尾序列。给定类列本身当然能定义一条，但把类列当作额外参数就不能再假定过渡映射固定它。另一方面，若错误地把 $N_\theta$ 换成包含所有 $L$ 的子集的秩段，就会立刻制造出一个虚假的正则性矛盾。
