# 91　极限处的固定测度、任意长相同前缀和不可合并性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 [90](90-successive-reflection-with-one-extra-rank.md) 的
$\mathsf C_{<\omega}(L,U,E)$ 成立。因此对同一张高处表 $E$，在每个有限复杂度 $n$ 都有足够多的入射图 $t$ 满足 $\mathsf{El}_n(t)$。本篇证明比 90 式 (5) 更强的结果。在 $U$ 几乎处处，同一测度上的实际入射图形成一个非空子族，其中**每一张**图的任意有限长前缀，都能由子族内任意高复杂度的图实现。若 $L$ 最小，则没有一张低处表能统一实现所有级别。

## 一　一个不动点

记 $\mathcal T_n=\{t\in\mathcal T_E:\mathsf{El}_n(t)\}$。允许先固定 $\mathcal H\subseteq\mathcal T_E$，只要求对每个 $n<\omega$，$\mathcal H\cap\mathcal T_n$ 都给出 86 式 (2) 的全部覆盖。例如可要求整族的像都包含预先指定的一个小批输入，或都在预先指定的若干图之上，只要这些图由 $V_L$ 中一个集合编号。固定 $Y\in U$ 后还可要求临界点属于 $Y$。

对 $t\in\mathcal H$，令

$$
          w(t,m,n)=
             (\operatorname{crit}(t),U_t,E^t\restriction m,n)
                                          \qquad(m,n<\omega).
$$

它属于 $V_L$。称 $s$ 满足 $w(t,m,n)$，若

$$
        \operatorname{crit}(s)=\operatorname{crit}(t),\quad
        U_s=U_t,\quad E^s\restriction m=E^t\restriction m,\quad
        \mathsf{El}_n(s).
$$

从 $W_0=\mathcal H$ 递减，取

$$
     W_{\alpha+1}=\{t\in W_\alpha:
            \forall m,n<\omega\ \exists s\in W_\alpha\
                                 [s\text{ 满足 }w(t,m,n)]\},
$$

极限取交，记稳定集为 $W$。这是在一集合上删去元素的递归，按幂集的 Hartogs 数必稳定。

**结论**　每个 $W\cap\mathcal T_k$ 仍给出全部覆盖。

## 二　只记录秩的比较

对要求 $w$，令 $\delta(w)$ 为最小的 $\alpha$ 使 $W_\alpha$ 中没有满足 $w$ 的图。若不存在则用大于全部序数值的标记 $\infty$。把下列两种判定用标签合成一个 $Q\subseteq V_L$：

* $\delta(w)\ne\infty$。
* $\delta(w)\le\delta(w')$。

这里可对所有 $a<L$、$D$、有限表前缀和自然数组成的 $V_L$ 内四元组作判定。秩值本身可以很大，编码只用比较。

取 $t\in\mathcal H$ 且 $Q\in\operatorname{ran}t$。对每个 $s>t$ 且 $s\in\mathcal H$，由 [89 式 (3)](89-shifting-over-all-high-parameters.md) 可知

$$
        r_{ts}(w(t,m,n))=w(s,m,n)
$$

且所有这些要求之间的比较及是否有序数值在两侧完全一样。确实，单独每一对要求都在 $V_{a+\theta}$ 内，$a=\operatorname{crit}(t)$，并有 $r_{ts}(E^t_j)=E^s_j$ 对全部 $j$ 成立。

若对 $t$ 有某个要求的秩是序数，取使它最小的一对 $(m,n)$。从 $\mathcal H\cap\mathcal T_n$ 取 $s>t$，由上段，同一对也使 $s$ 的各个要求的秩最小。记该最小序数为 $\beta$。则 $s\in W_\beta$。这是因为每个 $\xi<\beta$ 时，$s$ 的所有要求都能在 $W_\xi$ 中满足，归纳并在极限处取交即可。但 $s$ 自己满足 $w(s,m,n)$，违反 $\beta$ 的定义。

因此 $t$ 的全部要求的秩都是 $\infty$，同样的归纳说明 $t\in W$。给定任一小批输入，同时把 $Q$ 放入这批输入，只用 $\mathcal H\cap\mathcal T_k$ 的覆盖，就得到所称结论。

## 三　落在低处的表族

给定 $t\in W$，置 $a=\operatorname{crit}(t)$、$D=U_t$。定义

$$
          \mathcal B=\{E^s:s\in W,\
                    \operatorname{crit}(s)=a,\ U_s=D,\
                                               \mathsf{El}_1(s)\}.
$$

$\mathcal B$ 非空，且在 $V_L$ 内，因为这些表都是 $V_{a+\theta}$ 的子集。由不动点和 90 的逐级反射，

$$
\begin{split}
      &\forall F\in\mathcal B\quad \mathsf C_0(a,D,F),\\
      &\forall F\in\mathcal B\quad\forall m,n<\omega\
        \exists F'\in\mathcal B\quad
          F'\restriction m=F\restriction m
                    \ \land\ \mathsf C_n(a,D,F').
\end{split}                                                      \tag{1}
$$

第二行对给出 $F$ 的图施以复杂度 $n+1$ 的要求即可。由第一节，存在这样 $D,\mathcal B$ 的高度 $a$ 组成 $U$ 大集。验证 (1) 本身不必在 $V_L$ 中拥有 $W$ 或原来那些指向 $L$ 的图。

## 四　最小高度的强制分歧

取 $L$ 为存在某个 $U,E$ 满足 $\mathsf C_{<\omega}(L,U,E)$ 的最小高度。在它以下，任意 $a,D,F$ 必有某个 $n$ 使 $\mathsf C_n(a,D,F)$ 失败。因此 (1) 的每个 $F$ 和每个 $m$ 都有一个不同的 $F'\in\mathcal B$ 与它共享前 $m$ 项。可要求 $F'$ 达到任意预定的级别以上，只须把要求的级别抬到 $F$ 首次失败的级别或更高。

由此得到一个具体的不可合并结论。在同一个 $a,D$ 上即使有非空表族，族内每个成员都对应真实入射图，任意长的有限前缀都能在族内达到任意有限级别，仍然没有**任何**表能在这个高度同时实现全部级别。在最小高度以下，90 式 (5) 中的表不能改为统一的一张。这里的不动点也没有给出按自然数依次选取的整列见证。
