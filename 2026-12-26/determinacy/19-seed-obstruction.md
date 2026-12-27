# 有界树和连续归约不能生成基底上的种子测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这条障碍适用于真正的 I0，也适用于 [18](18-relative-sharps.md) 得到的同高度自嵌入。它检验一种从外部确定性恢复高秩作用的候选方法。把一个分支的所有有界截段分别放进对应的大集，即使所得分支集非空，也未必能让它们对一个给定的对局集都给出相同答案。

## 1. 同时分割一个低参数族

设 $P=L(B)$ 是传递 ZF 模型，$D=V_\lambda^P$，$B=V_{\lambda+1}^P$，$\lambda$ 极限。设 $J:P\to P$ 初等，$J(\lambda)=\lambda$，$\operatorname{crit}(J)<\lambda$，且

$$
                  e=J\upharpoonright D\in B.
$$

如常用有序对图编码。假设嵌入的集合限制在外层可用。记

$$
                     U=\{A\in\mathcal P^P(B): e\in J(A)\}.
$$

这是 $P$ 的子集代数上的超滤子。设 $\mathcal C\in P$，$\mathcal C\subseteq\mathcal P^P(B)$，且它为空或在 $P$ 中为 $B$ 的满射像。那么存在 $A\in U$，使对每个 $C\in\mathcal C\cap U$，

$$
                              C\cap A\ne\varnothing,\qquad
                              C\setminus A\ne\varnothing.            \tag{1}
$$

特别，$U$ 无任何在 $P$ 中由 $B$ 参数化的基。

证明。由 [Schlutzenberg, Lemma 2.6、Proposition 3.5](https://arxiv.org/pdf/2006.01077#page=7)，

$$
                       J|B\in P,\qquad U\notin P.
$$

第二条的理由见 [18 第 5 节](18-relative-sharps.md)，此处不要求 $B^\#$。第一条也可直接按逐段取并检验。若 $\pi:B\to\mathcal C$ 是 $P$ 中的满射，则

$$
               \mathcal C\cap U=
               \{\pi(b): b\in B,\ e\in J(\pi)(J(b))\}\in P.
$$

这里只使用 $P$ 中单个对象 $J(\pi)$，未在 $P$ 中调用整个 $J$。如果 (1) 不成立，由于任意两个 $U$ 成员必相交，每个 $A\in U$ 都含有某个 $C\in\mathcal C\cap U$。在 $P$ 中对后者取向上闭包便恢复全体 $U$，矛盾。

## 2. 有界截段、闭集和解析集

以下再设 $\operatorname{cf}^P\lambda=\omega$。在 $P$ 中对 $B$ 取由有界截段生成的拓扑，即指定 $b\cap V_\alpha^P$ 给出基本开集，$\alpha<\lambda$。称 $B\times B$ 中的闭集在第一坐标上的投影为这里的解析集。均在 $P$ 内计算。

任何闭集都由一个 $B$ 元素编码。取一列递增共尾的 $\rho(n)<\lambda$，记下所有可延伸到这个闭集的有限个指定截段。每个这样的有限记录都在 $D$ 中，故全表属于 $B$。反向按全部有限记录都合格解码。对任意固定的有限幂也一样。于是解析集及其补集全族都属于第 1 节可选的 $\mathcal C$。

由 (1) 有一个 $A\in U$，使 $A$ 和补集都与每个属于 $U$ 的解析集和余解析集相交。尤其 $A$ 自身并非解析集或余解析集。该族包括在每个有界高度任取一个限制，再要求每一项限制都成立所给出的所有闭分支集。这里限制表在 $P$ 中，命中种子的要求是整棵树的 $J$ 像接纳 $e$。

具体地，取 $X_n=\mathcal P^P(V_{\rho(n)}^P)$，令

$$
        U_n=\{H\in\mathcal P^P(X_n):e\cap V_{J(\rho(n))}^P\in J(H)\}.
$$

若 $\langle H_n:n<\omega\rangle\in P$，$H_n\in U_n$，则闭集

$$
           C=\{r\in B:\forall n\quad r\cap V_{\rho(n)}^P\in H_n\}
$$

属于 $U$。因为 $J$ 逐项作用于这个可数列，种子满足所有像限制。反过来，任一属于 $U$ 的闭集都可由其可延伸截段表如此表示。故 (1) 恰好排除了用这个有限高度测度塔的逐层限制判定任意 $P$ 集合。它并不排除整个 $U$ 对这些集合给出答案。

## 3. 种子处的解析集确有大闭子集

若 $C\subseteq B\times B$ 在 $P$ 中闭且其第一投影 $H$ 属于 $U$，则在 $P$ 中有闭集 $F\subseteq H$，$F\in U$。实际可得到一个在 $F$ 上取值为见证的连续选择函数。

在 $P$ 中取严格递增共尾的 $\rho$，满足

$$
                      J(\rho(n))<\rho(n+1).
$$

这是用 $e\in B$ 和任何给定共尾列递归得到的。对任一 $y\in B$，在 $P$ 中定义 $g_y:B\to B$。对 $x\in D$，令 $n$ 是使 $x\in V_{\rho(n)}^P$ 的最小自然数，规定

$$
             x\in g_y(r)
             \quad\Longleftrightarrow\quad
             \exists z\in y\cap V_{\rho(n+1)}^P\quad (x,z)\in r .
$$

输出的每个有界截段只用输入的某个固定有界截段，故 $g_y$ 连续。集合 $r$ 在此无需是函数图。在像公式中取 $r=e$。若 $x\in V_{J(\rho(n))}^P$，则

$$
                   e(x)=J(x)\in V_{J(J(\rho(n)))}^P
                                    \subseteq V_{J(\rho(n+1))}^P .
$$

故界没有截去所需的值，得到

$$
                             J(g_y)(e)=y.                          \tag{2}
$$

现在从 $e\in J(H)$ 取 $y\in B$，使 $(e,y)\in J(C)$。取

$$
                         F=\{r:(r,g_y(r))\in C\}\in P .
$$

它闭，包含于 $H$，且由 (2) 属于 $U$。这个论证对单个投影成立，不要求对所有闭集同时选择见证。

## 4. 连续归约和更广的低码运算

同样可以在第 1 节的 $\mathcal C$ 中放入任一预先给定、由 $B$ 满射覆盖的 $P$ 点类及其全体连续逆像、补集、闭投影和有限组合。这里指每一步运算都在 $P$ 中定义，有限组合用有限表达式列出。连续映射由 $B$ 编码，因其图是有限乘积中的闭集。任何固定可数多个从 $B$ 选取的参数也仍可用单个 $B$ 参数编码。若运算需要依次选择可数多个外部给定集合的代码，则应另核可数选择，本结论只使用已有的代码序列。

例如对给定 $D_0\in\mathcal P^P(B)$，有 $A\in U$，使得对任一 $P$ 中连续 $f:B\to B$，只要 $f^{-1}D_0$ 属于 $U$，这个逆像就同时交 $A$ 及其补集。对 $D_0$ 的补集也一样。因而 $A$ 不能连续归约到 $D_0$ 或其补集。

更一般地，若 $\mathcal C\in P$ 满足 $\mathcal C\cap U\in P$ 就足以得到 (1)，并不一定需要满射。故任何在 $P$ 中可由固定参数统一判断种子测试的候选类都受到这一限制。

## 5. 在外层有普遍 Baire 树的情形

设 $W$ 是 [17](17-baire-rank.md) 中任一应用的结论模型，$\lambda$ 是所取高度，$B=W_{\lambda+1}$，$P=L(B)$。$P$ 有 $\lambda$ 的可数共尾列，因为 $W$ 对外层可数列闭，列的图可编码于 $B$。由 [18](18-relative-sharps.md) 第 3 节，$P$ 上有相应 $J$。第 2 节取得的分割集 $A$ 属于 $P\subseteq W$，所以由 17 第 2.1 节，它作为外层 $V_{\lambda+1}$ 的子集确有普遍 Baire 的树表示。

因此即使在外层这些对局已有普通胜策略，也不能只在有界截段上按 $U_n$ 逐层取大集，就得到同一颜色的全分支集合。此处“闭”和“解析”是相对于 $P$ 的码说的。并未把 $U$ 延拓到外部任意闭集或任意子集上。
