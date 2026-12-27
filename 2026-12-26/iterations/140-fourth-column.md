# 每个可用底集上的第四条种子列和共同不可分辨元

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

固定 [136](136-all-base-common-trace.md) 的 $T$，令 $K=L(V_\lambda,T)$，$K_*=L(Y,I_0(T))$。给 $K_*$ 取标记传递底集 $Z_*$，包括 $Y,I_0(T)$ 和所有成员。记

$$
    \gamma=\gamma_0=\sup_{i<\kappa}e_i,\qquad
    \gamma_m=\sup_{i<\kappa_m}e_i,\qquad \mu=\sup_{i<\lambda}e_i .
$$

**定理。** 在 $K_*$ 中存在 [139](139-critical-spectrum.md) 意义的外部不可分辨元类 $\mathcal C$，首项为 $\gamma$，且

$$
             \gamma_m,\beta_m,\mu\in\mathcal C\qquad(m<\omega).
                                                                  \tag{1}
$$

$\mathcal C$ 的每个在 $[\gamma,\mu)$ 内的元素都属于 [138](138-all-base-joint-types.md) 的 $\mathcal I_K$。特别

$$
       D_\gamma\cap K=D_a\cap K=D_\beta\cap K=D_\eta\cap K,
           \qquad D_\gamma=\{A\in\mathcal P^M(\gamma):\gamma\in J(A)\}.
                                                                  \tag{2}
$$

而 $S\cap\mu\notin K_*$，这里 $S$ 是 $M$ 的共尾度至多 $\lambda$ 的判据。

## 1. 在同一模型上实现两列临界点

每个 $E_j$ 限制为 $K_*$ 上逐点固定所写底集的初等自映射，见 136 第 1 节。对 $d_j$ 需要另作一次编码。

在 $M$ 取双射 $p:\lambda\to Y$，把拉回的隶属关系编码为 $w\in X$。取

$$
               Q=\{p^{-1}[z]:z\in I_0(T)\}\subseteq X .
$$

用 $\lambda$ 子集自然作为 $X$ 的成员。对每个 $j$，

$$
          J_j(I_0(T))=I_0(T)=U_j(I_0(T)),\qquad
                     J_j(p)=U_j(p).
$$

第一行由 $I_0(T)=B(T)$ 及 136。第二个等号组用 $p$ 的有界关系码 $w$ 取像，再作传递坍缩，见 [89 §3](89-sparse-bounded-bases.md)。由此 $J_j(Q)=U_j(Q)$，再加 $w$ 作标记仍满足这一条件。

从 $J_j$ 作 [104](104-common-constructible-actions.md)，得到 $d_j$ 在 $L(V_\lambda,w,Q)$ 上的初等自映射，它固定 $w,Q$ 及各成员，逐点固定 $V_\lambda$。所以 $p,Y,I_0(T)$ 也被固定，$Y$ 和 $I_0(T)$ 的成员被逐点固定。限制到 $K_*$ 便得到临界点 $\gamma_j$ 的初等自映射。取 $j=0$，$\gamma$ 处的导出测度为 $D_a\cap K_*$，由 136 式 (4) 用于这个新的编码底集。于是可用 135、139 构造 $\mathcal C$。

## 2. 足够高的参数

每个 $E_j,d_j$ 固定外层的所有充分大的 $\delta=(2^\chi)^+$。事实上在序数上

$$
                    E_j\le J_j\le I_j\le I_0,\qquad d_j\le I_j .
$$

而 $I_0$ 的每个值以下的序数由 $M$ 函数在有限多个首极限种子上求值得到，函数域为 $X$ 的有限幂。取外层 $\chi\ge|X|$，则 $I_0(\xi)<\delta$ 对每个 $\xi<\delta$ 成立，因这类取值在 $\xi$ 内的代表至多 $2^\chi$ 个。取值于 $\delta$ 的代表各自有界，故 $I_0(\delta)=\delta$。按 139，$\gamma_j,\beta_j$ 都在 $\mathcal C$。取共尾上确界给出 $\mu\in\mathcal C$，证得 (1)。

给 $A\in\mathcal P^K(\gamma)$，用 [135 §5](135-common-normal-trace.md) 的反坍缩论证，可用原底集及其成员、$\gamma+1$ 的成员和上述足够高的有限多个 $\delta$ 给出 $A$。沿 $I_0$ 取像，则 $I_0(A)$ 在 $K_*$ 中的相同定义使用新底集参数、严格小于 $\gamma$ 的序数、$\mu=I_0(\gamma)$ 和同一组高 $\delta$。其中 $I_0[\gamma]\subseteq\gamma$ 是因为 $e_i$（$i<\kappa$）在 $\gamma$ 共尾且被 $I_0$ 固定，见 [121](121-fixed-regular-table.md)。

所有高 $\delta$ 都在 $\mathcal C$。故由不可分辨性，$I_0(A)$ 在 $\mathcal C\cap[\gamma,\mu)$ 上判定恒定。它是否含 $\beta_0$ 正由 $D_\beta$ 判定，见 134 式 (2)，所以该段包含于 $\mathcal I_K$。这一段也含 $\gamma$。又 $I_1(\gamma)=\gamma$，因 $l_1$ 固定各 $e_i$ 且在共尾度 $\kappa<\kappa_1$ 处连续，$q_1$ 固定 $\gamma$。由 $I_0=I_1J$ 得

$$
                         \gamma\in I_0(A)\iff\gamma\in J(A),
$$

证得 (2)。

最后每个 $K_*$ 中的 $\mu$ 子集在 $\mathcal C\cap\mu$ 的尾部恒定，由 139 式 (2)。而 $S$ 含每个 $\gamma_m$，不含每个 $\beta_m$，所以 $S\cap\mu\notin K_*$。

## 3. 两个小投影也有同一迹

取 $g:\kappa\to\gamma$，$g(i)=\sup_{j<i}e_j$。则 $J(g)(\kappa)=\gamma$，故

$$
             D_\gamma=g_*D,\qquad D_\eta=(e|\kappa)_*D ,
$$

其中 $D$ 为 $J$ 导出的 $\kappa$ 正规测度。由 (2)，对每个 $A\in K$、$A\subseteq\gamma$，

$$
             \bigl\{i<\kappa:\ g(i)\in A\iff e_i\in A\bigr\}\in D .
$$

这两个小投影在 $M$ 中由 $S\cap\gamma$ 分开，因为 $\gamma$ 的共尾度为 $\kappa$ 而 $\eta$ 正则。它们在 $K$ 上又与 134 的两个非小集中测度有相同限制。
