# 135　任意给出的一列图可共用一个严格秩

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇沿用[第 134 篇](134-stratified-constructible-products.zh-CN.md)的内模型和局部乘积。这里得到一个固定参数同时支持许多图。仍在 $T_{\rm ord}$ 内，假设 $X=\mathcal P(\delta)$ 有 $\Theta(X)$。

## 一　定理

可在递归时把每个 $\theta_i$ 取成无限初始序数，仍严格大于该步所有规定的界。序数的 Hartogs 数存在，因而做得到。记

$$
\Lambda_a=\sup_{i<a}\theta_i .
$$

给定一列实际自图 $\langle v_\xi:\xi<\sigma\rangle$，每个都满足第 134 篇第二节的取值与传递要求。它们的传递域可以不同，但须共同包含所涉及的全部序数子集和所有截段运算，尤其包括 $B$ 及 $B\restriction i$ 这些尚待构造的参数。由于每个 $B$ 只是一组序数子集，这一要求可在选图以前一次提出。

若 $\sigma\le\Lambda_a$，则存在一个适用于 $a$ 的 $B$，使每个 $\xi<\sigma$ 都有

$$
 E=v_\xi(D)\ne D\quad\Longrightarrow\quad
 R_B(D)<R_B(E)
 \tag{1}
$$

这里 $D$ 为图可以正确作用的 $a$ 上超滤，相关乘积比较须为良序。另外要求

$$
 \{i<a:\xi<\theta_i\}\in E .
 \tag{2}
$$

因此 $E$ 包含所有尾段就足够。若 $\sigma\le\theta_0$，对 $E$ 无需这条附加要求。特别是对任意给出的一张图或者可数列图都无须 (2)。

## 二　构造

递归构造 $B_i\subseteq\omega\times\theta_i$。设已有 $B\restriction i$。只考虑 $\xi<\sigma$ 且 $\xi<\theta_i$ 的图，称这些指标在本层有效。将其分成移动 $i$ 与固定 $i$ 两种。

任选通常由序数运算定义的有限元组编码，把有限多个 $\theta_i$ 以下的序数打包为一个 $\theta_i$ 以下的序数，编码和解码均在所用内模型中正确。以下的分行、子列和真假标记都可这样打包。

在第零行 $Z_0\subseteq\theta_i$ 记录有效指标以及下列数据，以 $\xi$ 作为标签。

* 对每个有效 $\xi$，记录 $v_\xi(B\restriction i)\restriction i$。这个对象恰好是 $v_\xi(B)\restriction i$，不论 $B$ 如何继续。
* 若 $v_\xi(i)>i$，还记录 $v_\xi(B\restriction i)(i)$ 及

  $$
  C_i^\xi=\{v_\xi(g)(i):g\in P_i(B\restriction i)\}.
  $$

  前一项恰好是将来的 $v_\xi(B)(i)$。后一项序型小于 $\theta_i$。若 $v_\xi(i)=i$，令 $C_i^\xi=\varnothing$ 并记录固定标记。

若 $Z_n\subseteq\theta_i$ 已定义，则在 $Z_{n+1}$ 中对每个固定 $i$ 的有效 $\xi$ 记录整个 $v_\xi(Z_n)$，仍用 $\xi$ 作标签。由于 $v_\xi(\theta_i)=\theta_i$，这些记录可以编码在 $\theta_i$ 内。取 $B_i$ 的各行为 $Z_n$。此时对于固定 $i$ 的有效 $\xi$，$v_\xi(B)(i)=v_\xi(B_i)$ 的第 $n$ 行正是 $v_\xi(Z_n)$，可由 $B_i$ 的下一行读出。这个可数递归只涉及下一行对**已经写成**的那一行取像，不构成自指。

依此完成 $B$。整个构造无须选择，只对已经给出的图使用替代。若需要 $B$ 同时扩张一列预定参数，可在初始行增加额外记录，后续各行仍按同一过程生成。

## 三　验证

固定 $\xi$，记它开始有效的首层为 $u$。给定 $f\in P_a(B)$，当 $i\ge u$ 时定义

$$
\ell(i)=\operatorname{otp}(C_i^\xi),\qquad
F_f(i)=\operatorname{otp}\big(C_i^\xi\cap v_\xi(f)(i)\big).
$$

当 $i<u$ 时把两者置零。对 $j\le u$，两者的 $j$ 长截段当然在 $N_j(B\restriction j)$ 中。对 $u<j\le a$，从 $B\restriction j$ 可以读出整个 $v_\xi(B)\restriction j$，包括最早的 $u$ 项，因为这些较早项在第 $u$ 层的第零行已有记录。还可读出 $u\le i<j$ 的全部 $C_i^\xi$。故如第 134 篇，

$$
F_f,\ell\in P_a(B).
$$

在 $E$ 里，$i$ 几乎处处满足 $v_\xi(i)>i$ 及 $i\ge u$，所以 $F_f(i)<\ell(i)$ 几乎处处。比较集计算给出从 $P_a(B)/D$ 到 $P_a(B)/E$ 的保序嵌入，像严格低于 $[\ell]_E$。这就是 (1)。

## 四　用途与限度

若有一串超滤 $D_0,D_1,\ldots$ 及一列实际给出的上述图，满足 $v_n(D_{n+1})=D_n\ne D_{n+1}$，则在同一个 $B$ 下得到严格下降的序数列，矛盾。更一般地，任何这类已编号关系图中，全部箭头都严格提高同一个小于 $H(\tau_a)$ 的序数。对给定图族的全部适用超滤可以同时使用这个结论。不是先为一个超滤选参数，再为下一超滤重新选择。

然而外部选好的这一个 $B$ 未必被 $v_\xi$ 固定。事实上构造中只保证各 $v_\xi(B)$ 的相应部分能在以 $B$ 为底集的内模型中读出。不能据此断言 $v_\xi(R_B(D))=R_B(v_\xi(D))$。同样，收集为每条需求提供一批见证，不保证提供编号良好的代表列。取全体图后也未证明有一个共同 $B$。
