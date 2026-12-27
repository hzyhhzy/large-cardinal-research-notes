# 05　从同迹分歧对提取临界点恰为 $\kappa$ 的比较映射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [04](04-hod-slices.md) 的图对 $d,e$ 及其对单参数 HOD 的限制。记

$$
 s=d\restriction V_b=e\restriction V_b,\qquad
 s'=d(s)=e(s),\qquad S=N_s,\quad S'=N_{s'}\subseteq S .
$$

$S,S'$ 均满足 ZFC。下面的交性质允许在较大的 $S$ 中任取短列。测量的集合先只来自一个初等子结构，因而还没有 $\mathcal P(\kappa)^S$ 上的正规测度。

## 1　取有界结构

$V_\kappa^S\prec V_\theta^S$，且 $\kappa,\theta$ 在 $S$ 中强不可达。$V_\theta^S$ 中没有最大的强不可达基数。否则该最大基数可无参定义，按初等性它低于 $\kappa$，但 $\kappa$ 本身在 $V_\theta^S$ 中强不可达。取 $S$ 中一个强不可达基数 $\chi$，使 $\kappa<\chi<\theta$。记

$$
 W=V_\chi^S,\qquad M=V_{d(\chi)}^{S'},\qquad R=V_{e(\chi)}^{S'} .
$$

由 [04 §2](04-hod-slices.md)，$D=d\restriction W:W\to M$ 和 $E=e\restriction W:W\to R$ 是 $S$ 中的初等嵌入。三个结构都满足 ZFC。对 $A\in W$、$A\subseteq\kappa$ 有

$$
 D(A)=E(A)\cap\kappa. \tag{1}
$$

事实上对每个 $\alpha<\kappa$，$A\cap\alpha$ 是 $\mathrm{OD}_s$ 的短表，由 [01 §4](01-od-coding.md) 及 $D(\alpha)=E(\alpha)$，有 $D(A)\cap D(\alpha)=E(A)\cap D(\alpha)$。$D[\kappa]$ 在 $\kappa$ 中共尾，故得 (1)。同样结论适用于 $\kappa$ 的任意有限次幂，只需先限制到 $\alpha$ 的有限次幂，再用规范良序编码。

## 2　比较映射

在 $S$ 中令

$$
 H=\{D(F)(a):F\in W,\ F\text{ 为定义域恰是 }\kappa\text{ 的函数},\ a<\kappa\}.
$$

这个表示允许合并有限个参数。在 $W$ 中固定从 $\kappa$ 到 $\kappa^n$ 的规范双射，$n>0$。因 $D(\kappa)=\kappa$，$D$ 将它送到 $M$ 的相应双射。也可直接允许以 $\kappa^n$ 作定义域。常函数和恒等函数表明 $D[W]\subseteq H$，$\kappa\cup\{\kappa\}\subseteq H$。又 $W$ 中有 $\kappa\to V_\kappa^S$ 的满射，故 $V_\kappa^{S'}\subseteq H$。

有 $H\prec M$。给定一个含有限个上述参数的存在公式，在 $W$ 中对每组输入作见证选择，若没有见证就取默认值。该函数属于 $W$，因为 $W\models\mathrm{ZFC}$，每次只用固定的一条公式。沿 $D$ 取像后在对应输入上得到所需见证。

令

$$
 i:H\to R,\qquad i(D(F)(a))=E(F)(a). \tag{2}
$$

这是 $S$ 中一张良定义的初等嵌入。对任意固定公式，把它在 $W$ 中关于一组函数值的真值集做成 $\kappa^n$ 的子集。由 (1) 的多元形式，它的两个像在 $\kappa^n$ 中相同。取等号公式即给良定义性，其余公式给初等性。特别地 $i\circ D=E$。恒等函数表明 $i$ 逐点固定 $\kappa$ 以下的序数，且 $i(\kappa)=L>\kappa$。又 $i$ 逐点固定 $V_\kappa^{S'}$，因为这个秩段是 $H$ 的传递子集，目标也在同一个 $S'$ 中，可按秩归纳。将 $H$ 传递坍缩后，(2) 就给出临界点为 $\kappa$ 的初等嵌入。

## 3　派生超滤的短列交性质

令

$$
 \mathcal A=H\cap\mathcal P(\kappa),\qquad
 \mathcal U=\{A\in\mathcal A:\kappa\in i(A)\}.
$$

$\mathcal U\in S$，是布尔代数 $\mathcal A$ 上的非主超滤，包含其中每个 club。对 $H$ 中在超滤大集上回归的函数 $f$，有 $i(f)(\kappa)=\alpha<\kappa$，于是 $\{\xi<\kappa:f(\xi)=\alpha\}\in\mathcal U$。这里允许把函数在小集上补齐。再有

$$
 \forall\gamma<\kappa\quad
 \forall\langle A_j:j<\gamma\rangle\in S\quad
 \left[(\forall j<\gamma\ A_j\in\mathcal U)
 \ \Longrightarrow\ \bigcap_{j<\gamma} A_j\ne\varnothing\right]. \tag{3}
$$

证明时固定这样一列。在 $S$ 中选 $A_j=D(F_j)(a_j)$ 的表示，$a_j<\kappa$，并令 $F_j:\kappa\to\mathcal P(\kappa)^W$。最后这个值域要求可通过把不合格的值换成空集实现。$\vec F=\langle F_j:j<\gamma\rangle\in W$，因为 $\chi>\kappa$ 强不可达，这些函数秩一致有界。取 $\beta<\kappa$ 严格大于全部 $a_j$。在 $R$ 中令

$$
 Z=\{(u,v)\in E(\gamma)\times\beta:\kappa\in E(\vec F)(u)(v)\}.
$$

$E(\gamma)=D(\gamma)<\kappa$，故 $Z\in V_\kappa^{S'}$，从而 $Z\in H$ 且 $i(Z)=Z$。每个 $(D(j),a_j)$ 都属于 $Z$。在 $R$ 中有某个 $\xi<L$ 同时属于 $E(\vec F)(u)(v)$ 的全部这些 $Z$ 项，取 $\xi=\kappa$ 即可。由 $i(D(\vec F))=E(\vec F)$ 和 $i(\kappa)=L$，向 $H$ 反射得到某个 $\xi<\kappa$ 同时属于每个 $D(\vec F)(u)(v)$，$(u,v)\in Z$。尤其 $\xi$ 属于所有 $A_j$，证明 (3)。

给定任意 $\nu<\kappa$，同一证明可加上 $\xi>\nu$，故上述交无界。若交本身属于 $\mathcal A$，则它必属于 $\mathcal U$，否则把补集加到原列即违反 (3)。一般没有证明整个列或它的交属于 $H$。

## 4　有多少集合可测

记 $\lambda=(\kappa^+)^S$。有

$$
 D(\lambda)=(\kappa^+)^{S'}\le\lambda\le D(\lambda).
$$

中间的不等式因为 $S'\subseteq S$，故 $\lambda$ 仍是 $S'$ 中的基数。于是三者相等。$D[\lambda]$ 无界于 $\lambda$。对任意 $\zeta<\lambda$，找 $\eta<\lambda$ 使 $\zeta<D(\eta)$，取 $W$ 中的满射 $\kappa\to\eta$，便有 $\zeta\in H$。所以 $\lambda\subseteq H$。

若另有 $S\models 2^\kappa=\kappa^+$，则 $W$ 中有从 $\lambda$ 到 $\mathcal P(\kappa)^S$ 的满射，沿 $D$ 取像知 $\mathcal A=\mathcal P(\kappa)^{S'}$。这时 (3) 给出 $S$ 中对 $S'$ 的一个 $\kappa$ 完备超滤，正规性是相对于 $S'$ 中的回归函数，因为函数图也可编码成 $\kappa$ 的子集。这里只给条件结论，尚未证明 GCH。即使在此条件下，$\mathcal U$ 也只已知属于 $S$，未必属于 $S'$。

与 [02](02-separated-pair.md) 的外界弱正规超滤 $U$ 的关系是

$$
 U\cap\mathcal P(\kappa)^S
   =\{A\in\mathcal P(\kappa)^S:D(A)\in\mathcal U\}.
$$

它直接来自 $i\circ D=E$。若将 $S$ 中一列的各项逐个取 $D$ 像，得到的只是整列之像中 $D[\gamma]$ 位置上的项。因而 (3) 还不能推出 $U\cap S$ 对 $S$ 中的任意短列完备。
