# 稀疏见证保持可数完备的底集种子恰是小支撑种子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [迭代 50](../iterations/50-complete-seeds.md)、[51](../iterations/51-all-infinite-subextensions.md) 的尾值域检验，以及 [14](14-prikry-commutation.md)、[43](43-sparse-approximation.md)。下文只在原始 I0 的 $M=L(X)$ 设置中讨论。取无限、余无限的 $A=\{a_0<a_1<\cdots\}$，令 $F=J_0^A:M_A\to M_A$，$W=V_{\lambda_*}^P$，$\lambda_n=k^{\circ n}(\lambda)$。

**定理。** 取 $T=X_A$ 或 $T=X_*$，$F(T)=T$。对任意 $t\in T$ 令

$$
       U_t=\{D\in\mathcal P^{M_A}(T): t\in F(D)\}.
$$

以下条件等价。

1. 每个属于 $M$ 的 $U_t$ 成员列交非空。
2. $U_t$ 集中于一个在 $M_A$ 中可良序的集合。
3. 对某个 $\beta<\lambda$ 和 $M_A$ 中的 $h:\beta\to T$，有

$$
                          t\in\operatorname{ran}F(h).               \tag{1}
$$

4. $U_t$ 有一个属于 $M$ 的可数完备超滤子延拓。

这些条件还等价于把第 1 项的 $M$ 换成任一 $M_D$，其中 $A\subseteq D$ 且 $D\setminus A$ 无限。特别是对于这种可延拓的种子，$U_t$ 本身属于 $M_A$。关键方向是从交非空反推出小支撑。不会预设 $U_t$ 原来就在 $M_A$。

## 1　旧底集上的小支撑

先在 $G=P[k]$ 内取一个非空集合 $Y\in W$。若 $v\in G$ 是其上的可数完备超滤子，在 $M$ 有可数完备延拓 $\bar v$，则

$$
             \exists D\in v\qquad |D|^G<\lambda.                 \tag{2}
$$

事实上 $W$ 在 $M$ 中可由 $\lambda$ 枚举，见 [迭代 09](../iterations/09-first-limit-enlargement.md)。在 $M$ 内取满射 $e:\lambda\to Y$，按 [12](12-limit-cover.md) 取逐点最终相等的逼近 $e_j:\lambda\to Y$，各自属于 $G$。于是

$$
                     Y=\bigcup_{i,j<\omega}e_j\,''\kappa_i .
$$

右边各项都是 $G$ 中大小小于 $\lambda$ 的集合。由可数完备性至少有一项在 $\bar v$，即在 $v$。这一步的简化来自 iterate 分支。

## 2　把一张有限复合的种子压到小支撑

取非空有限 $S\subset\omega$，$l=|S|$，令 $g=g_S$ 为 $v_i$ 的升序普通复合，较小下标为外因子。$g|W$ 的图属于 $X_*$，在 $X_*$ 上按自然延拓作用，$g(\lambda_n)=\lambda_{n+l}$。假定 $b\in X_*$ 且

$$
         (\forall^\infty d)\quad
                       b\in\operatorname{ran}(g(x_d)^+|X_*).      \tag{3}
$$

则有一个 $G$ 中大小小于 $\lambda$ 的 $D\subseteq X_*$，使 $b\in g(D)$。这里 $D$ 也属于 $P$，初等计算只需 $g$ 在 $H_*=L_\Theta(X_*)$ 上的作用。

对每个 $n\ge1$，令

$$
     Y_n=V_{\lambda_n+1}^P,\qquad
     b_n=b\cap V_{g(\lambda_n)}^P,\qquad
     v_n'=\{C\subseteq Y_n:b_n\in g(C)\}\quad\text{在 }G\text{ 内}.
$$

这样 $b_n\in g(Y_n)$，连秩恰好为 $g(\lambda_n)$ 的截段也包括。低部 $W$ 的这些幂集没有变化，$v_n'$ 为可数完备超滤子。每个 $v_n'$ 及整列在 $G$，只需 $g|W,b$ 和 $\langle\lambda_n:n<\omega\rangle$ 这三个旧参数。

下面证明 $v_n'$ 与 $Q$ 交换，用 $Q$ 表示 [迭代 03](../iterations/03-prikry-presentation.md) 的种子测度。对充分晚的 $d$，(3) 及

$$
             g(x_d)(g(\lambda_{n-1}))=g(\lambda_n)
$$

给 $b_n\in\operatorname{ran}g(x_d)$。具体地，将 (3) 的一个原像截到 $V_{g(\lambda_{n-1})}^P$ 即可。这个原像截段属于 $g(Y_{n-1})$，其中 $Y_0=V_{\lambda+1}^P$。因而

$$
             b_n\in g(x_d)\,''g(Y_{n-1})=g(x_d\,''Y_{n-1}).
$$

用准确尾判据，$\{x:b_n\in g(x\,''Y_{n-1})\}\in Q$。其定义只用 $g|W,b_n,Y_{n-1}$，故检验的是一个旧集合。

令 $q=\widehat k:G\to G_1$，其测度种子为 $i_*=k|W$。在此种子处检验上一条件，得到

$$
                q(b_n)\in q(g|W)(i_*\,''Y_n) .                    \tag{4}
$$

这里使用的是 $q(Y_{n-1})=Y_n$，而 $q(g|W)$ 的自变量是**一个集合**。由 $q|P=k$，它恰为 $q\,''Y_n\in q(v_n')$。逐点像在 $G_1$ 内。用 14 定理即得 $v_n'$ 在 $M$ 中有可数完备延拓。

由 (2)，对每个 $n$ 取 $D_n\in v_n'$ 在 $G$ 中大小小于 $\lambda$。可以在 $G$ 同时取这一列，例如用 $W$ 的一个旧良序。$G$ 中 $\lambda$ 强不可达，任意这些可数多的小集的积仍小于 $\lambda$。这里用 $k$ 的临界点在 $W$ 的不可达性及 $P,G$ 的低部一致。令

$$
             D=\{z\in X_*:(\forall n\ge1)\
                               z\cap V_{\lambda_n}^P\in D_n\}.
$$

因截段列共尾，这个集合单射到上述积。它在 $P$，因为 $G,P$ 对 $X_*$ 的幂集一致，也因全部参数均可旧编码。施 $g$，由 $b_n\in g(D_n)$ 对所有 $n$ 成立，得 $b\in g(D)$。这就证明了第 2 节的断言。

## 3　从稀疏种子取出固定的有限复合

先令 $T=X_A$。假设第 1 项成立。取

$$
        b=I_1^A(t),\qquad
        C_c=\{a_j:1\le j\le |A\cap c|\},\qquad S_c=A\cap c .
$$

由 [迭代 50 §5](../iterations/50-complete-seeds.md)，

$$
            b\in\operatorname{ran}(F(x_c)^+|X_*)
                                   \quad\text{对充分晚的 }c .
$$

对 $c\notin A$，有 $g_{C_c}(F(x_c))=g_{S_c}(x_c)$，由 [迭代 40 §3](../iterations/40-incomparable-low-bases.md)。而 $b$ 在所有 $v_{a_j}$ 的值域中，$j\ge1$，这是从第 1 阶段起的初始值域公式。因此

$$
             g_{C_c}(b)=k^{\circ |S_c|}(b).
$$

用到各个根等化子及值域在 $k$ 下的不变性。将前一值域检验施 $g_{C_c}$，再按 [迭代 51 §1](../iterations/51-all-infinite-subextensions.md) 的不变性消去 $k$ 的迭代，得到

$$
          b\in\operatorname{ran}\big(g_{S_c}(x_c)^+|X_*\big)
                                      \quad(c\notin A\text{ 充分晚}).\tag{5}
$$

选一个这样的 $c>a_0$，还要求 $b\in I_c[X]$，这因遗漏下标无界而可行。**现在固定 $S=S_c$**。所有 $J_i$ 在 $i\ge c$ 时固定 $b$ 及早期的 $x_j$，$j\in S$。对 (5) 连续跳号，就得

$$
                  b\in\operatorname{ran}\big(g_S(x_d)^+|X_*\big)
                                         \qquad(d\ge c).
$$

这是第 2 节的 (3)。因而有 $D\subseteq X_*$ 在 $G$ 中大小小于 $\lambda$，且 $b\in g_S(D)$。

## 4　反映和等价条件

用一个 $P$ 中的 $h:\beta\to X_*$ 枚举 $D$，其中 $\beta<\lambda$。这样的枚举可用 $X_*$ 平坦编码。写 $g_S=v_{a_0}\circ g'$，则

$$
                  b\in\operatorname{ran}v_{a_0}(g'(h)).
$$

这里 $g'(h)$ 是域为 $g'(\beta)<\lambda_*$ 的函数。因 $v_{a_0}|X_*=x_{a_0}^+$，上式蕴含一个 $P$ 内的断言，即存在某个 $\xi<\lambda_*$ 和一张 $f:\xi\to X_*$，其平坦码按 $x_{a_0}^+$ 作用后，所读函数的值域包含 $b$。

沿 $I_1^A:M_A\to P$ 反映。该映射把 $\lambda,X_A,F|V_\lambda,t$ 分别送到 $\lambda_*,X_*,x_{a_0},b$。反映后的正扩张正是 $F|X_A$，所以得到 (1)。

第 3 项使 $U_t$ 集中在 $\operatorname{ran}h$，故推出第 2 项。反过来第 2 项也足以给出第 1 项。设有 $H\in U_t$ 在 $M_A$ 中可良序。因 $T$ 可在 $M_A$ 单射到 $X_A$，$H$ 的大小严格小于 $\Theta$，否则由该单射反读得到 $X_A$ 到 $\Theta$ 的满射。沿 $H$ 的一个枚举把 $U_t$ 送到这个序数上，按 [44 §2](44-sparse-seed-incompleteness.md) 的论证该序数投影在 $M_A$，由 [15](15-sparse-ultrafilters.md) 延拓到 $M$。再推回 $T$ 得第 4 项，当然蕴含第 1 项。用此证明也知原 $U_t$ 本身就在 $M_A$。若已知第 3 项，可以更直接由 $F|V_\lambda$ 及 (1) 的位置在 $\beta$ 上导出低秩超滤子再推前。

最后令 $T=X_*$。$M_A$ 内取单射 $u:X_*\to X_A$，用 $\lambda$ 对 $W$ 的一个枚举即可。给种子 $F(u)(t)\in X_A$，所得超滤子正是 $u_*U_t$。由于 $u$ 单射，每个旧大集都可用其像反读，所以两者在 $M$ 保持可数完备性的条件相同。第 3 项的小支撑也可沿 $u$ 的逆拉回，例外位置任意填值。定理得证。关于任意无限补位子列的附加等价直接由 iterate 51 的定理给出。

## 5　无需从嵌入导出的情形

iterate 分支指出，第 1、2 节还对 $G$ 内任意定义在 $X_*$ 上的可数完备超滤子 $v$ 给出

$$
       Q\text{ 与 }v\text{ 交换}
             \iff \exists D\in v\quad |D|^G<\lambda .
$$

确实若交换，先由 14 得到 $M$ 中的可数完备延拓。将 $v$ 与延拓分别沿 $z\mapsto z\cap V_{\lambda_n}^P$ 推前，得到 $Y_n$ 上仍可延拓的旧超滤子。它们的**整列**在 $G$。由第 1 节各自集中在一个旧小集上，按第 2 节取积即得 $D$，对可数多个原像取交仍在 $v$。反之在 $D$ 上由 $Q$ 的 $\lambda$ 完备性直接取交，故交换。该结论也适用于在 $G$ 可单射到 $X_*$ 的任意域，特别是在 $G$ 可平坦编码的有限、可数积。

对照 [17 §3–4](17-cartesian-products.md)，不能把单射换成存在从 $X_*$ 出发的满射。第 1 节所用的域在 $W$，并且在第 2、5 节中都能取到整列旧超滤子。对 $M$ 中定义在 $X_*$ 上的任意新超滤子，还没有由此证明其迹作为一个集合已经在 $G$。
