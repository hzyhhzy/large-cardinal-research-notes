# 反向双重量词的单项开反例只需一个强不可达

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZFC 中令 $\lambda$ 强不可达且 $2^\lambda=\lambda^+$。有一个**不确定**的二进制交替游戏，轮数 $\lambda$，每轮 I 先走 $X(\alpha)$，II 后走 $Y(\alpha)$，I 的胜负仅由

$$
             (\mathsf U_{\lambda^+}a)(\mathsf U_\lambda b)\
                                  (X,Y)\in O_{a,b}                 \tag{1}
$$

判定。每个 $O_{a,b}$ 是只查有限动作的柱集之并，且对固定的 $a$ 随 $b$ 递减。这里 $(\mathsf U_\theta d)$ 表示有无界多个 $d<\theta$。全局动作次序是序数 $2\cdot\lambda=\lambda$。

[96](96-reversed-pair.md) 给出了两个不可比正规测度产生反例的原因。这里不需要可测基数。构造受到 [Kellner–Shelah，Nowhere trivial automorphisms，§§3–5](https://arxiv.org/pdf/2411.11577#page=2) 启发，借用了沿 club 保护区间以构造一致近似的办法。其论文使用置换来构造自同构。下面使用只读到当前位的映射，构造一个没有统一策略表示的单射 Boolean 同态。

## 1. 游戏为何由一个商映射给出

记 $[X]$ 为 $X\subseteq\lambda$ 模有界集的类，位串和子集视为同一对象。记商 Boolean 代数为 $\mathbb B$。我们要得到一个单射 Boolean 同态

$$
                          h:\mathbb B\longrightarrow\mathbb B
$$

满足以下两点。

* 对每个大小至多为 $\lambda$ 的 $\mathcal A\subseteq\mathcal P(\lambda)$，有一个 $q:\lambda\to\lambda$，$q(\alpha)\le\alpha$，对所有 $X\in\mathcal A$ 有 $h([X])=[q^{-1}(X)]$。
* 任意一个按初段读取的 $F:2^\lambda\to 2^\lambda$，即每个 $F(X)(\alpha)$ 只依赖 $X\upharpoonright(\alpha+1)$，都存在一个 $X$ 使 $[F(X)]\ne h([X])$。

第一点本身尚不足以排除 I 的胜策，因为对每个 $X$ 事后取得 $q$ 并不保证产生这样的 $X$。构造时我们还会直接对每个 I 策略 $\sigma$ 固定一局依照它的 $(X,Y)$，满足

$$
                              [Y]=h([X]).                           \tag{2}
$$

让 II 以 (2) 为胜。则 I 不能有胜策，而 II 的任一策略可由递归化成第二点的函数 $F$，所以 II 也没有胜策。

第 5 节会把 (2) 的否定改写为 (1)。

## 2. 一致近似

一个近似 $p$ 由以下资料组成。

1. $C_p\subseteq\lambda$ 是含零的 club。令 $I^p_\epsilon=[\epsilon,\min(C_p\setminus(\epsilon+1)))$，$\epsilon\in C_p$。
2. $q_p:\lambda\to\lambda$，每个 $q_p(\alpha)\le\alpha$，且 $q_p$ 将每个 $I^p_\epsilon$ 映到该段并满射到该段。特别地 $q_p(\epsilon)=\epsilon$。有界集的原像有界。
3. $\mathcal A_p\subseteq\mathcal P(\lambda)$ 大小至多为 $\lambda$。

令 $r\ge p$ 指

* $C_r\subseteq^* C_p$，即除有界多个点外包含在 $C_p$ 中。
* 对所有充分大的 $\epsilon\in C_r$，$q_r$ 和 $q_p$ 在 $I^p_\epsilon$ 上完全相同。
* $\mathcal A_p\subseteq\mathcal A_r$，且对每个 $X\in\mathcal A_p$，$q_r^{-1}(X)=^*q_p^{-1}(X)$，即两者只差有界多位。

此关系传递。第二项用到对充分大的共同分界点 $\epsilon$，较新分界的区间包含较旧的 $I^p_\epsilon$。增加 $\mathcal A_p$ 而不改其他资料总是允许的。

## 3. 极限处的上界

**引理。** 每条非空的至多 $\lambda$ 长的递增近似列都有上界。

设列为 $\langle p_i:i<\delta\rangle$，$0<\delta\le\lambda$。各自列举 $\mathcal A_i=\mathcal A_{p_i}$，每项下标均小于 $\lambda$。为简便也写 $C_i,q_i,I^i_\epsilon$。取一个不含零的 club $D\subseteq\lambda$，使每个 $\xi\in D$ 对所有 $i\le j$ 且 $i,j\in J_\xi=\delta\cap\xi$ 均满足以下要求。

* $\xi\in C_i$，且 $C_j$ 在 $\xi$ 以上含 $\xi$ 的部分包含于 $C_i$。
* 每个 $\epsilon\in C_j$、$\epsilon\ge\xi$ 处，$q_j$ 和 $q_i$ 在 $I^i_\epsilon$ 上相等。
* 对每个在 $\mathcal A_i$ 列举中下标小于 $\xi$ 的 $X$，$q_j^{-1}(X)$ 与 $q_i^{-1}(X)$ 在 $\xi$ 以上含 $\xi$ 处相等。

这由对角交和有限元界函数取闭点得到。每一固定的 $i,j$ 和列举下标只给出有界多个例外。

固定 $\xi\in D$，看 $J_\xi$ 这段指标。对每个 $\alpha\ge\xi$，$q_i(\alpha)$ 沿 $i\in J_\xi$ 最终固定。事实上令

$$
                       E=[\xi,\lambda)\cap\bigcap_{i\in J_\xi}C_i .
$$

这是以 $\xi$ 起头的 club。取 $\epsilon=\max(E\cap(\alpha+1))$。各 $\min(C_i\setminus(\epsilon+1))$ 递增不减，其上确界是 $E$ 中 $\epsilon$ 的后继。因为各 $C_i$ 在此处以后递减且闭，上确界在每个 $C_i$ 中，而任一共同的更大点至少达到它。故存在 $i\in J_\xi$ 使 $\alpha\in I^i_\epsilon$。从该 $i$ 起各 $q_j$ 在这整段都相同。这就证明了最终固定。

令 $q$ 在 $D$ 的区间 $[\xi,\eta)$ 上取上述最终值，$\eta$ 是 $D$ 中 $\xi$ 的后继。$\eta$ 属于 $E$。因此对任一 $\alpha\in[\xi,\eta)$，刚找到的整个 $I^i_\epsilon$ 包含在 $[\xi,\eta)$ 中。该段上 $q$ 与 $q_i$ 完全相同，而 $q_i$ 满射到该段。故 $q$ 将 $[\xi,\eta)$ 映入自身并满射到自身，且逐点不大于恒等。$D$ 的首点以下令 $q$ 恒等。

取 $C=D\cup\{0\}$，已记录集合族取 $\bigcup_{i<\delta}\mathcal A_i$。这给出上界。对固定 $i$，充分大的每个 $\xi\in D$ 都有 $i\in J_\xi$，因此保留 $I^i_\xi$ 上的原函数。对于任一固定记录 $X\in\mathcal A_i$，再令 $\xi$ 大于它的列举下标，就在整个 $[\xi,\eta)$ 上保留了它的原像判定。引理得证。

## 4. 两类策略逐一排除

**排除一个 I 策略。** 给定 $p$ 和 $\sigma$。实际作一局，I 依 $\sigma$，II 在每轮以 $Y(\alpha)=X(q_p(\alpha))$ 回答。由于 $q_p(\alpha)\le\alpha$，答复总是可行。在 $\mathcal A_p$ 中增加此次的 $X$。以后任何延伸都保持 $[Y]=[q_p^{-1}(X)]$ 这份记录。

**排除一个 II 策略。** 写成第 1 节的 $F$。给定 $p$，将 $\mathcal A_p$ 列举为至多 $\lambda$ 项。递归取 $C_p$ 中连续严格递增的 $d_\gamma$，$\gamma<\lambda$，从 $d_0=0$ 开始。给定 $d_\gamma$，在 $C_p$ 中严格高于 $\min(C_p\setminus(d_\gamma+1))$ 的位置，取一列

$$
                   r_{\gamma,0}<r_{\gamma,1}<\cdots
$$

使它们对 $\mathcal A_p$ 中所有下标小于 $\gamma$ 的记录有完全相同的成员关系。可以做到，因为相应型别数至多 $2^{|\gamma|}<\lambda$，这里用到强不可达性。取 $d_{\gamma+1}$ 高于这列的上确界。各极限步取并。

先固定 $X=\{r_{\gamma,1}:\gamma<\lambda\}$。取新 club 为 $\{d_\gamma:\gamma<\lambda\}$。每个 $[d_\gamma,d_{\gamma+1})$ 内按以下办法修改 $q_p$。简写 $r_n=r_{\gamma,n}$。这些点原来都有 $q_p(r_n)=r_n$。

* 若 $F(X)(r_1)=0$，保持整段不动。
* 若 $F(X)(r_1)=1$，令 $q'(r_n)=r_{n-1}$，$1\le n<\omega$，其他点不动。

第二种情形仍满射到整段，因为每个原来可能失去原像的 $r_n$ 都有 $r_{n+1}$ 作新原像。两种情形都有

$$
                         F(X)(r_1)\ne X(q'(r_1)).
$$

新函数始终逐点不大于恒等。各个 $I^p_{d_\gamma}$ 完全未动，每个固定旧记录的原像在充分晚的所有段也未动。因而将 $X$ 增入记录就得到一个延伸，且 $[F(X)]\ne[(q')^{-1}(X)]$ 会永久保持。事实上这一操作对任一指定的 $F$ 都可用，只是在列举全部对手时需要计数限制。

**递归。** 从恒等映射及 $C=\lambda$ 开始，递增长度 $\lambda^+$。每一阶段可同时处理一个 I 策略、一个 II 策略和一份任意待加入的记录。因为 $2^{<\lambda}=\lambda$，各方策略总数至多 $2^\lambda=\lambda^+$。在极限步取长度至多为 $\lambda$ 的共尾子列，用第 3 节引理。每份记录 $X$ 一旦出现就令 $h([X])=[q_p^{-1}(X)]$。任何至多 $\lambda$ 份记录都会同时在某一阶段出现。各 $q_p$ 都将有界集拉回有界集，并满射到 $\lambda$。这说明 $h$ 良定义，保 Boolean 运算且为单射。第 1 节的全部要求已经满足。

## 5. 从小族的闭包得到开集表

令

$$
                       R=\{(X,Y):[Y]=h([X])\}.
$$

若 $B\subseteq R$ 且 $|B|<\lambda$，则它在有限柱集乘积拓扑下的闭包仍包含于 $R$。取 $(X,Y)\in\overline B$，找一个 $p$ 同时记录 $X$ 和 $B$ 中所有第一坐标。对每个 $(X',Y')\in B$ 都有 $Y'(\alpha)=X'(q_p(\alpha))$ 在某界以后成立。由 $\lambda$ 正则性，可给出一个共同界。每个界以上的等式只检查两位，因而对 $(X,Y)$ 也成立。于是 $(X,Y)\in R$。

现在列举 $R=\{z_\xi:\xi<\lambda^+\}$，允许重复。对每个 $a<\lambda^+$，取 $\langle H_{a,b}:b<\lambda\rangle$ 递增，每项是 $a$ 的大小小于 $\lambda$ 的子集，并为 $a$。令

$$
                         O_{a,b}=(2^\lambda\times2^\lambda)
                               \setminus\overline{\{z_\xi:\xi\in H_{a,b}\}}.
$$

若一局在 $R$ 外，则属于所有这些开集。若它等于 $z_\xi$，那么每个 $a>\xi$ 处，自某个 $b$ 起它都不属于相应开集。故 (1) 恰好是 $R$ 的补。第 1 节已证该游戏不确定。

## 6. 对强迫保持要求的含义

任一 ZFC 宇宙只要有强不可达 $\lambda$，就能再作小于 $\lambda^+$ 闭的坍缩，将 $(2^\lambda)^{\rm old}$ 压到 $\lambda^+$。不加入长度至多 $\lambda$ 的序数列，保持 $\lambda$ 强不可达，扩张中 $2^\lambda=\lambda^+$。于是新规则中已有上述反例。因此在能够达到这种 ZFC 扩张的地面中，[95](95-ordered-cofinalities.md) 关于任意扩张中任意新游戏的结论不能推广到允许两个不可数正则基数反向排列的情况。

这不排除更细的正面结论，例如在 $\omega_1$ 或较小的正则基数上限制两个指标，或对每一个给定的已选地面游戏另找强迫保持判据。这里没有证明若干个反向双重量词的固定地面游戏在特定强迫下会改变胜方。
