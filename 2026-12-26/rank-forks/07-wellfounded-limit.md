# 07　良基直接极限、最终常值和精确等式 $J(\kappa)=\theta$

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [06](06-cofinal-indiscernibles.md)。本篇在 ZF 中令 $\delta$ 是最小 rank Berkeley，事先按该文 §5 固定反例表。高度 $Z$ 取得比 [04](04-hod-slices.md) 的所有统一表都高，要求图对固定它们。$u:V_{Z+\omega}\to V_{Z+\omega}$，$Q=u\restriction V_Z$，$q_n=u^n(Q)$，$\kappa_n=u^n(\kappa)$，$c_n=u^n(\operatorname{crit}u)$。写 $c=c_0$。本篇特别区分初始图和最终常值两种取像，相关的全局迭代比较见[Reinhardt 第 14 篇](../reinhardt/14-all-iterates-and-inaccessibility.md)。

## 1　直接极限良基

令 $q_{n,m}=q_{m-1}\circ\cdots\circ q_n$，$q_{n,n}$ 是恒等。对沿这些映射的 $V_Z$ 直接极限，存在传递塌缩 $M$，记各层到 $M$ 的嵌入为 $J_n$，写 $J=J_0$。

只需检查序数的直接极限良基。用 $(n,\alpha)$ 表示第 $n$ 层的一个序数，两个位置的比较在同一后续层做。对每层 $n$，令 $W_n\subseteq Z$ 为其下方在极限序数序中良基的那些位置，即考察该位置的严格前段。计算时只需 $n$ 起的尾部系统。编码为 $\omega\times Z$ 上的预序后，关于任意子集、前段及良基性的测试在 $V_{Z+\omega}$ 中绝对。$u$ 把该尾部系统相对重新编号后送到下一条尾部，故

$$
 u(W_n)=W_{n+1}.
$$

若有非良基前段，则第 0 层也有，因为它的像在极限序数序中共尾。后者由 $q_{0,n}(\alpha)\ge\alpha$ 得出。令 $\beta_n=\min(Z\setminus W_n)$，则

$$
 \beta_n=u^n(\beta_0),\qquad q_n(\beta_n)=\beta_{n+1}.
$$

各层的最小坏点因而代表同一极限点。任何严格较小的极限点都有良基前段，由比较发生的那个后续层即可看出。于是这个最小坏点本身也有良基前段。确实，它的前段中有任意非空子集时，先取其中一个元素，再在其下方的良基前段中找最小元，若下方无该子集的元素则原元素最小。这与定义矛盾。若全部前段良基，同一论证也给出整个序数序良基。没有用到选择一条下降链的原则。

任意集合位置附上其秩的极限序数位置，沿成员关系严格下降，故整个直接极限良基。初等性按公式归纳检验，将任意有限组参数送到共同后续层即可。这也给出外延性，故可取良基塌缩。

## 2　最终常值

若 $a\in V_Z$ 最终被 $q_n$ 固定，令

$$
 I(a)=J_n(a)\quad(n\text{ 充分大}).
$$

每个序数 $\alpha<Z$ 都有这个值，见 [06 §2](06-cofinal-indiscernibles.md)。对任意有限组这样的参数，$I$ 在它们上面保持和反映 $V_Z$ 对 $M$ 的真值，因为可以同时选足够晚的一层。这并未把 $I$ 定义到任意 $V_Z$ 成员上。

有

$$
 J(c)=\delta,\qquad I\restriction\delta=\mathrm{id},\qquad
 I(\delta)=J(\delta)>\delta .
 \tag{1}
$$

因为 $\sup_n c_n=\delta$，且 $q_n$ 的临界点为 $c_n$。$J(c)$ 的每个前驱在某层由小于 $c_n$ 的序数代表，之后一直不动，反之每个 $\alpha<\delta$ 都如此出现。相同的按秩归纳也给出 $I$ 逐点固定 $V_\delta$。最后 $q_n$ 都固定 $\delta$，所以 $I(\delta)=J(\delta)$。

## 3　从低作用的尾部计算所有 $I(\gamma)$，$\gamma<\theta$

记

$$
 a_n=q_n\restriction B\in X,\quad a=a_0,\quad
 x=[\langle a_n:n<\omega\rangle]_{\rm tail}.
$$

这里两条 $X$ 值的 $\omega$ 序列若分别去掉有限个初项后相同，就属于同一个尾等价类。$x$ 是这个等价类的整个集合。$a_{n+1}=a_n^+(a_n)$，因为 $q_n(q_n\restriction B)$ 的计算可在 $V_Z$ 内完成，而

$$
 u^n\big(Q(Q\restriction B)\big)=u^{n+1}(Q\restriction B).
$$

因此 $x\in\mathrm{OD}_a$。对 $m\ge n$ 有 $q_n(a_m)=a_{m+1}$，只要将 $a_m=u^n(a_{m-n})$ 代入。于是每个 $q_n$ 固定 $x$。$r_n$ 与 $q_n$ 在 $X$ 上相同，故也固定 $x$。

**断言。** $I\restriction\theta\in N_x=\mathrm{HOD}_x$，且 $I[\theta]\subseteq\theta$。

固定 $\gamma<\theta$。对每个 $n$ 用 $a_n$ 和 [01](01-od-coding.md) 的 $\pi_\gamma$ 形成

$$
 Y_n=\pi_\gamma[a_n^+[X]]\subseteq\gamma.
$$

若 $Y_n$ 的序型是 $\gamma$，令 $g_n$ 是其递增枚举，否则填 $\gamma$ 上的恒等。充分晚的 $n$ 有 $q_n(\gamma)=\gamma$，因而 $g_n=q_n\restriction\gamma$，见 [02 §4](02-separated-pair.md)。$g_n$ 系统的直接极限序型恰为 $I(\gamma)$，因为从任一充分晚的层起，这个子系统在序数直接极限中恰好给出 $J_n(\gamma)$ 以下所有位置。删去有限初项不改变直接极限。这一算法用 $x$ 的任意代表都给同一结果，故可在 $\mathrm{OD}_x$ 中统一计算整个 $I\restriction\theta$。

该序型是 $\omega\times\gamma$ 的 $\mathrm{OD}_x$ 部分满射像。将 $\pi_\gamma$ 用在第二坐标，连同自然数打包进 $X$，得 $\mathrm{OD}_a$ 的 $X$ 上部分满射。由 $\theta$ 的定义和 [01 §1](01-od-coding.md)，序型小于 $\theta$。序数函数的图满足遗传性，断言得证。

## 4　临界高度和像高

有精确等式

$$
 \boxed{J(\kappa)=\sup I[\theta]=\theta,\qquad I(\theta)=J(\theta)>\theta.}
 \tag{2}
$$

任意 $\gamma<\theta$ 充分晚时有 $\gamma<\kappa_n$，故 $I(\gamma)<J_n(\kappa_n)=J(\kappa)$。反之任取 $\beta<J(\kappa)$，在某层 $n$ 写为 $J_n(\xi)$，$\xi<\kappa_n$。由 [06 (2)](06-cofinal-indiscernibles.md)，

$$
 q_n(\xi)=r_n(\xi)<\kappa_n.
$$

此处保留的是原本的界 $\kappa_n$，因为 $r_n$ 固定它。又由 [06 (5)](06-cofinal-indiscernibles.md)，此后各 $q_m$，$m>n$，均固定 $\kappa_n$。故

$$
 \beta=J_{n+1}(q_n(\xi))<J_{n+1}(\kappa_n)=I(\kappa_n).
$$

所以左方两个上确界相等。第 3 节表明 $I$ 是从 $\theta$ 到自身的严格递增映射，因而 $\sup I[\theta]=\theta$。$q_n$ 均固定 $\theta$，所以 $I(\theta)=J(\theta)>J(\kappa)$。

$\mathrm{cf}^V(\theta)=\omega$，但 $M$ 认为 $\theta$ 是正则基数，因为 $J(\kappa)=\theta$。同理 $M$ 认为 $\delta=J(c)$ 正则。这给出两处共尾性变化。

## 5　与第 06 篇的相对超滤

若 $A\subseteq\theta$ 最终被 $q_n$ 固定，则

$$
 \forall^\infty n\ \kappa_n\in A\quad\Longleftrightarrow\quad
 \theta\in I(A).
$$

在任意充分晚的一层比较 $J_n(\kappa_n)$ 和 $J_n(A)$ 即可。因此 [06](06-cofinal-indiscernibles.md) 的正则序列在所有最终固定的集合上恰好给出以 $\theta$ 为种子的判定。尤其适用于 $\mathrm{OD}(V_\delta)$ 的 $\theta$ 的子集。

对 $N_x=\mathrm{HOD}_x$ 中所有 $\theta$ 的子集，也可在选图时统一保证上述结论。为避免预先点名 $x$，将第 3 节从任意图代码 $a\in X$ 生成尾等价类的运算做成一张 OD 集合表，失败输入统一填默认值。对所有可能的尾等价类 $y$，把 $\mathcal P(\theta)\cap N_y$ 按各自首个定义代码统一枚举，下标合取一个序数上界。令两图固定这些表。每个 $A\in\mathcal P(\theta)\cap N_x$ 由 $x$ 和一个序数下标恢复，故最终被 $q_n$ 和 $r_n$ 同时固定。对 $\theta$ 的有限次幂上的关系同样处理。

进一步，允许在 [06 (3)](06-cofinal-indiscernibles.md) 的结构中将 $x$ 作为额外常元，有界真值表仍属 $\mathrm{OD}(X)$，因为 $x\in\mathrm{OD}_a$，而 $a\in X$。两图都固定 $x$。所以该稿正规性和 (1) 的证明也覆盖 $N_x$ 中的序列，甚至可覆盖定义时同时准用 $x$ 和 $B$ 成员的序列，需预先统一枚举相应关系。此处仍未说明整个超滤属于 $N_x$。
