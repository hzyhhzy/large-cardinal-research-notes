# 一个模型只取临界点列时的全部两两交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [76](76-block-model-order.md)、[77](77-critical-model-order.md)。设 $\mathcal A,\mathcal B$ 都来自 [75 §3](75-shared-coordinates.md) 的分组。写 $(S_i)_i$ 为 $\mathcal A$ 的实际输出块，$(T_i)_i$ 为 $\mathcal B$ 的实际输出块。置

$$
 \begin{aligned}
       I &=\{i:(\exists j)\ S_i=T_j\},\\
       H &=\{i:S_i\text{ 可按 }\mathcal B\text{ 的 }76\text{ §1 规则取得}\}.
 \end{aligned}
$$

即若 $\delta_{\mathcal B}=0$，第二行只要求 $S_i$ 的每个下标都由 $\mathcal B$ 用到。否则要求 $S_i$ 形如 76 式 (1)，其中的因子及输出下标取自 $\mathcal B$。写 $\vec u=\vec\rho_{\mathcal A}$，子列记为 $\vec u_J$。则

$$
 \boxed{\qquad
    K_{\mathcal A}\cap K_{\mathcal B}=G[\vec u_I],\qquad
    K_{\mathcal A}\cap L_{\mathcal B}=G[\vec u_H].
    \qquad}                                                        \tag{1}
$$

特别地，若两套单输出组的高度均最终为正，两种交就是同一模型。此处对两个 $L$ 模型的交没有这样断言。

## 1　从旧集合的子集到任意秩

更一般地，设 $U$ 是任意包含 $G$ 的传递 ZF 内模型，且有 $J\subseteq\omega$ 使

$$
                 \vec u_D\in U\iff D\subseteq^*J
                           \qquad(D\in\mathcal P(\omega)^G).       \tag{2}
$$

则

$$
                       K_{\mathcal A}\cap U=G[\vec u_J].
$$

事实上右边 $T=G[\vec u_J]$ 由 (2) 包含于左边。若 $E\in G$，$Z\subseteq E$ 在左边，则由 [78](78-normal-intermediate.md) 有 $D\in\mathcal P(\omega)^G$ 使 $G[Z]=G[\vec u_D]$。故 $\vec u_D\in U$，用 (2) 即得 $Z\in T$。

对一般 $z\in K_{\mathcal A}\cap U$ 作秩归纳，已有 $z\subseteq T$。取足够高的 $V_\alpha^T$ 包含 $z$ 的全部成员。$T$ 是 $G$ 上树强迫扩张，因 77 式 (2) 证明中的逐项投影论证可忽略未选项，即在这些位置只留一个常值。保留常值的树强迫与相应子列的树强迫等价，直接跳过唯一后继即可。若只保留有限项则 $T=G$。

取 $V_\alpha^T$ 的一个地面名字，用其所有可能的成员名字构成 $E\in G$。于是

$$
                     Z=\{\sigma\in E:\sigma[\vec u_J]\in z\}
$$

在左边，由上段得 $Z\in T$。对这些名字用同一泛型求值便得 $z\in T$。这一论证不要求 $E$ 或 $V_\alpha^T$ 可良序，也不要求预先知道左边满足 ZF。

## 2　应用

对 $U=K_{\mathcal B}$，(2) 来自 77 式 (1) 的第二行，取 $J=I$。对 $U=L_{\mathcal B}$，用同式首行和 76 §1，取 $J=H$。子列无限时，其块的最小下标仍趋于无穷，故满足 77 对左侧块列的条件。有限子列本在 $G$。这证明 (1)。

同样，任一非空族的 $K,L$ 模型中若至少有一个 $K_{\mathcal A}$，将它与其余各个模型先作两两交，就把整个交化成

$$
                    \bigcap_{J\in\mathcal F}G[\vec u_J].           \tag{3}
$$

其中 $\mathcal F$ 仅由下标数据计算。不能把 (3) 中的 $\mathcal F$ 一律换成它的逐点交，因为各模型只取决于下标模有限的类。
