# 125　这张共同测度在自己的一层缺失，并精确读出下一层的全部低谓词

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [124](124-one-internal-ultrafilter-reflects-the-whole-model-diagram.md) 的

$$
           r:\bar R\prec R,\qquad r(k)=K,\qquad
           \operatorname{crit}(r)=k>d,\qquad U\in H .
$$

其中 $\bar R\cap H$ 未必等于 $H_k$，但 $\bar R$ **内部**算出的遗传小结构恰是 $H_k$。这是因为 $r(H^{\bar R})=H$、$\operatorname{ran}(r)\cap H=H_k$，且 $r$ 在 $H_k$ 上恒等。记

$$
              U^0=\{B\in\bar R:B\subseteq k,\ k\in r(B)\}
                      =U\cap\mathcal P(k)^{\bar R}.
$$

于是 $U^0\in H$，并在 $\bar R$ 内部给出的序列上正规、$k$ 完备。本篇把它和 $U$ 区分开。

## 一　不能有对 $X$ 编号的交封闭的统一超滤

先在 $W$ 中证明一个一般结论。记 $X=V_{d+1},\ K=K_d$。不存在 $K$ 上含所有尾段且对 $X$ 编号的交封闭的超滤 $D'$。这里允许下标集是 $X$ 的子集，在其余下标填全集即可。

反设有。用 [122](122-high-cofinal-sequences-add-no-hereditarily-small-sets.md) 放入的 $R_d$ 定义

$$
          f(\alpha)=\min\{R_d(B):B\in\mathscr U_d,\ R_d(B)\ge\alpha\}
                                 \qquad(\alpha<K).
$$

对每个 $Y\subseteq d$，令 $A_Y$ 是那些 $\alpha$，使 $Y$ 在 $f(\alpha)$ 层恰被一张超滤包含。由层隔离，$\bigcup_Y A_Y=K$。于是假设的封闭性给出一个 $Y_0$ 使 $A_{Y_0}\in D'$。在这个大集上记相应的唯一超滤为 $B_\alpha$。没有逐层挑选的步骤。

对每个 $Z\subseteq d$，按 $D'$ 判定 $Z\in B_\alpha$ 是大集上真还是大集上假，再把这些大集与 $A_{Y_0}$ 作一次交。仍是大集，而其上所有 $B_\alpha$ 作为 $\mathcal P(d)$ 的子集已完全相同。这与 $f(\alpha)\ge\alpha$ 及 $D'$ 包含尾段矛盾。

事实上这里仅用了 $\mathcal P(d)$ 编号的交封闭。证明也完全在 $R$ 中成立，因为 $R\prec W$。同样适用于有一族按秩分层的 $\mathcal P(Y)$ 成员，秩在给定高度共尾，每层有某个 $y\in Y$ 恰属于其中一项的情形。

## 二　内部相对完备与真正缺失

$U^0$ 对 $\bar R$ 中由 $X$ 编号的交也完备。若 $(A_x:x\in X)\in\bar R$ 且每项属于 $U^0$，则 $r$ 固定 $X$ 和每个 $x$。故 $k$ 属于 $r$ 搬运后全族的交，得到原交仍在 $U^0$。

因此

$$
                                 U^0\notin\bar R .                     \tag{1}
$$

否则 $\bar R$ 内有一张含所有尾段且对 $X$ 编号的交封闭的超滤，沿 $r$ 搬到 $R$ 中的 $K$ 上，恰与第一节矛盾。第四节还会指出，甚至对一张下标集为 $\mathcal P(d)$ 的内部表，读出哪些项属于 $U^0$ 就已经产生 $\bar R$ 所没有的集合。

## 三　从单个种子得到真正的超幂

在 $W$ 中令

$$
            T=\{r(g)(k):g\in\bar R,\ \operatorname{dom}(g)=k\},
                  \qquad \bar R^+=\operatorname{Coll}(T,\in).
$$

这里 $T\prec R$。先按通常的逐点代入验证，$T$ 含 $r[\bar R]$ 及 $k$，且对 $R$ 中用有限个 $T$ 参数作的唯一定义封闭。确实，将定义在低处对代表函数逐点计算，无唯一值处填空。再注意 $R\prec W$，所以它内部有用 $X,\mathscr U_d,R_d,F$ 等固定参数定义的 $\mathrm{Ord}\times X$ 部分满射，四个参数均在 $r[\bar R]$ 中。$X\subseteq T$。有存在见证时，先取使某个 $X$ 输入有效的最小序数标签。按唯一性它在 $T$ 中，再取任一有效的 $X$ 输入即可得到 $T$ 中的见证。这给出全初等性。

由此有分解

$$
                r=\pi j,\qquad
                j:\bar R\prec\bar R^+,\qquad
                \pi:\bar R^+\prec R ,
$$

其中 $\pi$ 是 $T$ 的反向坍缩，$j$ 是按 $U^0$ 作的内部函数超幂。具体地，

$$
                         [g]_{U^0}\longmapsto r(g)(k)
$$

给出商结构到 $T$ 的同构。逐公式的真值等价先在 $R$ 中沿 $r$ 代入 $k$，再用 $T\prec R$ 即得。这不使用 ZF 中任意超幂的真值定理。所有代表函数都在 $\bar R$ 内，故商、传递坍缩 $\bar R^+$ 和 $j$ 都在共同的 $H$ 中。图 $\pi$ 只在 $W$ 中使用。

令 $\theta=T\cap K$。这是序数，因为若 $\beta\in T\cap K$，在 $T$ 中有从 $X$ 的子集到 $\beta$ 的满射。它严格小于 $K$，因为 $T$ 是小集。由 $k\in T$、$E\in T$，再用 124 第二节相同的最小标签计算得

$$
 \begin{aligned}
        & k<\theta<K,\qquad T\cap H=H_\theta,\qquad
                             H^{\bar R^+}=H_\theta,\\
        &\operatorname{crit}(j)=k,\quad j(k)=\theta,\qquad
               \operatorname{crit}(\pi)=\theta,\quad\pi(\theta)=K .
 \end{aligned}                                                         \tag{2}
$$

这里 $T\cap H$ 传递，证明同 124。整个 $\bar{\mathcal A}$ 沿 $j$ 搬运后又是一批同高传递集合模型，仍在共同的 $H$ 中。每个下标 $J$ 都固定，故

$$
                   r_J=\bigl(\pi\restriction j(\bar A_J)\bigr)
                              \circ\bigl(j\restriction\bar A_J\bigr).
$$

各图同时对所有实际包含相容。这是在 $\bar R$ 里用全部代表函数作的一次超幂。没有将 $j(\bar A_J)$ 等同于仅用 $\bar A_J$ 自己的代表函数作出的超幂。

## 四　恰能读出哪些 $X$ 上的谓词

有精确等式

$$
 \boxed{
   \mathcal P(X)\cap H_\theta=
       \left\{\{x\in X:G(x)\in U^0\}:
                  G\in\bar R,\ G:X\longrightarrow\mathcal P(k)\right\}.
 }                                                                     \tag{3}
$$

从右至左，所得集合在 $R$ 中由 $r(G),X,k$ 唯一确定，故在 $T\cap H$。反向写 $B=r(g)(k)\subseteq X$，在低处把不合法的值改为空，令

$$
                       G(x)=\{\alpha<k:x\in g(\alpha)\}.
$$

因 $r(x)=x$，正好得到 (3) 中的表示。把 $X$ 换成 $\mathcal P(d)$ 同样成立。

现取第一节的 $f$，它在 $T$ 中，因为定义它的参数都在 $T$ 中。用 $X$ 里的一个隔离集，在 $T$ 中读出一张 $B\in\mathscr U_d$ 使

$$
                            R_d(B)=f(k)\ge k .
$$

那么 $B\in H_\theta$，但 $B\notin M=\operatorname{ran}r$，因为 $R_d\in M$ 且 $M\cap K=k$。它也不可能在 $\bar R$，否则作为 $\mathcal P(d)$ 的子集被 $r$ 固定，就会属于 $M$。故 (3) 右侧已有一个以 $\mathcal P(d)$ 为域的内部检验，新读出的集合不属于 $\bar R$。这也给出 (1) 的第二证法。

最后，对 $U^0$ 甚至有

$$
                 U^0\notin H_\theta,\qquad
        \text{任何在 }\mathcal P(k)^{\bar R}\text{ 上恰与 }U^0
                       \text{ 相同的集合也不在 }H_\theta .               \tag{4}
$$

否则有这样的 $B=r(g)(k)\in T$。在 $\bar R$ 中递归作 $A\subseteq k$ 满足

$$
                      \alpha\in A\iff A\cap\alpha\notin g(\alpha).
$$

沿 $r$ 搬运后在 $k$ 处代入，得到 $A\in U^0\iff A\notin B$，矛盾。故这张测度在整个 $H$ 内可见，在由它产生的 $H_\theta$ 内仍不出现。
