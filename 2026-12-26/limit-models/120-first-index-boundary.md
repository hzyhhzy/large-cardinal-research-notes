# 临界点处的首个例外和共同不动点集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [119](119-all-veblen-levels.md)。仍用 $D_\rho=q_{0,\rho}|\mathrm{Ord}$、$c(\rho)=D_\rho(\kappa)$、$\rho\star\tau=\rho+D_\rho(\tau)$，以及 $F_\nu=D_{a_\nu}$。定义

$$
                 C=c(\kappa),\qquad
                 \sigma=\sup_{n<\omega}c^{\circ n}(\kappa).
$$

$C$ 在 $N$ 中的共尾度是 $\kappa$，因为 $c$ 严格递增连续。$\sigma$ 是 $c$ 的首个不动点。两者大不相同。

**定理。** 有

$$
 \begin{gathered}
    a_\kappa=\sigma,\qquad F_\kappa=D_\sigma,\qquad
     J(C)=c(J(\kappa))>C,\\
    \operatorname{ran}D_\sigma
       =\bigcap_{\nu<\kappa}\operatorname{Fix}F_\nu
       =\bigcap_{\rho<\kappa}\operatorname{Fix}D_\rho
       =\operatorname{Fix}D_\kappa
       =\bigcap_{\rho<\sigma}\operatorname{Fix}D_\rho .             \tag{1}
 \end{gathered}
$$

所有等式均逐序数理解。在 $\Theta$ 以下可把各图截在 $\Theta$，所有这些长度都严格小于 $\Theta$，用 118 §4 及 $\Theta$ 的正则性即可。

## 1　从临界点开始闭包

由 119 式 (1)，

$$
             D_\rho(c(\tau))=c(\rho+D_\rho(\tau)).                \tag{2}
$$

若 $\rho<\kappa\le\tau$，则 $\rho+D_\rho(\tau)=D_\rho(\tau)$。取 $\rho=1,\tau=\kappa$ 给出 $J(C)>C$。

依 119 式 (2)，$a_\kappa$ 是 $c$ 的不动点，所以不小于 $\sigma$。反过来，对 $\nu<\kappa$ 有 $F_\nu(\kappa)=c(\omega^\nu)\le C$。由 (2) 反复计算，

$$
         F_\nu(c^{\circ n}(\kappa))
           =c^{\circ n}(F_\nu(\kappa))
           \le c^{\circ(n+1)}(\kappa).
$$

取可数上确界可知 $F_\nu(\sigma)=\sigma$。于是 $a_\kappa=F_\kappa(\kappa)\le\sigma$，得等号。特别 $D_{\omega^\kappa}(\kappa)=C$ 并不是第 $\kappa$ 层首个非平凡值。

## 2　整段函数有同一不动点集

$\omega^\nu\ (\nu<\kappa)$ 在 $\kappa$ 共尾。因为 $D_\tau$ 随 $\tau$ 逐点不降，来自迭代转移图不降低序数，(1) 的前两种交相等。第一项等于这些交是 119 的结论。

对所有 $n\ge1$ 有

$$
          D_\kappa^{\circ n}
             =D_{c^{\circ(n-1)}(\kappa)},\qquad
          \kappa\star c^{\circ(n-1)}(\kappa)=c^{\circ n}(\kappa).
                                                                    \tag{3}
$$

第一步由 $\kappa+C=C$，因为 $C>\kappa$ 为加法不可分序数。以后用 (2) 及前一步等式得到 $D_\kappa(c^{\circ m}\kappa)=c^{\circ(m+1)}\kappa$，再左加 $\kappa$ 不变。

由 (3)，$\kappa\star{\cdot}$ 的首个不动点是 $\sigma$，因为从零开始的有限次迭代在这里共尾。故 119 §2 的单元素情形给出
$\operatorname{Fix}D_\kappa=\operatorname{ran}D_\sigma$。而每个 $\rho<\sigma$ 都被 (3) 中某个长度压住，所以 $D_\kappa$ 的每个不动点都被 $D_\rho$ 固定，完成 (1)。

## 3　第一次移位失配恰好发生在 $C$

对 $\theta\ge\kappa$ 和 $0<\rho<\kappa$，由 $i\mapsto\rho+i$ 得 118 中的 $K_{\rho,\theta}$。在所有序数上可用增大的 $\alpha$ 取并，因值域界扩大所给的商是初段嵌入。此处 $\rho+\theta=\theta$。那么

$$
           K_{\rho,\theta}|\!C=D_\rho|\!C,\qquad
           K_{\rho,\theta}(C)=C<D_\rho(C).                        \tag{4}
$$

对 $\xi<C$ 取 $\tau<\kappa$ 使 $\xi<c(\tau)$。在长度 $\tau$、值域界为 $\kappa$ 的商上表示 $\xi$。将支撑原样送入长度 $\theta$ 等于用 $q_{\tau,\theta}$ 取像，因临界点为 $c(\tau)$ 而固定 $\xi$。同理先移到长度 $\rho+\tau$ 后再送入 $\theta$，值低于 $c(\rho+\tau)$，也被固定。由 118 式 (3) 即得 (4) 第一式。

若 $\theta=\kappa$，$C$ 是常值 $\kappa$ 的空支撑项，取值域界 $\kappa+1$ 即可。若 $\theta>\kappa$，$C$ 则由单一位置 $\kappa$ 的种子取临界点给出。确实在第 $\kappa+1$ 个模型中，该种子是起始低图在 $q_{0,\kappa}$ 下的像，临界点为 $C$，再往后 $C$ 固定。普通位置移位固定这个位置。两种情况下 $K_{\rho,\theta}$ 都固定 $C$，而 $D_\rho(C)\ge J(C)>C$。

故把短尾段的普通位置移位直接用于长度至少为 $\kappa$ 的项，会在一个完全确定的点上失败。正确的全长作用是 119 式 (4)，还须对位置本身施 $D_\rho$。
