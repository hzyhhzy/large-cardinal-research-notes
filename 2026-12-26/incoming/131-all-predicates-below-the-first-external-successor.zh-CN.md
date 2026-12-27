# 131　Q 在每个可编号层给出真图分解及任意谓词的升高

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用[130](130-an-incoming-map-gives-two-different-targets.zh-CN.md) 的 $\theta,\gamma$。给定

$$
                     \eta<\theta^+,\qquad B\subseteq A_\eta^\theta .
$$

仍用 Q 的原固定目标 $\gamma$。下面的高处图都是某张实际入射图的限制，不需要在高处另指定一个抽象运算。

**结论。** 平稳多 $\beta<\theta$ 有 Q 的见证 $e:V_\sigma\prec V_\gamma$，$\operatorname{crit}(e)=\beta$，$e(\rho)=\theta$，另有

$$
   \eta_0<\rho^+,\qquad B_0\subseteq A_{\eta_0}^{\rho},\qquad
                  e(\eta_0)=\eta,\quad e(B_0)=B .
$$

而且有一张初等图 I 与一张初等自图 s，使

$$
 \begin{aligned}
             I &: (A_{\eta_0}^{\rho},\in,B_0)
                            \prec(A_\eta^\theta,\in,B),\\
             s &: (A_{\eta_0}^{\rho},\in,B_0)
                            \prec(A_{\eta_0}^{\rho},\in,B_0),\\
       \boxed{\qquad e\restriction A_{\eta_0}^{\rho}=I\circ s .\qquad}
 \end{aligned}
\tag{1}
$$

I 在 $V_\rho$ 上是逐点包含，s 在 $V_\rho$ 上为 $e\restriction V_\rho$。因此 $\operatorname{crit}(s)=\beta$。若 $\eta<\theta$，还可令 $\beta>\eta$、$\eta_0=\eta$，两图在下标上的分量都是恒等。此时 s 属于[127](127-the-maximal-family-closed-under-actual-application.zh-CN.md) 第一节的最大实际应用封闭族。

## 一　统一编码

同[129 第一节](129-consistent-completions-versus-the-given-application.zh-CN.md)，取 $P\subseteq\theta$ 上一张序型为 $\eta$ 的良序 R，记其坍缩为 $\pi:P\to\eta$。将 P、R 及所有求值属于 B 的合法项码合为谓词 D。项内各下标用 P 的元素编号。应用 130，得

$$
         (V_\rho,\in,D_0)\prec(V_\theta,\in,D),\qquad
                          D_0=D\cap V_\rho .
$$

由 $e(D_0)=D$，有 $e(P_0)=P,e(R_0)=R$，其中 $P_0=P\cap\rho$，$R_0$ 是限制到 $P_0$ 的次序。

令 $\pi_0:P_0\to\eta_0$ 是实际坍缩，则 $\eta_0<\rho^+$。这些码、坍缩及 $A_{\eta_0}^\rho$ 的计算均在 $V_\sigma$ 内正确，见 130 第一节。将 $D_0$ 中的项码解码所得的对象收为 $B_0$。该集合也在 $V_\sigma$ 中。由于高低两边的码规则相同，沿 e 直接有 $e(\pi_0)=\pi$、$e(\eta_0)=\eta$ 以及 $e(B_0)=B$。这里取所有合法表示，等值编码的判定由[119 第二节](119-finite-terms-over-the-common-cardinals.zh-CN.md) 在低处给出。无须从每个对象的码类选一个代表。

## 二　两种低图各自解释

低参数域的逐点包含及 $t=e\restriction V_\rho$ 分别为

$$
     \iota:(V_\rho,\in,D_0)\prec(V_\theta,\in,D),\qquad
     t:(V_\rho,\in,D_0)\prec(V_\rho,\in,D_0).
$$

后者用 $e[\rho]\subseteq\rho$、$e(D_0)=D$ 和前一包含的初等性。分别按同一套带谓词项解释提升为 I 和 s。这给出 (1) 中两张真正的初等图。它们在共同基数下标上的分量分别为

$$
       F_I=\pi\circ\iota\circ\pi_0^{-1},\qquad
       F_s=\pi_0\circ(t\restriction P_0)\circ\pi_0^{-1}.
$$

这里 $\iota$ 在 $P_0$ 上按原样取值。由 $e(\pi_0)=\pi$，有 $F_I F_s=e\restriction\eta_0$。低分量的普通复合也恰为 e 的低限制。因此由[121](121-exact-product-of-elementary-embedding-spaces.zh-CN.md) 的唯一性得 (1)。零下标时直接用原低图即可。

若 $\eta<\theta$，取 $P=\eta$、R 为普通序，并要求 $\beta>\eta$，这只去掉有界的临界点集合。此时 $\eta<\rho$，所有下标都被固定。一般 $\eta$ 下 $B_0$ 是经 I 拉回的谓词，不应擅自换成沿实际集合包含取交的迹。

## 三　对 Q 的强度解释

原 $D_e$ 的全部 club 检验、$e[D_e]$ 在 $\gamma$ 共尾、原定的共同目标都保留，因为使用的正是原见证，只把给定的项谓词加入了输入。对一个输入还可同时加入原来的任意 $V_\theta$ 谓词。因此在 Q 上增加本篇这项同时分解，不会产生严格强度增长。它给出的是实际真图可支持的额外结构。

与 128 的差别在于，$\eta\ge\theta$ 时这里不要求 s 对所有其他图的实际应用完整，也不把它说成对整个 $A_\eta^\theta$ 的自图。任何据此提出的加强原则都须先检查这些量词。
