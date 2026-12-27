# 不预设 $W$ 上的测度也有正规的两层滤子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [04](04-small-copies.md) 的 $\delta$。先在 $K_0$ 内论证。对角正规指对任意整族大集 $A_b$ 都有

$$
               \{S:\forall b\in S\ (S\in A_b)\}\ \text{大}.
$$

在无选择的环境中，下面专门给出选不出一整族见证时的证明。

## 1　按完整小副本生成滤子

令 $\mathcal E_\delta$ 为满足下列要求的 $S\subseteq B$。存在 $\kappa<\gamma<\delta$，$\operatorname{cf}(\gamma)=\omega$，和初等嵌入

$$
              g:(B_\gamma,\in,\gamma,W_\gamma)\to (B,\in,\lambda,W)
$$

使 $S=g[B_\gamma]$，$\operatorname{crit}(g)=\kappa,\ g(\kappa)=\delta$，$g$ 逐点固定 $W_\kappa$，且 $W_\kappa\prec W_\gamma\prec W$。对这样的 $S$，坍缩唯一地恢复 $g,\gamma,\kappa$，并且 $S\cap\delta=\kappa$。每个 $S$ 均由 $W_\delta$ 满射，属于 [02](02-small-boards.md) 的 $\mathcal I_W(B)$。

给任何可数列有限元关系 $R$ 在 $B$ 上的展开，和 $\beta<\delta$，记

$$
 C(R,\beta)=\{S\in\mathcal E_\delta:\kappa>\beta,\ S\prec (B,\in,\lambda,W,R)\}.
$$

这里对 $S$ 取诱导结构。定义 $F_\delta$ 为 $\mathcal E_\delta$ 上包含某个 $C(R,\beta)$ 的各集合。

**命题 1。** $F_\delta$ 是真的细、对角正规、$\delta$-完备滤子。对每个 $\xi<\delta$，按 $W_\xi$ 作为指标的交也保持大性。

[04](04-small-copies.md) 保证每个基本集合非空。合并关系并取两个界的最大值得交封闭。给任意 $b\in B$，加入单点谓词 $\{b\}$ 给细性。

为证正规性，给 $F_\delta$ 中的一族 $A_b$（$b\in B$）。每个 $b$ 有某对 $(R,\beta)$ 见证 $C(R,\beta)\subseteq A_b$。用 $L(B)$ 的构造层和集合满足关系，所有候选对都可由某个良序的序数代码和一个 $t\in B$ 定义。有限个 $B$-参数平编码在一个这样的 $t$ 中。对每个 $b$ 取允许某个 $t$ 成功的最小代码，保留**全部**成功的 $t$，并记相应输出为 $R^{b,t},\beta^{b,t}$。这使用替换，不需要在 $B$ 上作选择。

在 $B$ 的语言中加入成功关系 $P(b,t)$，值关系 $\beta^{b,t}=x$，以及统一的谓词

$$
                      R^{b,t}_n(x_1,\ldots,x_m)
$$

（按 $n,m<\omega$ 分开并标记实际元数）。若 $S$ 对整个展开初等，则对每个 $b\in S$ 有成功的 $t\in S$，并有 $\beta^{b,t}\in S\cap\delta=\kappa$。把 $b,t$ 作常量翻译公式可知 $S\prec(B,\in,\lambda,W,R^{b,t})$。所以 $S\in A_b$。整个对角交包含一个基本集合，得证。

最后，取 $\beta\ge\xi$ 就可保证 $W_\xi\subseteq S$。结合正规性得 $W_\xi$-指标交封闭，特别是长度 $<\delta$ 的序数列交封闭。

## 2　变长度的序列封闭

对 $q\in W,\ h:q\to B$，在 $K_0$ 内记

$$
                      c_q(h)=\{(t,z):t\in q,\ z\in h(t)\}\in B.
$$

每个 $S\in\mathcal E_\delta$ 自动满足

$$
                  q\in W_\kappa,\ h:q\to S \quad\Longrightarrow\quad c_q(h)\in S.      \tag{1}
$$

事实上 $g^{-1}\circ h$ 属于 $K_0$，秩小于 $\lambda$，故在 $W$ 内。它的代码属于 $B_\gamma$。对每个 $t\in q$，在 $(B_\gamma,\in,W_\gamma)$ 中用公式恢复第 $t$ 个值，应用 $g$ 后该值就是 $h(t)$。又 $g(q)=q$ 且 $t$ 逐点固定，公式还保证代码没有其他标记，所以像恰为 $c_q(h)$。这就证明 (1)。

因此，对在 $K_0$ 内给定的任意 $F:B^\omega\to B$，有 $F[S^\omega]\subseteq S$ 对 $F_\delta$-几乎所有 $S$ 成立。只需把 $F$ 关于代码的图加入展开。对所有 $q\in W_\kappa$ 同时要求相应性质也可以，只须给定统一的函数族。更一般地，若对每个可用的 $q,h:q\to B$ 赋予一个大集 $A_{q,h}$，则

$$
       \{S:\forall q\in W_\kappa\ \forall h:q\to S\quad S\in A_{q,h}\}\in F_\delta.       \tag{2}
$$

这里用 $q,c_q(h)$ 的有限平配对编码作为正规性指标。平配对操作在 $(B,\in,W)$ 中唯一可定义，故指标在 $S$ 内。

令 $a=S\cap W=g[W_\gamma]$。还得到准确的复原公式

$$
                 S=\{\bigcup_{n<\omega} x_n:(x_n)_{n<\omega}\in a^\omega\}.                \tag{3}
$$

右边包含于左边由 (1) 和按代码求并的可定义性。反之，每个 $y\in B_\gamma$ 可在 $W$ 中沿 $\gamma$ 的可数共尾列写作 $y=\bigcup_n(y\cap W_{\xi_n})$，各项在 $W_\gamma$。用标记序列的公式应用 $g$，即得 $g(y)$ 的相应表示。因而推到 $a$ 的滤子满足 [02](02-small-boards.md) 的 $\omega$ 元对角要求。此处 $a$ 无需可数。

## 3　小副本上的局部测度可以统一取得

在外部对 $\gamma<\lambda$ 令 $U_\gamma$ 为 $V_\lambda$ 在 $D_{B_\gamma}=[B_\gamma]^{\le\omega}$ 上的 club 滤子对 $W$-集合的限制。由手稿 Theorem 2.8，$U_\gamma\in W$ 是测度。整个表

$$
                            \{(\gamma,A): A\in U_\gamma\}
$$

在 $B$ 中。的确，对任意有界长的初段可取足够高的单个 $W_\xi,\xi<\lambda$，从它的同一类测度按 $a\mapsto a\cap B_\gamma$ 投影取得整段。外部投影后和 $U_\gamma$ 一致，因为含 club 的集合拉回仍含 club，双方是超滤子。投影构造在 $W$ 内进行，标记 $\gamma$ 保证整个表的有界秩限制也都在 $W$。

给 $S\in\mathcal E_\delta$，令 $U_S=g_*U_\gamma$，按可数集合的直接像推前。这在 $K_0$ 内是一个统一的定义。对任意 $A\subseteq D_S$，逆像在 $K_0$ 内秩小于 $\lambda$，所以属于 $W$。同理处理对角族的逆像。可数样本在上述模型间一致。因此 $U_S$ 是真的细、可数完备、正规的**超**滤子，且

$$
         A\in U_S\quad\Longleftrightarrow\quad A\text{ 在外部 }D_S\text{ 上含 club}.
$$

这是由于 $g$ 是到 $S$ 的双射，club 操作可逐个搬运。

## 4　向可数样本积分

在 $K_0$ 中对 $A\subseteq D_B$ 令

$$
 \begin{split}
     v(A)&=\{S\in\mathcal E_\delta:A\cap D_S\in U_S\},\\
     G_\delta&=\{A\subseteq D_B:v(A)\in F_\delta\}.
 \end{split}
$$

由 [02](02-small-boards.md) 第 2 节的逐点公式，$G_\delta$ 是细、可数完备、对角正规的真滤子。该论证未用 $W$ 上已有测度，也未用外部游戏的输入。每个内部可数族有限元操作给出的 club 都属于 $G_\delta$，由对角正规性或把这些操作同时加入小副本的展开可见。

同样论证适用于 [10](../main/10-canonical-transfer.md) 的 $K$ 和 [12](../main/12-determinacy-with-i0.md) 的 $D$。第 1 节用相应的固定谓词作定义代码，其余部分由秩一致及 04 的结论给出。

**剩余问题。** 对某个给定的 $A\subseteq D_B$，$G_\delta$ 不能决定它恰当且仅当两类投票的小副本都与每个 $C(R,\beta)$ 相交。要用这条路线达到 $B$ 上的测度，须排除这种分裂，或者把滤子扩张成在投票代数上保持所需对角交的超滤子。这里没有声称大样本的滤子本身是超滤子。
