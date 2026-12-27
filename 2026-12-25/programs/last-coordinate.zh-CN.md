# 用全局反复末项截断关键列历史

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本文记录一个对[第二点计数](../main/89-rank-count-comparison.zh-CN.md)的简化，并说明最短的三点方案究竟缺在哪里。假定最小 rank Berkeley 基数 $\delta$ 存在，取[序数预测](../obstructions/31-ordinal-prediction.zh-CN.md)的 $f$。只取所有充分高且共尾性为 $\omega_1$ 的位置 $\beta$，改成别的预先固定且可被图识别的无限正则共尾性也可。两个不同位置间有足够的有限秩余量。起始界可用原来被固定的 $h$ 或其他共同被固定的序数。以下都在 ZF。

每个位置有非空的合格图集

$$
t:V_{\beta+\omega}\longrightarrow V_{\beta+\omega},
\qquad
b=\operatorname{crit}(t)=f(\beta),\qquad
t(\beta)=\beta,\quad t(\delta)=\delta,\quad t(f\restriction\beta)=f\restriction\beta.
$$

只要求在前史中认出更低位置的图，相关满足关系都绝对。起始界取得足够高，所有图的关键列都共尾于 $\delta$。可添加关于本位置所有合格图的可定义筛选条件，前提是每个位置仍有合格代表。

## 1. 三点递归

每个被选代表给出 $(b,x=t(b),z=t(x))$。某个 $z$ 在无界多位置出现。取此性质的最小 $z=C$，它存在由替代公理。对 $z\le C$ 写

$$
D_z=\sup\{\alpha+1:\text{在 }\alpha\text{ 有末项小于 }z\text{ 的标签}\}.
$$

这里位置不必首个起始高度以上全有标签。$z\le C$ 时上述类全是集合。当 $\beta\ge D_C$，由 $\beta$ 的前史算出的 $D_w$ 对 $w\le C$ 均正确。

对 $w<C$，令 $F_w(v)$ 为位置 $\alpha\ge D_w$ 中出现末两点 $(v,w)$ 的不同位置数，以顺序型计。每个值是集合序数。上标 $\beta$ 表示只取 $\beta$ 以前位置构造 $D,F$。若 $\beta\ge D_z$，则 $D_z^\beta=D_z$ 且 $F_w^\beta=F_w$ 对 $w<z$ 成立。末项 $C$ 对应至少一个 $x<C$ 使 $F_C(x)$ 是真类长度。

给定 $z\le C,x<z$，设 $\beta$ 在相应位置的枚举中下标 $i$，从零开始。取见证 $b,t$，则

$$
t(F_b)=F_x,\qquad
t(F_x)=F_z^\beta,\qquad
\boxed{i=t(F_x(b))}.
$$

确实 $b,x<z$，所以前史中的两个源值都已稳定。令 $s=t\cdot t$，则 $s(x)=z$，$\operatorname{crit}(s)=x$，同样

$$
s(F_x)=F_z^\beta,\qquad i=s(F_x)(x).
$$

这两式适用于所有出现下标，含末次出现。它们不声称任一给定 $b$ 都能实现所有下标。

位置间隔足以从前史直接取得集合上的内在序型。对于应用图 $s$ 在 $V_{\beta+\omega}$ 顶层使用初等性时，可改用 $t(t\restriction V_{\beta+n})$，取充分大的固定有限 $n$，因为各处都在低层的集合上计算。

## 2. 可直接推出的限制

* 若 $i<x$，必有 $i<b$ 且 $F_x(b)=i$。理由是 $t$ 的像跳过 $[b,x)$。若 $i=x+\eta$ 且 $\eta<x$，则 $\eta<b$ 且 $F_x(b)=b+\eta$。
* 只要 $i<x$，$F_x^{-1}\{i\}$ 对临界点 $x$ 上由 $s$ 导出的正规测度为大集。更一般地，若 $\varphi$ 是在该段绝对的固定定义，其他参数被 $s$ 固定，则 $i\ge\varphi(x)$ 推出 $\{u<x:F_x(u)\ge\varphi(u)\}$ 对该测度为大集。各处的测度可以不同。
* 令 $Y_\beta$ 为 $[D_z,\beta)$ 中末项 $z$ 所有可能的倒数第二项，$X_x$ 为末项 $x$ 的全局相应集合。则 $Y_\beta=t(X_x)$，特别

  $$
  x\in Y_\beta\ \Longleftrightarrow\ b\in X_x .
  $$

  因此最早一次出现的 $(x,z)$ 若来自 $b$，以后任何同样的 $(x,z)$ 都不再能来自这个 $b$。同理若 $i<b$，以后重复的 $(x,z)$ 也不能来自这个 $b$，因为 $F_x(b)=i$ 已被固定。
* 若一个 $(x,z)$ 已在某个段后被反复实现，则在这些出现位置取 $b_\iota$ 组成序列。任一后继位置的 $b$ 都严格大于前一次出现该对时的 $b$。前一个下标在当前合格图下固定，前一位置的临界点因此固定。除非选择规则允许同一位置有多个临界点，这不涉及代表的选择。

## 3. 必须避免的误推

这里 $(x,z)$ 的第一项是原三元组的第二个点。忘掉第一点 $b$ 才能把 $x$ 看作 $t$ 的点像。若 $e$ 是后面同一 $(x,z)$ 的图，记 $d=\operatorname{crit}(e)$，只能由 $x\in e(X_x)$ 推出 $d\in X_x$，不能改成 $b\in X_x$。同样，当 $i$ 是任意大 ordinal，$F_x(b)$ 是固定序数仍然允许 $t(F_x(b))$ 任意大。不能从表面递归的严格下降得出只需有限层的统一界。

若把标签改为四点 $b,a=t(b),A=t^2(b),C=t^3(b)$，可在某个最小标签重现处取 $u=(t\cdot t)\cdot t$，以及 $r=e(u)$ 与 $s=t\cdot u$。当两代表前三个像均相同且临界点相同，有

$$
r(a)=s(a)=C,\qquad\operatorname{crit}(r)=\operatorname{crit}(s)=a.
$$

于是可只看末项为 $a$ 的更早四元组。其两个较早像全低于 $a$。但在第一次完整重现以前得到的是从这些较早位置到小元组集的互不交非空族，次序型未必小于 $a$。在没有选择公理时尤其不能任意挑出跨位置的代表。只要不能同时控制 $r,s$ 在这一次序型上的取值，论证仍未封闭。
