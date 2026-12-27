# 值域不能互含低图，及极限中被排除的真提升

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [23](23-iterated-root-support.md)、[26](26-common-application.md)、[28](28-seed-hulls.md)、[52](52-internal-seed-sets.md)。$Y=V_{\lambda_*}^P$，$X_*=V_{\lambda_*+1}^P$。$R(a)$ 表示 $a^+$ 在 $X_*$ 上的值域。若 $a$ 是高层真图，也用此记号指其在 $X_*$ 上的值域。

## 1. 单次互斥

设 $a,b\in X_*$ 是 $Y$ 上非平凡初等嵌入的低图，$a^+,b^+$ 在 $X_*$ 上初等，临界列均共尾于 $\lambda_*$。则

$$
                a\in R(b)\quad\Longrightarrow\quad b\notin R(a).
                                                                    \tag{1}
$$

结论不需要高层提升。也适用于原始底集 $X$ 和原高度 $\lambda$。

假设两种所属同时成立。由 $a\in R(b)$，对任意 $z\in X_*$，

$$
                    z\in R(b)\iff a^+(z)\in R(b).
$$

向右由初等子结构对自然延拓求值封闭，向左由单射性和唯一原像封闭。因此

$$
       a^+[R(b)]=R(a)\cap R(b)=b^+[R(a)] .
$$

两个普通复合是同一个传递集合结构到同一值域的同构，故相同。设 $\alpha=\operatorname{crit}a,\beta=\operatorname{crit}b$。若 $\alpha=\beta$，$a\in R(b)$ 迫使 $\alpha$ 在 $b$ 的值域内，矛盾。交换记号可设 $\alpha<\beta$。因 $a,b$ 交换，$b$ 固定每一项 $a^{\circ n}(\alpha)$。其中有大于 $\beta$ 的项，和 $b$ 的临界列共尾矛盾。

## 2. 反复排除

在 $N$ 中取 $H_*$ 上真图 $w$，低图 $w_0=w|Y$。设 $A$ 无限，并且

$$
                     w\in D_A,\qquad w\cdot w=k .
$$

则

$$
                       w_0\notin K_\infty^A .
                                                                    \tag{2}
$$

更强地，对某个 $n_0$，有 $w_0\notin K_n^A$ 对每个 $n\ge n_0$ 成立。若 $w_0\in I_{a_n}[X]$，则在这个 $n$ 就已排除。

事实上由 28 可取有限 $E\subseteq A$ 使 $w\in O_E$，并有

$$
                 g_E[X_*]\subseteq R(w).
$$

取 $m$ 使 $E\subseteq\{a_j:j<m\}$。对每个 $l\ge m$，因 $d_l^A$ 在之前全部保留位的值域内，有

$$
                  d_l^A\in g_E[X_*]\subseteq R(w).
$$

由 (1)，$w_0\notin R(d_l^A)$，得到 (2)。这里 $d_l^A$ 是 $z_{\{a_0,\ldots,a_l\}}$ 的低图，故有 23 给出的真提升，其应用平方为 $k_l$，临界列共尾。

最后只须对 $w_0\in I_{a_n}[X]$ 的 $n$，使用 52 式 (4) 并令其中的 $m=n$。充分大的 $n$ 都满足这个条件。此处没有用 $w\in O_E$ 推出 $w_0$ 属于某个只依赖 $E$ 的阶段值域。

同样的证明适用于

$$
              w\in D_A,\quad w\cdot w=k_b,\quad
                          w\cdot k=k_b\cdot k
                                                                  \tag{3}
$$

的情形，因 28 §4 同样给出所需的有限支撑及值域包含。该附加条件不可省略地直接套用这条证明，例如 $w=k$ 满足 $w\cdot w=k_1$，但 $k|Y$ 在全部 $K_\infty^A$ 中。后一个所属由 23 §1 的 $z_S\cdot k=k_{|S|-1}\cdot k$ 及等化子得出。

## 3. 失完备种子

若 $A$ 还余无限，由 [50](50-complete-seeds.md) 至 52，(2) 表明对于每一张 $D_A$ 中的真 $k$ 根 $w$，在所有充分高的普通幂 $F^{\circ n}$ 下，$w_0$ 作为 $X_*$ 上种子导出的超滤子均在 $M$ 失去可数完备性。并且在每个 $M_D$，$D\supseteq A$ 且 $D\setminus A$ 无限，都失去此性质。这里 $F=J_0^A$ 在 $M_A$ 内计算。

取 $A=\omega$ 时，(2) 直接说 $K_\infty^\omega$ 不含 $N$ 中任何真 $k$ 根的低图。相反 $Y\cup I_0[X]\subseteq K_\infty^\omega$。前者由 $d_l$ 的临界点趋于 $\lambda_*$，后者由 $I_0[X]$ 在每个 $g_{[0,l+1)}$ 的值域内，以及

$$
          g_{[0,l+1)}=(g_{[0,l)}\cdot v_l)\circ g_{[0,l)} .
$$

这个排除依赖高层真图的有限支撑和共同值域性质，不能由此排除只在 $X_*$ 上初等的低图平方根。
