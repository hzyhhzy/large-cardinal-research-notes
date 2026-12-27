# 21　只在第二行检查一次，向较低临界点读出任意输入

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本章只用两行和一个点。它不再要求[已排除的共同塔端点检验](../obstructions/09-tower-point-no.zh-CN.md)。第一行本身的端点集不要求平稳或通过任何测度检验。第二行的端点集也不要求在全高度平稳。

## 21.1　假设

设 $L$ 封闭，给两行 $V_L$ 的初等自图

$$
(k_i:i<L),\qquad (\ell_i:i<L).
$$

每行有各自的共同临界点，分别为 $h<d$。要求

$$
k_i k_j=k_j,\qquad \ell_i\ell_j=\ell_j\qquad(i<j),
\qquad k_d(h)=d.
$$

每张 $\ell_i$ 对带第一行记录谓词的集合语言初等。具体说，这个谓词由所有 $(j,x,k_j(x))$ 组成。记

$$
S=\{i<L:\ell_i(d)=i\},\qquad
U=\{A\subseteq d:d\in\ell_t(A)\}.
$$

这里 $t$ 任取一次。同行吸收保证 $U$ 与这次选择无关。对 $s<t$，有 $\ell_s(A)=\ell_t(A)\cap\ell_s(d)$，故两图给出同样的判断。

只加一个条件

$$
\boxed{\qquad \mu\in S,\qquad S\cap\mu\in\ell_\mu(U)\qquad}
$$

对某个 $\mu<L$ 成立。此处 $S$ 是第二行自己的端点，检验测度也来自第二行。

## 21.2　第二行能在同一个测度上回应

各临界点及其像都是封闭高度。给定 $P\subseteq V_d$，把 $\ell_i$ 对 $i<\mu$ 限制到 $V_\mu$。它们固定 $\mu=\ell_\mu(d)$ 和 $\ell_\mu(P)$，共同临界点为 $d$，端点集是 $S\cap\mu$，属于 $\ell_\mu(U)$。这些限制及其验证都是 $V_L$ 的集合判断。沿 $\ell_\mu$ 把“对这个指定的参数有回应”拉回到 $d$。于是得到[第 20 篇](20-bounded-test.zh-CN.md)的

$$
N(d,U).
$$

此结论在 $V_L$ 中与外部相同。上述拉回没有同时为不同的 $P$ 指定回答。

## 21.3　第一行把所有低处输入放在第二行的临界点上

对任意 $x\in V_d$ 定义

$$
f_x:d\to V_d,\qquad f_x(i)=k_i(x).
$$

每个 $i<d$ 都有 $k_i(d)=d$，因为 $d=k_d(h)$，故值确实在 $V_d$。每个 $\ell_t$ 都固定 $x$，又保持第一行记录。因此对任意 $t<L$ 有

$$
\boxed{\ell_t(f_x)(d)=k_d(x).}
$$

特别地，对每个 $Z\subseteq\mathcal P(h)$，$Z$ 本身属于 $V_d$。以 $z_i=f_Z(i)\cap\mathcal P(i)$ 为地方表，对任何 $A\subseteq d$ 有

$$
\begin{aligned}
A\in\Sigma_U z
&\iff d\in\ell_t(\{i<d:A\cap i\in z_i\})\\
&\iff A\in\ell_t(f_Z)(d)=k_d(Z).
\end{aligned}
$$

最后一步用了 $\ell_t(A)\cap d=A$。于是 $k_d(Z)\in\Gamma_U$。沿 $k_d$ 拉回存在判断，就有某个 $D$ 满足 $N(h,D)$ 及 $Z\in\Gamma_D$。这正是 $P^-(h)$。同一证明把 $\mathcal P(h)$ 换成 $V_{h+1}$，取各输入与 $V_i$ 的交，也成立。

## 21.4　只用同一个被检点覆盖任意高目标

如果直接取 $k_d$，第 3 节的 $x$ 必须在 $V_d$ 中，而且使用 $\ell_\mu$ 的固定像行时需要 $k_d(\theta)+\omega<\mu$。以下把这两项限制同时消去。

在 $V_L$ 中任给 $\theta>h+\omega\cdot 3$ 和 $x\in V_\theta$。取 $j=\ell_s$ 使 $\delta=j(d)>\theta$。因 $j$ 保持第一行记录且固定 $h$，有 $k_\delta(h)=\delta$。同理 $k_\mu(h)=\mu$。于是由同行吸收，$k_d(\mu)=\mu$，特别地 $k_d(d)<\mu$。置 $a=k_\delta$，沿 $j$ 搬运这一不等式，得到

$$
a(\theta)<a(\delta)=j(k_d(d))<j(\mu).
$$

$j(\mu)$ 是封闭高度，故 $a(\theta)+\omega<j(\mu)$。

取 $u>\mu$，写 $\rho=\ell_u(d)$，则 $\rho>\mu$，而 $\ell_i$ 对 $i\le\mu$ 都固定 $\rho$。在 $V_L$ 内取

$$
E=j(\ell_\mu|V_\rho),\qquad
\langle Q_i:i<j(\mu)\rangle
=j(\langle\ell_i|V_\rho:i<\mu\rangle).
$$

原来这些限制均对附加第一行记录截段的 $V_\rho$ 初等。因为 $j$ 也对带该记录的结构初等，$E,Q_i$ 在 $V_{j(\rho)}$ 上保持相应的第一行记录截段。这里搬运的全是集合，无须将 $j$ 当作能作用在外部类上的图。

记 $M=j(\mu)$。由初等性，

$$
\operatorname{crit}(E)=\delta,\qquad E(\delta)=M,\qquad U_E=j(U).
$$

$Q_i$ 的临界点均为 $\delta$，同行吸收，并逐点固定 $E[V_{j(\rho)}]$。端点集是 $j(S\cap\mu)$，因原来的检验而属于 $E(j(U))$。此外 $N(\delta,j(U))$ 由 $N(d,U)$ 沿 $j$ 搬运得到。

由于 $x\in V_\delta$，可在 $\delta$ 上定义 $f(i)=k_i(x)$。每个 $i<\delta$ 的 $k_i$ 固定 $\delta$，故 $f:\delta\to V_\delta$。$E$ 固定 $x$ 且保持第一行记录截段，所以

$$
E(f)(\delta)=k_\delta(x)=a(x).
$$

限制 $E$ 到 $V_{a(\theta)+\omega}$，目标为 $V_{E(a(\theta)+\omega)}$，再把全部 $Q_i$ 限制到 $V_{E(a(\theta))}$。前者的测度及读出不变，后者仍有充分的秩保留所有端点，且固定所需的像。这些见证全部属于 $V_L$。

现在沿 $a$ 拉回整份存在判断。得到

$$
\exists e:V_{\theta+\omega}\to V_\eta\quad
\operatorname{crit}(e)=h,\quad e(h)>\theta+\omega,
\quad N(h,U_e),\quad
\exists f:h\to V_h\ [e(f)(h)=x].
$$

同时具有[第 34 篇](../main/34-self-measure.zh-CN.md)的整条固定像行及其测度条件。故

$$
\boxed{V_L\models Y^\circ_{\rm read}(h).}
$$

这里明确定义 $Y^\circ_{\rm read}$ 为第 34 篇的 $Y^\circ$，每次给目标高度时再给一个任意输入 $x$，要求同一次回答有上述读出。图及其测度可依赖该输入。本结论没有要求其他端点也通过原检验，原先只给的一次检验是连同整段限制一起搬运的。

## 21.5　所得模型

第 3 节给出 $P^-(h)$，第 4 节给出至少一张以 $h$ 为临界点、导出支持测度的真实外来图。见证的图都是 $V_L$ 中的集合，涉及的秩段和测度也是真实的。由[第 20 篇](20-bounded-test.zh-CN.md)得到

$$
\boxed{V_h\models\mathrm{ZF}+\exists r\ F(r).}
$$

这里 $F$ 是[严格分解原则](19-factorisation.zh-CN.md)，包括对任意大有向图的检验。它依次给出较低处的测度预测、可变族预测、单链两图规则及反射棋盘的集合模型。

## 21.6　与几个失败条件的区别

第一，若 $U=k_d(W)$ 来自 $h$ 上某个测度 $W$，把 $Z=W$ 代入第 3 节便有 $U\in\Gamma_U$，违反对角反证。因此第二行的测度不能就是第一行某个低处测度的像。这条检验可以直接筛掉把第二行机械地取为第一行的应用的方案。

第二，上述读出在固定 $d$ 处同时处理 $k_d[V_d]$ 的成员。它没有给出所有 $V_{d+2}$ 成员的读出，尤其不可能读出 $U$ 本身。拉回到 $h$ 处时，独立存在的测度也未被合并。

第三，[共同塔端点反证](../obstructions/09-tower-point-no.zh-CN.md)将读取较早各层的性质沿一个更晚的保记录行送回最小共同点。当前的检验读的是最后一行本身。没有再给一行同时固定这最后一行并通过被检点及最小点。因而不能直接作同一转移。这里未证明当前假设相容。
