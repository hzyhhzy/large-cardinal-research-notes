# 35　首漏点以下的整个秩层可逐点保持，且有真正外图的测度从下方逼近

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [29](29-true-cofinal-forks.zh-CN.md) 记号。只要无界首跳集和首个幂集方程，除最后一节外不用第二条方程。下文 $D$ 的秩一律用 [旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的 $\mathcal W_\beta$ 比较。记

$$
              \sigma=\rho_\beta(U)=s_1^\beta .
$$

## 一　每个孤立目标也有一批共同保持整层的地面图

固定首跳 $b=i(\beta)<C=c(\beta)<T<\Gamma$，各点在 S 中。在 $V_\Gamma$ 上取初等自图 h，要求临界点 $\beta$，固定 $b,C,T$，且对一切 $X\subseteq V_\beta$ 同时有

$$
                   h(P_b(X))=P_b(X),\qquad
                   h(P_C(X))=P_C(X).
\tag{1}
$$

若 b 到 C 间无其他 S 点，先把 C、T、$\Gamma$ 顺次取得更高，以便留有 $b<d<C$ 的一个首跳 d。本节中默认已有这个余量。

这批 h 的首跳在 b 共尾。沿 $r=i\cdot k$，其中 $k(\beta)=d$，搬运存在首跳高于给定 $\eta<b$ 的断言。r 把 $b,P_b$ 送到 $d,P_d$ 且固定 $C,T,\Gamma$，也固定 $P_C$。最后一点用 $r(i(P_C(X)))=i(k(P_C(X)))=P_C(X)$，又 r 逐点固定输入域。搬运后 $i|V_\Gamma$ 就是答案。

每张合格的 h 同时满足

$$
\begin{aligned}
      &h(i(x))=i(x) &&(x\in B_0^\beta),\\
      &h(D)=D,\quad F_h\cap b\in D
       &&\left(D\in\mathcal W_b,\
          \rho_b(D)\in i[\sigma]\right).
\end{aligned}
\tag{2}
$$

这里 $i[\sigma]$ 是逐点像。第一式由 $x=c(f)(\beta)$ 推出 $i(x)=c(f)(b)$，而 $f:\beta\to V_\beta$ 的图是 $V_\beta$ 的子集。第二式由 $B_0^\beta\cap K_\beta=\sigma$ 及旧稿 63 第三、五节推出。每张 h 不但固定 $i(D_0)$，还逐点固定相应秩层上可能不在 i 值域的其他超滤。

## 二　低处同时固定任给的小族秩层

给定 $A\subseteq V_\beta$、$I\in V_\beta$ 和一张表 $x\mapsto\delta_x<\sigma$，$x\in I$。则对 U 几乎所有 $\kappa<\beta$，有首跳共尾于 $\beta$、临界点同为 $\kappa$ 的一族初等自图

$$
             t:V_\Gamma\longrightarrow V_\Gamma
$$

固定 $\beta,A$，还逐点固定 $\mathcal W_\beta$ 中秩属于 $\{\delta_x:x\in I\}$ 的全部超滤。特别地其固定点集属于每个这样的超滤。可同时要求逐项固定任一有 $V_\beta$ 内下标集的 $B_0^\beta$ 成员表。

证明只须把这批临界点组成的集合沿 i 搬运。i 固定 $\Gamma$ 且逐点固定 I。在 b 处取临界点 $\beta$，第一节就证明搬运后的断言。此处需要判定 $V_\Gamma$ 上自图的存在，计算在 $V_\lambda$ 中进行。

例如每个秩小于 $\sigma$ 的非主正规 $\beta$ 完备超滤 D，若确由某张外图在 $\beta$ 处导出，便使该外图满足 [固定方程分支 01](../stronger-ranks/01-common-support.md) 的共同支撑。这里对所有输入 A 采用同一张 D，甚至有 $t(D)=D$ 的加强。

## 三　下方真正实现的秩共尾

固定 $X\subseteq V_\beta$ 和 $\delta<\sigma$。在 $V_T$ 的初等自图中，存在一张 z 满足

$$
\operatorname{crit}(z)=\beta,\qquad z(\beta)=C,\qquad z(X)=P_C(X),
\qquad
\delta\le\rho_\beta(U_z)<\sigma .
\tag{3}
$$

$U_z$ 是 z 在 $\beta$ 直接导出的正规测度。可以将 X 换成整个以 $I\in V_\beta$ 为下标的表，要求逐项给出指定的 $P_C$ 读数。

用 c 在 $\beta$ 处的种子包

$$
       \mathcal H=\{c(w)(\beta):w\in V_\lambda,\
                                       \operatorname{dom}w=\beta\}.
$$

如 29 第四节，有 $\mathcal H\cap K_\beta=\sigma$，且 $\mathcal H$ 对 $V_\lambda$ 的有限参数唯一定义封闭。$\beta,\delta,C,T,X,P_C(X)$ 均在其中。满足 (3) 除掉严格上界以外各项的 z 非空，因为 $c|V_T$ 合格。因此最小可达秩在 $\mathcal H\cap K_\beta$，严格低于 $\sigma$。对整表时用同一低处标签编码即可。

给定 $Y\in U$，取 $X=Y$ 得 $Y\in U_z$。因此 U 的每个这样的邻域都含有秩从下方共尾、同时通过第二节共同支撑检验的真实测度。又把“存在 $z:V_T\to V_T$，临界点 $\beta$、首跳 b、$U_z=D$ 且 $z(X)=P_b(X)$”沿 $i\cdot c$ 搬运，其中 $D=U_z$ 先用 (3) 在 C 处取到。外部的 $i\cdot c$ 固定 $\beta,D,X,T$ 且把 $b,P_b$ 送到 $C,P_C$。故同一个 D 还可在 b 处实现。对 T 以下其余 S 点同理，不用逐点选择图。

## 四　与端点的区别

若另有两条方程，则对任给 $a<i$，有 $F_a\cap b\in i(U)$，因为 $i\cdot c$ 固定 a 作谓词。此时第二节在低处可同时加入 $F_t\cap\beta\in U$。为避免把第一节中的 h 当成实际 a，改直接应用 [固定方程分支 13 第一节](../stronger-ranks/13-unbounded-jumps-to-samples.md) 的界函数法。取 $a<i<c$，在 b 处 $a|V_\Gamma$ 固定 $i(A)$，且对 $x\in B_0^\beta$ 固定 $i(x)=c(f)(b)$。在低处给每个没有共尾首跳的临界点填写最小严格上界，其他点填零，得到表 $g:\beta\to\beta$。若 i 搬运后 $\beta$ 仍无共尾首跳，则

$$
                     a(\beta)<i(g)(\beta)=a(g)(\beta)<a(\beta),
$$

矛盾。故临界点集合仍为 U 大。这里可选取有更早 a 的 i，因为低处断言中的参数只有 $\Gamma$、低表、A 与 U，不含原先的 b。$B_0^\beta$ 不受这里另外选取 i 影响，因为各 $c(f)(\beta)$ 相同。

仅用第一条方程，本篇没有推出在第二节中同时保留端点 $U$。即使有第二条，上段的端点结论也只是固定点集合属于 U，不是 $t(U)=U$。对于指定原图 i 和孤立 b，[固定方程分支 04](../stronger-ranks/04-one-power-set.md) 所需的 $F_h\cap b\in i(U)$ 仍待证。把同一地面图的测度 $U_z$ 换成 U 会丢失严格低于 $\sigma$ 这条关键事实。
