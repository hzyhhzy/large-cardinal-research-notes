# 种子测度的 Fubini 交换与可数完备超滤子的精确下降

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [12](12-limit-cover.md)、[13](13-trace-extensions.md) 的 $M=L(X),P=M_\omega,G=P[J_\omega],\theta=\Theta_X^M$。本文另用 [iterations 03](../iterations/03-prikry-presentation.md) 的首次极限 Prikry 表示及它所用的 [Schlutzenberg，Theorem 4.4](https://arxiv.org/pdf/2006.01077#page=26)。先陈述这一表示提供的输入以分清具体依赖。

## 1　初始数据和结论

在 $G$ 中记

$$
          q=\widehat J_\omega:G\to G_1,\qquad
          G_1=P[J_{\omega+1}]\subseteq G,\qquad
          a=J_\omega|V_{\lambda_*}^{P}.
$$

$q$ 是由种子 $a$ 给出的超幂。按 iterations 03 把种子超滤子限于它的一个大集 $Z\subseteq X_*$，记为 $Q$，即

$$
               D\in Q\iff a\in q(D),\qquad D\subseteq Z,\ D\in G.
$$

每个 $G_1$ 元素有形式 $q(F)(a)$，$F$ 为 $G$ 中定义在 $Z$ 上的函数。以下只用 $Q$ 的这些性质。

* $Q$ 可数完备。$Z$ 上有关系 $\prec$，每个固定 $y$ 满足 $Q$-几乎所有 $z$ 有 $y\prec z$。当 $F:Z^{<\omega}\to Q$ 在 $G$ 中时，

$$
      \{z\in Z:\forall t\in Z^{<\omega}\
         [(\forall y\in\operatorname{ran}t\ y\prec z)\Rightarrow z\in F(t)]\}
                     \in Q .                                      \tag{1}
$$

  合法有限序列指任一较早项都 $\prec$ 每个较晚项，不假定关系传递。
* 强迫条件 $(r,D)$ 用合法有限序列和一个 $Q$ 大尾集。延长只从原尾集加新项，仍须合法，并缩小尾集。有 $G$-泛型序列 $\vec x=(x_n:n<\omega)\in M$ 给 $M=G[\vec x]$。对每个 $D\in\mathcal P^G(Z)$，

$$
                    D\in Q\iff\forall^\infty n\ x_n\in D.           \tag{2}
$$

* $G,P,G_1$ 对 $X_*$ 的幂集一致。第一步和它的一次移位都用 [Schlutzenberg，Theorem 4.2](https://arxiv.org/pdf/2006.01077#page=20)。

原始 $X$ 时直接用所引 03。对 [主稿 12](../main/12-determinacy-with-i0.md) 的 $M=L(B)$，所需的也是同一套输入，换成该稿的 proper 部分。这一替换具体如下。低图、种子及其有限序列在 $X_*$ 平编码，$q$ 给 (1) 的检验只用 $\operatorname{ran}(a^+)=q[X_*]$。泛型性的标秩论证只用 (1)、(2) 和扩张直接极限的有限阶段代表。恢复 $M$ 时由 $x_0,\ldots,x_{m-1}$ 的复合计算 $I_0|V_\lambda^M$ 的相应片段，沿这个映射拉回 $P$ 中的 $I_0(b)$ 即得每个 $b\in X$。低于 $\lambda$ 的秩在 $G,M$ 中一致，由逐渐升高的临界点可见。这些步骤不使用 $V_\lambda^M$ 的良序。关于 $\vec x$ 在 $M$ 中存在，使用 12 §1 的直接极限计算。

任取 $Y\in G$ 和 $G$ 内 $Y$ 上的可数完备超滤子 $v$。**定理。** 以下等价。

1. $v$ 可延拓为 $M$ 中 $Y$ 上的可数完备超滤子。
2. 在 $M$ 中，每一列 $v$ 成员交非空。
3. 在 $G$ 中 $Q$ 与 $v$ Fubini 交换。即对每个 $R\subseteq Z\times Y$ 属 $G$，有

$$
       (Qz)(vy)\ R(z,y)\quad\Longleftrightarrow\quad
       (vy)(Qz)\ R(z,y).                                           \tag{3}
$$

   括号内表示几乎处处量词。
4. 对每个 $A\in q(v)$ 有 $q^{-1}[A]\in v$，其中 $q^{-1}[A]=\{y\in Y:q(y)\in A\}$。

若 $Y=\delta<\theta$，再等价于

$$
                              q[\delta]\in q(v).                    \tag{4}
$$

对于一般 $Y$，只要 $q[Y]\in G_1$，(4) 用 $Y$ 代替 $\delta$ 后仍等价。在 (3) 中双方只检验 $G$ 内的集合，不用 $M$ 作为参数。

## 2　必要性和超幂解释

第 1、2 条等价及延拓的唯一性见 13 §1。假设第 2 条。给 $R$ 使 (3) 的左边成立。将例外行改为 $Y$，得 $F:Z\to v$。对每个 $B\in v$，在 $M$ 中有

$$
                         y\in B\cap\bigcap_{n<\omega}F(x_n).
$$

由于 $y\in Y\in G$，由 (2) 知 $(Qz)\ y\in F(z)$，也即 $(Qz)\ R(z,y)$。故 $G$ 中符合这个测试的 $y$ 集合与每个 $B\in v$ 相交，属于 $v$。这给 (3) 的正向，对补集应用同一结论给反向。

给 $F:Z\to v$ 属 $G$，有

$$
        q^{-1}[q(F)(a)]=\{y\in Y:(Qz)\ y\in F(z)\}.
$$

每个 $A\in q(v)$ 可这样表示，将不在 $v$ 中的少数行改为 $Y$ 即可。于是 (3) 等价于第 4 条。若 $q[Y]\in G_1$，第 4 条排除它的补集在 $q(v)$ 中，因为该补集的逆像为空。反过来若 $q[Y]\in q(v)$，则对 $A\in q(v)$，$q(q^{-1}[A])$ 与 $A$ 在 $q[Y]$ 上相同，故也在 $q(v)$ 中，由初等性即得第 4 条。当 $\delta<\theta$ 时 $q(\delta)<\theta$，$q[\delta]\in G$ 由扩张迭代内部可定义性给出。它是 $q(\delta)$ 的子集，因而可在 $P$ 中取一个 $X_*$ 满射编码它，由三模型在低秩的一致性得 $q[\delta]\in G_1$。

## 3　由交换律保持可数完备性

先在 $G$ 中记 $Q^m$ 为按坐标从左到右的有限 Fubini 积，$Q^0$ 只测空序列。若 $T_m\in Q^m$ 对每个 $m<\omega$ 成立且这列集合在 $G$，则存在一个 $D\in Q$，使每个全在 $D$ 中的合法 $m$ 项序列都属于 $T_m$。

为证这一点，对长度 $j\le m$ 的前缀 $t$，称它对 $m$ 合格，若有 $Q^{m-j}$ 多个续段使拼接结果落入 $T_m$。空前缀对所有 $m$ 合格。对每个 $t$，取 $F(t)$ 为如下可数个大集的交。对每个 $m>j$，若 $t$ 对 $m$ 合格，则要求新点 $z$ 使 $t^\frown\langle z\rangle$ 对 $m$ 合格。其余 $m$ 无限制。由 (1) 取 $D$，沿任意合法序列逐项应用合格性，即得所求。

现在令 $(r,B)$ 强迫一个给定名字 $\dot{\vec C}$ 是 $v$ 成员的 $\omega$ 列。对每个有限序列 $t$，在 $G$ 内取

$$
 F(t)=\bigcap\{C\in v:\exists i<\omega\ \exists (t,A)\le(r,B)\
                  (t,A)\Vdash \dot C_i=\check C\}.
$$

空交取 $Y$。同一前缀的两个条件总相容，故对每个 $i$ 至多有一个决定值。由 $v$ 的可数完备性，$F(t)\in v$。这里没有同时选取决定条件。

任取更强的 $(s,B')\le(r,B)$。由反复使用 (3)，$Q^m$ 与 $v$ 对每个 $m$ 交换，于是

$$
         (vy)(Q^m t)\quad y\in F(s^\frown t).
$$

对 $m$ 作可数交，取一个对所有 $m$ 合用的 $y\in Y$。将上一段的同质化用于

$$
                  T_m=\{t\in Z^m:y\in F(s^\frown t)\}
$$

得到 $D$。对 $(s,B'\cap D)$ 的所有加强，其前缀都是 $s$ 加一个在 $D$ 中的合法有限续段。因此任何被决定的 $\dot C_i$ 都包含 $y$。决定一个属于给定地面集合的值的条件稠密，故 $(s,B'\cap D)$ 强迫 $y$ 属于全部 $\dot C_i$。因 $(s,B')$ 任意，稠密性证明第 2 条。至此等价全部成立。

## 4　序数上的两个次序

固定 $0<\delta<\theta$。在 $G$ 中取类

$$
   \mathcal C_\delta=\{v:v\text{ 是 }\delta\text{ 上可数完备超滤子且 }
                                              q[\delta]\in q(v)\}.
$$

这是 $G$ 内的一个集合。由 13 §2 和本稿的判据，取迹

$$
              U\longmapsto U\cap G
$$

是 $M$ 中 $\delta$ 上全体可数完备超滤子到 $\mathcal C_\delta$ 的双射。按 13 §3，正规性与 Rudin–Keisler 比较都双向保持，严格 Ketonen 比较向下保持。以下补上严格 Ketonen 比较的反向。

设 $u,v\in\mathcal C_\delta$，且在 $G$ 中 $u<_{\rm k}v$。取一列 $(w_\alpha:\alpha<\delta)$ 的可数完备超滤子，满足

$$
           u=v\text{-}\lim_\alpha w_\alpha,\qquad
           (v\alpha)\ \alpha\in w_\alpha .
$$

例外位置可取任意主超滤子。把第一式施 $q$，在所得极限上检验 $q[\delta]\in q(u)$，便得到

$$
          \{\xi<q(\delta):q[\delta]\in q(w)_\xi\}\in q(v).
$$

由第 4 条，沿 $q$ 拉回，得

$$
                         (v\alpha)\quad q[\delta]\in q(w_\alpha).
$$

所以 $v$ 几乎处处 $w_\alpha\in\mathcal C_\delta$。在 $M$ 内按 13 §1 作唯一延拓，例外位置仍取主超滤子。则

$$
                     \bar v\text{-}\lim_\alpha \bar w_\alpha
$$

是可数完备超滤子，且它在 $G$ 上的迹为 $u$，因每个旧集合上的判定都可在 $G$ 中作出。由唯一性，它等于 $\bar u$。严格下界条件仍几乎处处成立，故 $\bar u<_{\rm k}\bar v$。

因此 $M$ 内的严格 Ketonen 序与 $G$ 中限制在 $\mathcal C_\delta$ 上的严格 Ketonen 序同构。这里比较的是**限制后的序**，未声称每个 $v$ 在两个模型全体超滤子次序中的秩相同。

## 5　端点的限制

前四条的等价对 $Y=\theta$ 仍适用。由 [10](10-top-coloring.md) 以及 13 §4，$G$ 中任何包含 $\theta$ 所有尾段的可数完备超滤子都**不能**与 $Q$ 交换，否则在 $M$ 得到同类超滤子。这一限制可经 $\widehat I_0:M[J]\to G$ 反射回起点，因 (3) 在 $G$ 内仅量化集合，$\theta$ 不变，$Q$ 为原种子超滤子相应限制的像。于是 $M[J]$ 里若有包含 $\theta$ 所有尾段的可数完备超滤子，它与初始种子超滤子不交换。改在整个底集上谈种子超滤子结果相同，因浓集的大集不影响 Fubini 交换。

不能在此端点直接使用 (4) 的简写。$q[\theta]$ 是一个新的无界集，未由低秩编码给出 $q[\theta]\in G_1$。本节也没有排除所有尾段超滤子，只排除与种子交换的那些。
