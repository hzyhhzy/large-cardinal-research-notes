# 17　新增谓词的内在判据与再一次超滤判定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [16](16-second-order-collapse.md) 的记号。$D$ 是 $r$ 在 $V_{\theta+1}^U$ 上固定点的传递塌缩，

$$
     j:D\longrightarrow V_{\theta+1}^U,\quad
     j\restriction T(\theta)=i,\quad j(\theta)=\theta .
$$

下文把 $\theta$ 上的二元关系按通常序偶编码为 $T(\theta)$ 的子集。$D$ 中的序列指这种编码在 $D$ 中。$D$ 本身不是宣称满足 ZFC 的内模型。

## 1　从有界截段识别 $D$

对 $A\subseteq T(\theta)$ 置 $A_m=A\cap T(\kappa_m)$。则

$$
    \boxed{A\in D \quad\Longleftrightarrow\quad
     \forall^\infty m\ ( A_m\in S\ \land\ q_m(A_m)=A_{m+1}).} \tag{1}
$$

右边的图等式用的是整个集合的像。

若 $A\in D$，令 $W=j(A)$。由 $W\in J(T(\kappa+1))$，在充分晚各层有

$$
 W=J_m(B_m),\quad B_m\in T(\kappa_m+1),\quad q_m(B_m)=B_{m+1}.
$$

$r(W)=W$ 给出 $r_m(B_m)=B_m$。而对 **任意** $B\in T(\kappa_m+1)$，

$$
 q_m(B)\cap T(\kappa_m)=r_m(B).\tag{2}
$$

因为 $q_m,r_m$ 在 $T(\kappa_m)$ 上相同，又有 $q_m[\kappa_m]=r_m[\kappa_m]$ 共尾于 $\kappa_m$，可对每个更低秩段的截段取像，再取并。因此 $B_{m+1}\cap T(\kappa_m)=B_m$。任取 $z\in T(\theta)$，在充分晚各层用 $i(z)=J_m(z)$ 检验，

$$
 z\in A\quad\Longleftrightarrow\quad i(z)\in W
          \quad\Longleftrightarrow\quad z\in B_m .
$$

由各截段相容可知 $A_m=B_m$ 对所有充分晚的 $m$ 同时成立。

反向若有右边的相容尾部，$J_m(A_m)$ 最终同值，且由 (2) 被 $r$ 固定。按上一段逐点检验，其塌缩就是 $A$。顺带有

$$
        \forall^\infty m\quad q_m(A)=A .
        \tag{3}
$$

事实上对于相容尾部的任意 $m$，对所有 $k\ge m$ 有 $q_m(A_k)=A_{k+1}$，因为 $q_m\circ q_j=q_{j+1}\circ q_m$ 对 $j\ge m$ 在所用秩段成立。把各层的并送过去即得 (3)。

## 2　弱正规性及判定集放到哪里

式 (3) 说明 $\kappa_m$ 的尾部对 $D$ 的每个 $\theta$ 子集也有恒定判定。由同一证明可对所有 $D$ 中的关系和函数使用 $I$ 的最终常值。由 $I(\delta)=J(\delta)$，$I\restriction\delta=\mathrm{id}$ 和 $\sup I[\theta]=\theta$，如 [12 §1](12-high-tail.md) 得到相对于 $D$ 中序列的 $\delta$ 完备性和弱正规性。

固定 $A\subseteq\theta^2$ 在 $D$ 中。对充分晚的 $m$ 定义

$$
       B_m=\{\xi<\kappa_m:(\xi,\kappa_m)\in A_{m+1}\}.
$$

$B_m\in S$，且 $q_m(B_m)=B_{m+1}$。这里用到 $q_m(A_{m+1})=A_{m+2}$，但**没有**用到 $B_{m+1}\cap\kappa_m=B_m$。因此 $W=J_m(B_m)$ 最终同值，$W\in V_{\theta+1}^U$。

记 $r_1^*=J(q_1\restriction T(\kappa+1))$。这是 $V_{\theta+1}^U$ 的自图，因 $q_1$ 固定 $\kappa$。有

$$
    \boxed{ r_1^*(W)=W,\qquad
       B:=\{\xi<\theta:\forall^\infty m\ (\xi,\kappa_m)\in A\}
                    =\{\xi<\theta:i(\xi)\in W\}\in U^+. }\tag{4}
$$

事实上 $q_{m+1}$ 固定 $\kappa_m$。由

$$
   q_{m+1}(A_{m+1})=A_{m+2},\qquad
   A_{m+1}=A_{m+2}\cap T(\kappa_{m+1})
$$

不能推出 $q_{m+1}$ 固定 $A_{m+1}$，因为 $q_{m+1}$ 移动 $\kappa_{m+1}$。正确的做法是只看 $A_{m+1}$ 的 $\kappa_m$ 行。$q_{m+1}$ 将其送到 $A_{m+2}$ 的同一行，二者在 $\kappa_m$ 以下相同，故 $q_{m+1}(B_m)=B_m$。结合 $r_1^*=J_m(q_{m+1}\restriction T(\kappa_m+1))$ 即证第一式。第二式逐点把 $i(\xi)$ 写成 $J_m(\xi)$ 检验即可。最后用到 $i\in U^+$ 及 $U\subseteq U^+$。

## 3　原层判定所缺的等式

对 (4) 中的 $W$，下面三项等价。

$$
\begin{aligned}
 &(a)\quad r(W)=W,\\
 &(b)\quad \forall^\infty m\quad B_{m+1}\cap\kappa_m=B_m,\\
 &(c)\quad \forall^\infty m\quad B\cap\kappa_m=B_m .
\end{aligned}
$$

由 (2) 以及 $q_m(B_m)=B_{m+1}$，(a) 与 (b) 等价。(b) 与 (c) 等价来自 $B$ 的逐坐标最终判定。若三项成立则 $B\in D$，因为 $W$ 在 $Y$ 中，其塌缩就是 $B$。若 $A\in S$，这三项由 [16 §4](16-second-order-collapse.md) 成立。对 $A\in D$ 一般情形，(4) 只把 $W$ 放到下一张图的固定点中。

对 $D$ 中的回归函数 $f:\theta\to\theta$ 还有更精确的测试。若它只在尾滤大集上回归，可先在其余点置零。记 $\rho_m=f(\kappa_m)$，则对充分晚的 $m$，

$$
 \rho_m<\kappa_m,\qquad q_m(\rho_m)=\rho_{m+1},\qquad
 q_{m+1}(\rho_m)=\rho_m .
$$

最后一式因为 $q_{m+1}$ 固定 $f$ 和 $\kappa_m$。令 $\rho=J_m(\rho_m)$ 为这些位置的共同极限值。则

$$
 \rho\in \operatorname{Fix}(l_1)\cap\theta,\qquad
 \rho\in\operatorname{Fix}(l_0)\quad\Longleftrightarrow\quad
          \rho_m\text{ 最终恒定}.
$$

后一等价由 $l_0=J_m(q_m\restriction T(\kappa_m))$ 得出。若未恒定，第一次在相容尾部上有 $\rho_m<\rho_{m+1}$ 后，所有以后相邻项都严格增大，因为 $q_m$ 同时将 $\rho_{m+1}$ 送到 $\rho_{m+2}$。又 $\rho_{m+1}<\kappa_m$，其余各项也严格低于这个 $\kappa_m$，因为以后的图都固定它。这个增长情形与弱正规性本身相容。

第 13 篇给出的 $\operatorname{Fix}(l_0)\subsetneq\operatorname{Fix}(l_1)$ 已经说明，不能仅凭 (4) 或回归函数的下一层固定性把结果放回原层。尚未证明这些特殊的 $W$ 或 $\rho$ 真能见证严格差别。
