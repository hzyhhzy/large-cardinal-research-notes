# 03　外界真值表、内模型秩段及任意可定义谓词

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZF 中设 $\delta$ 是 rank Berkeley。取极限 $b>\delta$，令

$$
 B=V_b,\quad X=V_{b+1},\quad N=\mathrm{HOD}(B),\quad
 B_\alpha=V_\alpha^N,\quad
 \theta=\min\{\eta:\text{没有 OD 部分满射 }X\rightharpoonup\eta\}.
$$

这里 $\mathrm{OD}(X)$ 允许一个 $X$ 成员及有限个序数，$\mathrm{OD}(B)$ 类似。$N$ 是传递 ZF 内模型。它由一个固定公式定义，$B$ 传递，其每个成员遗传地允许作参数。因此在 $N$ 中作分离、替代及取内部幂集的结果可用原参数和 $N$ 的定义在外界唯一指定，所有成员仍在 $N$ 中。用相同理由可核对其余公理。

本稿把[交叉核查 第一篇](../cross-checks/rank/01-local-theory.md)的有界参数分歧表排除掉，并把[交叉核查 第二篇](../cross-checks/rank/02-inner-reflection.md)所反射的结构换成**外界**秩段。依赖[01 的短表引理](01-od-coding.md)和[02 的分歧图对](02-separated-pair.md)，二者均有独立证明。

## 1　结论

称 $G(\rho)$ 表示下列三项同时成立。

1. $b<\rho<\theta$，且 $\rho$ 在外界是正则基数。
2. 对每个 $\eta<\rho$，外界没有 $B_\eta\to\rho$ 的共尾函数。
3. $B_\rho\prec B_\theta$，且 $B_\rho\models\mathrm{ZF}$。

给定任意序数 $\tau$，在 $\theta$ 中无界多的 $\kappa$ 满足 $G(\kappa)$，并且对每个 $A\subseteq B_\kappa$ 属于 $\mathrm{OD}(X)$，**在外界平稳多**的 $\rho<\kappa$ 满足 $G(\rho)$ 及

$$
 (V_{\rho+\omega+t},\in,\rho,A\cap B_\rho)
 \equiv_{B_\rho}
 (V_{\kappa+\omega+t},\in,\kappa,A)
 \qquad(t=\tau\text{ 或 }t<\rho).
 \tag{1}
$$

下标表示同时允许来自 $B_\rho$ 的所有有限元组作参数。特别地，所有 $\rho$ 以下的序数和 $V_b$ 成员可以混用。$A$ 可以在 $N$ 之外，例如定义时用到了某个不在 $N$ 中的 $X$ 成员。

对由 $\kappa$、$B_\kappa$ 中有限参数、一个 $X$ 成员和预先选定常元，在下文高结构中唯一指定的 $A$，反射集实际在同一个外界弱正规超滤 $U$ 中。对一般 $A\in\mathrm{OD}(X)$，下面只给平稳性。

## 2　先在 $\theta$ 以下建立统一覆盖

$\theta$ 的定义排除从 $X$ 共尾映入 $\theta$ 的 $\mathrm{OD}(X)$ 部分函数，见 [02 §2](02-separated-pair.md)。尤其任意 $\alpha<\theta$ 上的 $\mathrm{OD}(X)$ 序数列若值小于 $\theta$，则在 $\theta$ 内有界，因为可以先复合统一的 $\pi_\alpha:X\rightharpoonup\alpha$。若 $\alpha,\beta<\theta$，则 $\alpha\cdot\beta<\theta$，将 $\pi_\alpha,\pi_\beta$ 与有序对输入合并即可。这里不假设 $\theta$ 在外界是初始序数或正则。

递归得到一张 OD 表

$$
 \langle(\alpha_\eta,F_\eta):\eta<\theta\rangle,\quad
 \alpha_\eta<\theta,\quad
 F_\eta:\alpha_\eta\times B\rightharpoonup B_\eta
 \ \text{为部分满射}.
 \tag{2}
$$

每个阶段，取最早可用的宽度和 OD 映射代码。零层平凡。后继阶段利用

$$
 Z\in B_{\eta+1}\quad\Longrightarrow\quad
 F_\eta^{-1}[Z]\subseteq\alpha_\eta\times B,\quad
 F_\eta^{-1}[Z]\in\mathrm{HOD}(B).
$$

[01 §4](01-od-coding.md)给出这些子集的一张 $\beta\times B$ 覆盖，$\beta<\theta$。沿 $F_\eta$ 取逐点像就得到所求覆盖，必要时只保留输出在 $B_{\eta+1}$ 的项。极限阶段 $\eta<\theta$ 时，先前宽度由某个 $\beta<\theta$ 界住，用 $\beta\cdot\eta$ 即足。这一递归不需要同时选取任何未良序化的对象。

由 (2)，每个 $B_\eta$ 都是 $X$ 的 OD 部分满射像，因为 $B\subseteq X$ 且 $\pi_{\alpha_\eta}$ 已给定。有限元组和公式号也有同样覆盖。因此对给定 $\eta<\theta$，考虑 $B_\theta$ 中以 $B_\eta$ 有限元组为参数的所有有见证的存在公式。它们各有首个见证层号，全部层号都被一个 $W(\eta)<\theta$ 严格界住。否则便有从 $X$ 共尾映入 $\theta$ 的 OD 部分函数。用集合结构的满足关系可取 $W$ 为 OD 的函数。

此外，$\Theta(B)$ 即 $B$ 的最小非部分满射像，满足 $\Theta(B)<\theta$。因为在 $X$ 中可编码 $B$ 的子集上的预良序并取其长度，这给出到 $\Theta(B)$ 的 OD 部分满射。

## 3　固定高结构和选择分歧对

在 $\mathcal P(B_\theta)$ 中，全部属于 $\mathrm{OD}(X)$ 的成员可由一张 OD 部分函数

$$
 P:\Gamma\times X\rightharpoonup\mathcal P(B_\theta)
$$

枚举。$\Gamma$ 是某个序数，无需小于 $\theta$。按每个输出最早可用的定义代码分组，即可由替代得到所需的序数界。

取极限 $\zeta$ 足够高，记 $M$ 为 $V_\zeta$ 扩充下列固定常元所得的结构。常元包括 $b,\delta,\theta,\tau$、$\langle B_\eta:\eta\le\theta\rangle$、(2) 的表、$W,\Gamma,P$。要在 $M$ 内正确判断 $G(\eta)$、相关的 club、式 (1) 中所需的集合满足性及反射集的平稳性，只需留足余量。所有所涉高度先由 $\theta,\tau$ 及各常元秩界住。也可以把这些判定直接写成 OD 的集合表，另收入常元。

用 [02](02-separated-pair.md) 取固定 $M$ 及每个上述对象、域高比 $\zeta$ 充分高的 $d,e$，分歧点为 $\kappa$，并要求 $\kappa>\Theta(B)$ 及任意给定的 $\theta$ 以下起始界。此处没有用到 $d,e$ 固定某个任意选取的 $X$ 成员。两图在 $X$ 上同作用。

若 $F:\theta\to\theta$ 被两图固定，$i<\kappa$，则

$$
 d(F(i))=F(d(i))=F(e(i))=e(F(i)).
$$

由共同像的精确形状，$F(i)<\kappa$。特别地

$$
 \forall\eta<\kappa\quad \alpha_\eta,W(\eta)<\kappa.
 \tag{3}
$$

由 $\Theta(B)<\kappa$ 和 $\kappa$ 外界正则，每张 $B\to\kappa$ 部分函数都有界。否则其像序型至少是 $\kappa$。因此每个 $\alpha_\eta\times B$ 上到 $\kappa$ 的部分函数都有界，逐个 $B$ 切片取上界即可。由 (2) 得 $G(\kappa)$ 第 2 条。在 $N$ 内这给出 $B_\kappa\models\mathrm{ZF}$，收集或替代由最小见证秩有界得出，幂集完备由取内部秩段得出。又 $W$ 给出的界和 (3) 由 Tarski–Vaught 判据推出 $B_\kappa\prec B_\theta$。这样 $G(\kappa)$ 成立。

最后，$d,e$ 在 $B_\kappa$ 上同作用。对任一 $z\in B_\kappa$，写 $z=F_\eta(i,y)$，$\eta<\kappa,i<\alpha_\eta,y\in B$。两图对右边各输入作用相同，并固定 (2)。

## 4　带一个额外参数的外界真值表

任取 $x\in X$ 和 $\eta<\kappa$。把 $(M,\kappa,x)$ 对 $B_\eta$ 中全部有限参数的真值表记作 $T_\eta(x)$。这张表在 $\mathrm{OD}(X)$ 中，即使它未必属于 $N$。我们有

$$
 d(T_\eta(x))=e(T_\eta(x)). \tag{4}
$$

为此沿 $F_\eta$ 把参数拉回到 $(\alpha_\eta\times B)^{<\omega}$，未定义的输入全部记作否。将公式号和所有 $B$ 输入用一个 $B$ 成员编码，用序数 $\beta<\kappa$ 枚举所有有限序数输入。可以取按最大坐标、长度、字典序的规范枚举，空元组先列，序型至多有 $\max(\omega,|\alpha_\eta|)$ 这么多元素，故严格小于外界不可数初始序数 $\kappa$。这样得到 $\beta\to X$ 的真值表，属于 $\mathrm{OD}(X)$。沿两图取像后它们相同，由 [01 (2)](01-od-coding.md) 得出。枚举法、$B$ 输入编码和 $F_\eta$ 也被两图送到相同对象，沿部分满射把原真值表恢复即得 (4)。

令 $\bar x=d(x)=e(x)$。左右像表分别是 $(M,\kappa,\bar x)$ 和 $(M,L,\bar x)$ 在全部 $B_{d(\eta)}$ 参数上的真值表。因 $d[\kappa]$ 共尾于 $\kappa$，取遍 $\eta$ 得

$$
 (M,\kappa,\bar x)\equiv_{B_\kappa}(M,L,\bar x).
 \tag{5}
$$

注意此处的 $\bar x$ 取遍 $d[X]$，未声称取遍 $X$。

## 5　先证超滤反射，再去除高定义参数

记 $S(\eta,A)$ 为所有满足 $G(\rho)$ 及 (1) 的 $\rho<\eta$ 的集合，式 (1) 的右端用 $\eta$ 替换 $\kappa$。

先设 $A\subseteq B_\kappa$ 是在 $M$ 中由 $\kappa,x,\vec p$ 唯一指定的，其中 $x\in X$，$\vec p$ 来自 $B_\kappa$。在 $d,e$ 作用后参数分别是 $\kappa,\bar x,d(\vec p)$ 和 $L,\bar x,d(\vec p)$。由 (5) 逐个检查所有 $B_\kappa$ 成员的从属关系得到

$$
 e(A)\cap B_\kappa=d(A).
$$

再对式 (1) 的每条局部满足断言使用 (5)，其中 $\tau$ 已在 $M$ 的常元里，$t<\kappa$ 可作低参数。故 $\kappa\in S(L,e(A))$，它就是 $e(S(\kappa,A))$ 的成员。因此

$$
 S(\kappa,A)\in U.
$$

一般情形若存在 $A\in\mathrm{OD}(X)$ 使 $S(\kappa,A)$ 不平稳，取最小的 $i<\Gamma$，使某个 $x\in X$ 的 $P(i,x)$ 是这样的反例。固定一个成功的 $x$ 即可。在 $M$ 中用 $\kappa,x$ 就能唯一恢复这个反例，先算出最小 $i$ 再求值。于是上一段给出它的反射集属于 $U$，违反 $U$ 延伸外界 club 滤子。这里不需要为反例选择一个可定义的 club。

证明对所有 $A\in\mathrm{OD}(X)$ 得到的是外界平稳性。一般没有说明同一超滤含有所有这类反射集。也未证明 $N$ 满足 rank Berkeley，更没有证明原假设不一致。
