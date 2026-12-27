# 交模型上任意旧域函数的覆盖与精确共尾度表

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [62](62-i1-intersection.md)、[63](63-two-low-parts.md)。取 $P_0=M_A$，$P_n=L(T_n)$，$P_\cap=\bigcap_n P_n$，$L_A=L(R_A)$ 为有界种子直极限。于是

$$
                 L_A\subseteq P_\cap\subseteq M_A .
$$

注意 $P_\cap$ 并非任意删去有限首项的 Prikry 子列模型。$P_\cap$ 连原始的 $F|V_\lambda$ 都没有。下文的部分论证也用于 I1 产生的纯有界迭代。

**定理。** 对任意 $D\in L_A$、$f\in P_\cap$，若 $f:D\to L_A$，则有 $L_A$ 中的一个函数族 $(g_\xi:\xi<\lambda_*)$，各 $g_\xi$ 的域为 $D$，以及一列 $\xi_n<\lambda_*$ 属 $L(T_\infty)$，使

$$
              \forall d\in D\quad
                     (\forall^\infty n)\quad
                     g_{\xi_n}(d)=f(d).
                                                                    \tag{1}
$$

特别 $f\in L(R_A,T_\infty)$，并且 $P_\cap$ 中任何旧集合的子集均在 $L(R_A,T_\infty)$。这里旧指属于 $L_A$，没有声称 $P_\cap=L(R_A,T_\infty)$。

若 $\delta$ 是 $L_A$ 中的无限正则基数，则

$$
      \operatorname{cf}^{P_\cap}(\delta)=
        \begin{cases}
             \omega,&\lambda\le\delta<\lambda_* ,\\
             \delta,&\delta<\lambda\text{ 或 }\delta>\lambda_* .
        \end{cases}                                                \tag{2}
$$

当 $\delta>\lambda_*$ 时，$P_\cap$ 的每个 $\delta$ 上 club 都包含 $L_A$ 中的一个 club。特别 $L_A$ 的每个 $\Theta$ 平稳集在交模型中仍然平稳。

## 1. 直极限算子对旧参数最终相同

在 $P_n$ 中，$b_{n,\omega}$ 由低图 $u_n=F_n|V_\lambda$ 一致定义，使用 62、63 的直极限。其目标是 $L_A$，且

$$
                        b_{n,\omega}(u_n)=k|Y.
$$

因此在 $L_A$ 内从 $k|Y$ 做相同定义，得到类映射 $s^\flat$。这是有界种子的直极限，**不**把它认作 $P$ 上真图 $k$ 的完整首次极限。

对 $z\in L_A$ 有

$$
               (\forall^\infty n)\quad b_{n,\omega}(z)=s^\flat(z).
                                                                    \tag{3}
$$

写 $z=b_{m,\omega}(w)$。则对 $n\ge m$，有 $z=b_{n,\omega}(b_{m,n}(w))$。对此式中的求值在 $P_n$ 内施 $b_{n,\omega}$，使用映射的统一定义，得到

$$
      b_{n,\omega}(z)
        = s^\flat\bigl(b_{n,\omega}(b_{m,n}(w))\bigr)=s^\flat(z).
$$

对给定 $f$，令 $f_n=b_{n,\omega}(f)\in L_A$。整列属于 $P_\cap$，因为在任意 $P_m$ 中可由 $u_m,f$ 计算所有 $n\ge m$ 的项，剩余各项已在 $L_A$。同理可在 $P_\cap$ 中使用 $s^\flat$，其定义在 $L_A$ 内，而 $R_A\in P_\cap$。

令 $h_n$ 在 $D$ 上把 $d$ 送到 $f_n(s^\flat(d))$ 沿 $s^\flat$ 的唯一原像。无定义或无原像的输入一律补为 $\varnothing$。每一个 $h_n$ 在 $L_A$，因为上述规则在 $L_A$ 内可计算，整列在 $P_\cap$。对指定 $d$，同时让 (3) 适用于 $d$ 和 $f(d)$，得

$$
                      (\forall^\infty n)\quad h_n(d)=f(d).
$$

## 2. 整列被旧小族覆盖

任何 $M_A$ 内的 $L_A$ 成员列 $(z_n:n<\omega)$ 都被 $L_A$ 内一个大小至多 $\lambda_*$ 的集合覆盖。由 [55](55-bounded-seed-factors.md) 的表示及 $M_A$ 中的可数选择，同时取 $f_n:V_\lambda\to M_A$，$c_n\in Y$ 使

$$
                       z_n=b_A(f_n)(c_n).
$$

在 $L_A$ 中对 $b_A(\vec f)$ 的每项在所有 $Y$ 上求值，所得集合大小至多 $\lambda_*$，因为 $Y$ 在 $L_A$ 中大小为 $\lambda_*$。这个集合已包含每个 $z_n$，没有用到整列 $\vec c$ 在 $L_A$。

用此结论覆盖上一节的 $h_n$。只留域为 $D$ 的函数，取 $L_A$ 的 $\lambda_*$ 枚举 $g$，对每个 $n$ 取 $g$ 给出 $h_n$ 的最小下标 $\xi_n$。此序列属于 $P_\cap$。由 63 式 (3) 的公共枚举，可把该序列编码到 $T_\infty$ 中，所以 $\vec\xi\in L(T_\infty)$。得 (1)。取指示函数即得对旧集合子集的推论。

还有一个直接后果。$M_A$ 中任意 $L_A$ 成员的 $\lambda$ 长列也可同样覆盖，只需用 $M_A$ 的 $\lambda$ 选择并对全部 $\lambda_*$ 个函数求值。因此若 $\delta>\lambda_*$ 在 $L_A$ 正则，则

$$
           \operatorname{cf}^{M_A}\delta>\lambda,\qquad
           \operatorname{cf}^{M}\delta>\lambda .
$$

首式由覆盖，次式由 [极限模型 20 §1](../limit-models/20-regularity-recovery.md) 的 $M_A$ 与 $M$ 共尾度相同。这里未将 (2) 整体推广到 $M_A$。

## 3. 共尾度、基数与 club

对 $\delta>\lambda_*$，若 $P_\cap$ 中有从 $\eta<\delta$ 到 $\delta$ 的共尾函数，由 (1) 在 $L_A$ 中对全部旧候选值取并，总共至多 $|\eta|\cdot\lambda_*<\delta$ 项，故有界，矛盾。相同论证对任意 $L_A$ 中大于 $\lambda_*$ 的基数使用满射代替共尾函数，证明其基数性保持。若 $C\in P_\cap$ 是 $\delta$ 上的 club，对 $f(\xi)=\min(C\setminus(\xi+1))$ 取 (1)。在 $L_A$ 中对每个 $\xi$ 把全部低于 $\delta$ 的候选值取上界再加一，得到严格支配 $f$ 的函数。其极限闭点 club 包含于 $C$。

若 $\lambda\le\delta<\lambda_*$，取 63 的 $E_m$。则 $\delta=\bigcup_m(\delta\cap\operatorname{ran}E_m)$。每个 $E_m$ 在 $Y$，其值域在 $L_A$ 中大小小于 $\lambda$，所以每个交项在 $\delta$ 有界。整列属于 $P_\cap$，取界得到可数共尾列。低于 $\lambda$ 的情形由相同的 $V_\lambda$ 立即得到。$\lambda_*$ 本身在 $L_A$ 已可数共尾。一般极限序数 $\gamma$ 的共尾度按 $\delta=\operatorname{cf}^{L_A}\gamma$ 代入 (2)，使用 $L_A$ 的递增共尾函数即可。

这些证明只用明确的迭代表示及覆盖。这里不从覆盖推出无选择情形的集合强迫扩张结论。

## 4. 与已有迭代覆盖论证的关系

[Koepke 1999，原文引理 4、8 与定理 3](https://www.researchgate.net/publication/237471836_An_Iteration_Model_violating_the_Singular_Cardinals_Hypothesis) 在另一种有限延伸子迭代中已有旧对象的逐点稳定及序数函数的覆盖方法。[正式出版信息](https://doi.org/10.1017/CBO9781107325944.007)。本稿式 (3) 属于相同的直极限计算。此处所用底模无全选择，种子大小换成 $\lambda_*$，(1) 还明确给出任意旧域上的逐点最终值表示及指标列所在模型。
