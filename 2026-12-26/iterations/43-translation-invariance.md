# 一步平移不改变新极限在共同参数上的真值

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿去掉 [42](42-periodic-quotient.md) 后三节中关于首次极限结论的周期性假设。42 §1 对 $M$ 的真值表仍是单独的结果。

任取无限 $A\subseteq\omega$，$A+1=\{a+1:a\in A\}$，$W_A$ 由 [09](09-first-limit-enlargement.md) 给出，$P_A'=L(W_A)$。仍有 $X_*\subseteq W_A$，两者共同的低秩宇宙是 $Y$。以下各个 $P_A'$ 都是 $M$ 中由参数定义的内部类。

## 1. 无条件的真值及旧参数

由 09 的定义，$W_A$ 只依赖保留根的尾列，故有限对称差不改变 $W_A$。而每个 $J_b$ 把第 $b$ 项起的根向后移一位。因此对每个 $b$，

$$
                         J_b(W_A)=W_{A+1}.
                         \tag{1}
$$

这里在整个 $M$ 内取像，不声称 $J_b[W_A]=W_{A+1}$。

取固定公式 $\varphi$，有限元组 $x$ 来自 $G$ 且参数属于相应内部类，并取序数元组 $\xi$。因为所有 $G$ 的成员和所有序数都由充分晚的 $J_b$ 固定，由 (1) 得

$$
           P_A'\models\varphi(x,\xi)
               \iff P_{A+1}'\models\varphi(x,\xi).
               \tag{2}
$$

参数的归属本身也可这样比较。对 $X_*$ 参数无需额外判断，因为每个 $W_A$ 都包含它的所有成员。类似地，对固定 $\gamma$ 及有限长度 $m,n$，

$$
 T_A=\{(x,\xi)\in X_*^m\times\gamma^n:P_A'\models\varphi(x,\xi)\}
                =T_{A+1}\in G .
                \tag{3}
$$

事实上充分晚的 $J_b$ 把 $T_A$ 送到 $T_{A+1}$，由 (2) 已知它们相等。$T_A$ 的成员均在 $G$ 内，故由遗传最终固定得到 (3)。若 $\gamma<\Theta$，则 $T_A\in P$，用 $P,G$ 的有界关系一致。对于 $G_A'=L(W_A,\mathcal R)$ 也可如此，$\mathcal R$ 是 $M$ 的正则表。当 $W_A$ 由原底集真见证的迭代给出时，$G_A'$ 正是相应的扩张底，见 [极限模型 20](../limit-models/20-regularity-recovery.md)。

## 2. 新底集上的真图

令 $z$ 是 $N$ 中作用于 $L_\Theta(W_A)$ 的真见证。假设相关 $\Theta$、好层和真提升唯一性成立，例如 $W_A$ 由 [39](39-sparse-hypothetical-lift.md) 的原底集见证 $u$ 得到时。设低码 $c\in X_*$。若 $J_b(c)=c$ 对所有 $b\ge r$ 成立，则

$$
                   z|\Theta\in O_{[0,r)}.
                   \tag{4}
$$

加强地，若 $z\in D_D$，则

$$
                   z|\Theta\in O_{D\cap[0,r)}.
                   \tag{5}
$$

对 $b\ge r$，在 $N$ 的单项删除 $h_b$ 下，$h_b(z)$ 都是在同一 $L_\Theta(W_{A+1})$ 上、具有同一低码 $c$ 的真图。因这些目标模型都包含于 $N$，得到一张共同的图 $z'$。对于给定 $\xi,\eta<\Theta$，取充分大的 $b$ 固定 $\xi,\eta$，立刻有 $z(\xi)=\eta\iff z'(\xi)=\eta$。于是

$$
              h_b(z|\Theta)=z|\Theta\qquad(b\ge r).
$$

这里固定的是序数图，整张 $z$ 的定义域可以改变。按 [主 28 §2](../main/28-finite-support.md)，用混合极限 $H_r$ 读回

$$
       z(\xi)=\eta \iff H_r(z|\Theta)(s(\xi))=s(\eta).
$$

得 (4)。若另有 $z\in D_D$，则 [18 式 (2)](18-reducing-intersections.md) 给出 $H_r(z|\Theta)\in O_{D\cap[0,r)}$，故 (5) 成立。

## 3. 稀疏低码有真提升时

若 39 的 $u\in N$ 存在，记 $v'_j$ 为其 $W_A$ 上的第 $j$ 根，$k'$ 为其极限见证。则无需 $A$ 周期，有

$$
         k'|\Theta\in G,\qquad v'_j|\Theta\in O_{\{a_j\}},\qquad
         v_{a_j}[\Theta]\subseteq v'_j[\Theta].
         \tag{6}
$$

事实上 $k'$ 的低码是所有 $J_b$ 都固定的 $k|Y$。$v'_j$ 的低码是 $x_{a_j}$，对 $b>a_j$ 均固定，且 $v'_j\in D_{A_j}$，因为 $u_j\in D_{A_j}$，这里 $A_j=\{a_i:i\ge j\}$。故取 $r=a_j+1$ 应用 (5) 即可。最后一个包含由 [36](36-stationary-indices.md) 在两个底集上的版本得出，见 42 式 (8)。

同理，对任意 $D\subseteq\omega$，$M[\vec v'_D]\subseteq D_{f[D]}$，其中 $f$ 递增枚举 $A$。确实 (6) 给出每个单项的序数图在右边，按 [主 29](../main/29-support-of-lifts.md) 的可数序列闭包，整列也在右边，结合底集和低码即能恢复全部真图。未证明反向。
