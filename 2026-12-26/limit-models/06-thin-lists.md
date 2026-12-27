# 不能直接把 $W$ 的可数样本变成 $B$ 的可数样本

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

先只用 ZFC + I0。记 $X=V_{\lambda+1}$，$M=L(X)$，在 $X$ 上用初段 $x\cap V_\xi$（$\xi<\lambda$）决定基本开集。下列论证是对 [Cramer, *Inverse Limit Reflection and the Structure of* $L(V_{\lambda+1})$](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=31) 第 5 节证明的一项改动。需要第一投影上的分裂和同时携带第二坐标。对关系本身直接应用完美集性质并不足够，得到的分裂可能只出现在同一个纤维内。

## 1　关系的一个局部连续选择

**引理。** 若 $R\subseteq X^2$ 在 $M$ 中且 $|\operatorname{dom}(R)|>\lambda$，就有连续函数 $u,v:2^\omega\to X$，$u$ 单射，且

$$
                             (u(r),v(r))\in R\qquad(r\in2^\omega).
$$

特别地，固定任一 $\xi<\lambda$，$u(r)\cap V_\xi$ 和 $v(r)\cap V_\xi$ 各自只有有限种可能。这里不声称有定义在整个 $\operatorname{dom}(R)$ 上的选择函数。

### 准备共同的参数

如 [Cramer, Theorems 3.8 和 5.1](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=21) 的证明，若有反例，则在 $M$ 的首个对 $X\cup\{X\}$ 参数 $\Sigma_1$ 稳定的序数以下已有一个反例。检验如下。一个 $\lambda$ 长的 $X$ 元素列可平编码进 $X$，所以第一投影大等价于没有这样的枚举代码。两个 $2^\omega$-指标的 $X$ 元素列也可平编码进 $X$，连续性、单射性和属于关系可用有界量词核实。于是存在反例是上述 $\Sigma_1$ 断言。取该稳定序数以下足够高的 good $J_\alpha(X)$ 见证它。

用强逆极限反射取固定的 $\bar\alpha,\bar\lambda<\lambda$ 和饱和的 $E$，使每个 $J\in\operatorname{CL}(E)$ 都有初等扩张

$$
                 \hat J:J_{\bar\alpha}(\bar X)\to J_\alpha(X),\qquad
                 \bar X=V_{\bar\lambda+1}.
$$

沿用 Cramer 的约定，逆极限符号还隐含其分量列。由初等性在源中取一份反例 $\bar R$，第一投影 $\bar Z$ 的实际大小超过 $\bar\lambda$，因为源中有全体 $\bar X$-代码。可以使所有这些扩张给出同一个像 $R_*$ 并且 $R_*$ 仍是反例。理由是目标层 good，任取一个扩张，其 $\hat J(\bar R)$ 用某公式和有限个 $X$-参数唯一定义。把“存在如此的参数”拉回，得到定义 $\bar R$ 的一个 $\bar X$-参数（合并有限多个）。按 [Lemma 2.14](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=12) 固定该参数的像仍保持饱和，同时固定一条共尾列 $(\bar\rho_n:n<\omega)$ 在 $\bar\lambda$ 里的像 $(\rho_n:n<\omega)$。这些列用平编码。由 Lemma 2.16，固定像的要求传给共同部分，只须其源高度仍为 $\bar\lambda$。

### 先备齐分裂，再选第一坐标

以下只须 [Lemma 5.4](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=33) 的一个弱形式。对任意饱和的 $E_s\subseteq E$ 和 $J_s\in E_s$，至多 $\bar\lambda$ 多个 $z\in\bar X$ 的像

$$
            \{K(z):K\in E_s\text{ 为 }J_s\text{ 的极限根}\}
$$

只有一种。称这些 $z$ 为当前例外。

给出这里所需的证明。若有多于 $\bar\lambda$ 个例外，令 $\bar T\subseteq V_{\bar\lambda}$ 收集它们在全部 $V_{\bar\rho_n}$ 上的初段。因为 $\bar\lambda$ 是强极限且每个例外由可数多个初段决定，$|\bar T|=\bar\lambda$。取双射 $p:\bar\lambda\to\bar T$，图在 $\bar X$ 内。所有这些极限根 $K$ 的直接像 $K''\bar T$ 是同一个集合，每个初段 $z\cap V_{\bar\rho_n}$ 的像都是固定的 $K(z)\cap V_{\rho_n}$。固定共尾列的像正是为此处的秩界。

简记 $J=J_s$，用 [Definition 2.11](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=11) 的饱和性取 $i$。对每个 $b\in\operatorname{ran}(J_i(p))$，有一个 $i$-close 极限根 $K\in E_s$ 使 $K_i(p)=J_i(p)$ 且 $b\in\operatorname{ran}(K_i)$，下标 $i$ 表示去掉前 $i$ 个分量后的尾。由初等性 $b\in K_i''\bar T$。在这些 $b$ 上作用固定的前 $i$ 个分量的复合，结果均在上述共同的 $K''\bar T$ 中。但 $J_i(p)$ 是定义域为 $\lambda$ 的单射，前缀复合亦单射，而该共同集合的大小仅为 $\bar\lambda$，矛盾。

为免在各处选择 $z$ 时产生依赖，先构造一棵至多 $\bar\lambda$ 个节点的备用树。

根带有 $E$ 和任意 $J\in E$。若深度 $n$ 的节点带有 $E_s,J_s$，考察所有

$$
 d<\bar\lambda,\qquad c\subseteq V_d,\qquad p,q\in V_{\bar\lambda}.
$$

只要能取 $J_s$ 的两个极限根 $K_0,K_1$ 在 $E_s$ 中，使 $K_0(c)$ 和 $K_1(c)$ 截到 $V_{\min(K_0(d),K_1(d))}$ 时不同，就为这份数据固定一对。对两者各建一个孩子，以相应的 $K_i$ 为其逆极限，并把 $E_s$ 缩至在 $d,c,p,q$ 上与 $K_i$ 取同样像的元素。由 Lemma 2.14，仍饱和。每一层的节点数至多 $\bar\lambda$，因为 $|V_{\bar\lambda}|=\bar\lambda$。以上在外部 ZFC 中做。

所有节点的例外合并仍至多 $\bar\lambda$ 个。取 $\bar z\in\bar Z$ 避开它们，并取 $\bar y$ 使 $(\bar z,\bar y)\in\bar R$。现在可从备用树中取二叉子树。在当前节点，不同的两个根像 $K_0(\bar z),K_1(\bar z)$ 必有一个有界初段不同。因这两个根在序数上共尾地映到 $\lambda$，取足够大的 $d<\bar\lambda$，使 $c=\bar z\cap V_d$ 的两像满足上面的不等。再取

$$
                        p=\bar z\cap V_{\bar\rho_n},\qquad
                        q=\bar y\cap V_{\bar\rho_n}.
$$

备用树中对这四项已备有一对孩子，用这一对即可。两个孩子的所有后代都保留所需的不等，每个孩子的所有后代还在两个坐标的 $V_{\rho_n}$ 初段上分别一致。

### 支上的共同部分

对任一支 $r\in2^\omega$，各节点依次是前一节点的极限根。由 [Lemmas 2.15、2.16](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=13)，分量逐位最终稳定。需核实所得共同部分 $J_r$ 的源高度正是 $\bar\lambda$。稳定分量的临界点严格递增，其上确界 $\gamma\le\bar\lambda$。若 $\gamma<\bar\lambda$，取 $\bar\rho_m>\gamma$。对每个 $\xi<\gamma$，支上节点在 $\xi$ 的像最终恒为 $J_r(\xi)$，故 $J_r(\xi)<\rho_m$。这与共同部分 $V_{\gamma+1}\to V_{\lambda+1}$ 的序数像共尾矛盾。这里使用 [Cramer §2.1 所引的 Laver 逆极限定理](https://sites.math.rutgers.edu/~ssc127/papers/i0reflection.pdf#page=5)，分量都在 $V_{\lambda+1}$ 上初等，故共同部分在 $V_{\gamma+1}$ 上初等，并把一条可数共尾列的代码送到共尾列的代码。

所以 $J_r\in\operatorname{CL}(E)$。在各节点固定的参数像由 Lemma 2.16 传到这一支的共同部分。令

$$
                         u(r)=J_r(\bar z),\qquad v(r)=J_r(\bar y).
$$

各支给出的对都在同一个 $R_*$ 中。第 $n+1$ 层决定两坐标的 $V_{\rho_n}$ 初段，故两个函数都连续。初次分裂处的不等保证 $u$ 单射。两函数在外部构造，但因为 $2^\omega$ 的大小小于 $\lambda$，其图有 $X$ 代码。这就与反例相抵，证明引理。

## 2　许多 club 有共同的 club

设 $Y\subseteq V_\lambda$，$Z\subseteq X$ 在 $M$ 内且 $|Z|>\lambda$。给 $M$ 内的一族 $A_z\subseteq D_Y=[Y]^{\le\omega}$（$z\in Z$），每个 $A_z$ 都含外部 club。那么存在 $2^{\aleph_0}$ 多个不同的 $z$，使对应 $A_z$ 的交仍含外部 club。

的确，取关系 $R(z,F)$ 表示 $F\in X$ 平编码一列可数个有限元运算，$Y$ 上对它们封闭的可数集均在 $A_z$ 中。所有这样的运算及样本在 $M$ 中都有 $X$ 代码，故这是 $M$ 内的关系，第一投影为 $Z$。用引理取 $(u(r),v(r))$。对任一固定的运算序号和输入元组，$v(r)$ 解出的输出只有可数种。每个输出出现于某个有界秩初段，沿一条固定的可数共尾列，每个初段仅有有限种。于是把这些输出按各输入逐一枚举，得到一列可数个统一运算。对它们封闭的可数集就在全部 $A_{u(r)}$ 中。只在外部用选择枚举；所得运算代码自动在 $X$ 中。若 $Y$ 为空，结论直接。

## 3　应用于 $W$ 测度的推前

回到 [10](../main/10-canonical-transfer.md)。外部 $|W|=\lambda$，$|B|>\lambda$，后者可由把任意 $\lambda$ 的子集分为可数个有界片、各片用低秩序数编码，再把序数列写入 $B$ 得到。

**结论。** 不存在 $M$ 中的任意函数

$$
                          L:D_W\longrightarrow D_B
$$

满足对每个 $z\in B$，$\{a:z\in L(a)\}$ 含外部 club。否则第 2 节给出含不可数多个指定元素的同一个可数名单。更一般，若 $L$ 总取可数值，则达到该 club 要求的 $z$ 至多 $\lambda$ 多个，因为这些 $z$ 自身形成 $M$ 中的集合。

所以在 $K$ 里，不能把 10 的外部 club 测度沿任何内部可数名单映射直接推成 $B$ 上的细测度。这里甚至没有要求目标正规。若在 $K_0$ 中得到同一外部 club 测度，也适用。论证不涉及 $W$ 上性质未知的其他超滤子，也没有排除先在每个 $a$ 上取得一个**不可数**的局部字母表，再作第二次积分的办法。
