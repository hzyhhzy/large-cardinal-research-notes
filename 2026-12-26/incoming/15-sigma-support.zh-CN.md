# 15　有限层公共正性与可数闭包的精确分界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍使用 [11](11-fixed-profile.zh-CN.md) 的逐层正规测度族 $E_n(b)$，只固定一处闭高度 b。令

$$
   T_n=\bigcup E_n(b),\qquad I_n=\mathcal P(b)\setminus T_n,\qquad
   F_n=\{X\subseteq b:b\setminus X\in I_n\}.
$$

于是 $I_n$ 递增，每个 $F_n$ 是对应层的共同滤子。本文在 ZF 内区分下列条件

$$
   T_\infty=\bigcap_{n<\omega}T_n,\qquad
   T_\sigma=\{Y\subseteq b:\text{不存在 }\langle X_n:n<\omega\rangle
                \text{ 使 } X_n\in I_n,\ Y\subseteq\bigcup_nX_n\}.
$$

无选择时只对明确存在的覆盖列量化，不预设这些覆盖所定义的零集族已在任取可数并下封闭。

## 一　一个公共真实高图强制两个条件有别

假定有 $p:V_{\Gamma+\omega}\prec V_{\Gamma+\omega}$ 固定 $\Gamma,U$，临界点 b。记 $D=D_p$。给定任一 $Y\in D$，有

$$
                Y\in T_\sigma,\qquad
         (\exists Z\subseteq Y)\quad Z\in T_\infty\setminus T_\sigma.
 \tag{1}
$$

而且 Z 有一列明示的覆盖，其第 n 项已经在第 n 层为零。

第一式因 $D\in E_n(b)$ 对每个 n 成立及 D 的可数完备性。为证第二式，用 [12](12-split-open-sets.zh-CN.md) 的递归，把判据替换为 $T_\infty(\xi)=\bigcap_n\bigcup E_n(\xi)$。即令

$$
 \xi\in W\quad\Longleftrightarrow\quad
              (Y\cap\xi)\setminus W\in T_\infty(\xi)
              \qquad(\xi\le b).
$$

由于 p 逐层固定判据，沿 p 搬运这项递归，在 b 处仍读到 $T_\infty(b)$。故 $b\in W$ 当且仅当 $W\cap b\in D$。若两者皆否，则 $Y\setminus W\in D$，从而该集合属于 $T_\infty$，矛盾。于是 $Z=Y\setminus W$ 属于 $T_\infty$。

对每个 $\xi\in Z$ 取最小的 $n(\xi)$ 使

$$
                Z\cap\xi\notin T_{n(\xi)}(\xi).
$$

这个最小值由 W 的递归存在。若 $X_n=\{\xi\in Z:n(\xi)=n\}$ 在第 $n+1$ 层某个 D' 中为大，取产生 D' 的 q。沿 q 搬运该单层失败断言，在 b 处得到 $Z\notin T_n$，矛盾。因此 $X_n\in I_{n+1}$。把空集放在第零项，后面各项依次放 $X_n$，便是所需覆盖。这个证明没有选择一列测度。

## 二　可数覆盖恰好检测所有 b 完备超滤的共同逼近

现在只假定某个 $E_j(b)$ 非空，取其中任一见证图 p。特别它能作用于 b 以上所需的有限秩层。以下给出等价刻画

$$
 \boxed{\quad
 Y\in T_\sigma
 \ \Longleftrightarrow\
 \exists B\ \bigl(B\text{ 是 b 完备超滤},\
          Y\in B,\ B\in\bigcap_n\overline{E_n(b)}\bigr).
 \quad}                                                        \tag{2}
$$

这里闭包用 [12](12-split-open-sets.zh-CN.md) 的基本开集。结论并没有要求 B 正规。

向左立即由可数完备性及 $B\cap I_n=\varnothing$。反向设 $Y\in T_\sigma$，因而所有层非空。令 $d=p(b)$。在目标中，对各 n 令

$$
                  A_n=\bigcap_{X\in F_n}p(X).
$$

则 $A_n\in p(F_n)$。一种直接核验是取任一 $B'\in p(E_n(b))$，它是 d 完备超滤且含每个 $p(X), X\in F_n$。在 d 中按属于哪些 $p(X)$ 分型，各型按最小点良序，因类型可以注入 $\mathcal P(F_n)$，型数严格小于封闭高度 d。每个未落入全部 $p(X)$ 的类型都不是 $B'$ 大集，于是 $A_n\in B'$。这对每个 $B'$ 成立，给出断言。该分型论证只用 $F_n$ 的秩有界于 d。

由 $Y\in T_\sigma$，任一列 $C_n\in F_n$ 的交都与 Y 相遇。把这句话连同整个表送入目标。前述 $A_n$ 构成其中一列合法输入，所以

$$
               p(Y)\cap\bigcap_n A_n\ne\varnothing .
$$

所有集合的秩都只超过 d 有限层，在 [11](11-fixed-profile.zh-CN.md) 的环境中足够。取交中最小的 $\delta$。令

$$
                B=\{X\subseteq b:\delta\in p(X)\}.
$$

它 b 完备，含 Y 及所有 $F_n$，从而与每个 $I_n$ 不相交。得证。

证明中没有要求 p 固定全层表。使用的全表是像参数 $p(\langle F_n\rangle)$，不是在 d 用原参数计算的另一套滤子。必要时也可只使用任一能作用于这些有限层的外图。

## 三　能反射的正性

若 $B\in\bigcap_n\overline{E_n(b)}$ 是可数完备超滤，给定 $Y\in B$，则

$$
        \{\xi<b:Y\cap\xi\in T_\infty(\xi)\}\in B.
 \tag{3}
$$

对固定 n，令 $X_n=\{\xi<b:Y\cap\xi\notin T_n(\xi)\}$。若 $X_n\in B$，则 $Y\cap X_n\in B$。由闭包，有第 $n+1$ 层的真实测度含此交。其见证图搬运 $X_n$ 的定义在 b 处读出 $Y\notin T_n$，但该测度本身也属于第 n 层，矛盾。最后取可数交。

(1) 表明从 (3) 的结论直接把 $T_\infty$ 当成 $T_\sigma$ 会丢失真实障碍。(2) 的非正规 B 也不自动给出对任意局部覆盖的共同选取。例如若在 b 的种子处有一条 $b\to\omega$ 的覆盖函数，其各截段可作为整体的原像来检验。对于 $\delta>b$ 的种子，同一办法至多恢复到 b 的截段，并不保证恢复整个 $\delta\to\omega$ 的函数。本文没有补出这种选取。
