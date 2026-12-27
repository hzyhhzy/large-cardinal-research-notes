# 137　共同不动谓词对应只再送出一个对象，就得到一条高于 Span 的传递模型链

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[108](108-one-row-and-one-extra-level.md) 的 $\mathsf{Row}$ 要求把已确定的共同不动谓词对应延长到整个下一层。本篇提出一个中间原则。只送出该层的**一张特定测度**，但要求它在两端关于全部原有参数的一阶类型保持。新的同一测度条件给出有限检验与统一检验的分界，还使 [136](136-three-commuting-levels-and-a-pairseg-array-in-all-generic-worlds.md) 的全部世界拥有共同的更强下层数据。

## 一　原则

设 $L$ 封闭，$H$ 是 $V_L$ 上共同临界点 $d$ 的初等自图族，满足 [07](07-stationary-equations.md) 两式，首跳集 $S$ 无界。按 [107](107-fixed-predicates-with-internal-responses.md) 得

$$
          E(X)=\bigcup_{h\in H}h(X)\quad(X\subseteq V_d),\qquad
                D=\{Y\subseteq d:d\in E(Y)\}.
$$

$E$ 把 $V_{d+1}$ 双射到 $H$ 的共同不动谓词，$D$ 是每张 $h$ 导出的同一张测度。要求存在一张 $L$ 上的非主正规 $L$ 完备超滤 $U$，使 $S\in U$，而且

$$
        E\cup\{\langle D,U\rangle\}
           \text{ 是 } (V_{d+2},\in)\text{ 到 }(V_{L+2},\in)
                            \text{ 的部分初等图}.                      \tag{1}
$$

称为 $\mathsf{Type}(d,L,H)$。精确地，对每个一阶公式 $\varphi$ 和有限元组 $\vec X$ 来自 $V_{d+1}$，要有

$$
       V_{d+2}\models\varphi(d,D,\vec X)
             \quad\Longleftrightarrow\quad
       V_{L+2}\models\varphi(L,U,E(\vec X)).                            \tag{2}
$$

允许哑变元。$E(d)=L$。除了 $D$，没有指定其他新层元素的像。等价地，(1) 给两边由这些参数生成的可定义闭包之间的规范同构。按唯一定义逐项搬运即可；没有假设可定义闭包对任意存在公式都含见证。

由 108，$\mathsf{Row}(d,L,H,q)$ 给 (1)，取 $U=q(D)$。下文比对的是传递模型蕴涵及见证的分离，不把 $\mathsf{Type}$ 与 $\mathsf{Row}$ 之间的严格强弱作为结论。

## 二　临界点响应与上端的反射

首先仅需 (2) 的一条公式 $\varphi_{\rm resp}(a,W,X)$。它断言在 $V_a$ 上有保持 $X$ 为谓词的 07 两式族，首跳集属于 $W$。此公式在 $V_{a+2}$ 中可表达，见 108 的秩核对。在上端对每个 $E(X)$ 都有同一见证 $H$。由 (2) 得

$$
                            P(d,D).                                   \tag{3}
$$

$S$ 平稳，故已经有 $\mathsf{Span}$。

给定任意一条固定的一阶公式 $\psi(a,Z,\vec y)$。记 $\operatorname{Ref}_\psi(a,W)$ 为如下断言，在 $V_{a+2}$ 中作检验。对每个 $Z\subseteq V_a$，下列集合在 $W$ 内：

$$
   \left\{\alpha<a:
   \begin{array}{l}
      \alpha\text{ 是封闭高度，且对每组 }\vec y\in V_\alpha
                    \text{ 的相应有限参数，}\\
      V_{\alpha+2}\models\psi(\alpha,Z\cap V_\alpha,\vec y)
       \ \Longleftrightarrow\
      V_{a+2}\models\psi(a,Z,\vec y)
   \end{array}\right\}.                                                \tag{4}
$$

式中右端是一条预先给定的公式，直接写出；左端可作量词限制。因此每条 $\operatorname{Ref}_\psi$ 都是**一条**一阶公式，不要求在顶端有自身真值谓词。

对任意 $h\in H$，$h\restriction V_{d+2}$ 是到 $V_{h(d)+2}$ 的真初等图，且 $h$ 能搬运 (4) 所定义的集合。对 $a=d,W=D$ 在种子 $d$ 上检验 (4)，用 $h(Z)\cap V_d=Z$，以及全部 $V_d$ 参数在 $h$ 下逐点固定，即得

$$
                 V_{d+2}\models\operatorname{Ref}_\psi(d,D).
$$

故只要 (2) 检验了相应的 $\operatorname{Ref}_\psi$，就有

$$
                 V_{L+2}\models\operatorname{Ref}_\psi(L,U).           \tag{5}
$$

这里的 $Z$ 允许是**任意** $V_L$ 的子集，不要求属于 $E$ 的值域。特别在完整 (1) 下，给定一个 $Z$，可在外部对全部公式的 (4) 作可数交，使同一个 $U$ 大集上全部真值同时保持。

## 三　只要一个低秩标记就能再往下搬

给定有限公式表 $F$，用 $\mathsf{Type}_F$ 表示第一节资料中 (2) 只需对 $F$ 成立，同一表内所有元组仍共用一张 $U$。对 $E$ 作一个截面码，合并 $S$，有

$$
       Z_*=\{\langle0,\xi\rangle:\xi\in S\}\ \cup\
            \{\langle1,X,z\rangle:X\subseteq V_d,\ z\in E(X)\}
                          \ \subseteq V_L .
$$

若 $\gamma=h(d)\in S$，则 $Z_*\cap V_\gamma$ 给出的正是

$$
                 S\cap\gamma,\qquad
                 X\longmapsto E(X)\cap V_\gamma=h(X).                 \tag{6}
$$

特别在 $S\cap\gamma$ 无界时，这就是早期族 $H_\gamma$ 按 107 得到的对应，且它导出的测度仍为 $D$。这里 $H_\gamma$ 为所有比 $h$ 早的图在 $V_\gamma$ 上的限制。它们固定 $\gamma$，两式保留。

取一条公式 $\psi_F(a,Z,d,D)$，读出 $Z$ 编码的跳点集 $T$ 与对应 $R$。要求 $T$ 在 $a$ 中平稳，并存在非主正规 $a$ 完备超滤 $W$ 含 $T$，使

$$
             V_{d+2}\models\varphi(d,D,\vec X)
                 \ \Longleftrightarrow\
             V_{a+2}\models\varphi(a,W,R(\vec X))
$$

对每个 $\varphi\in F$ 和全部低处参数成立。这里 $d,D$ 是低秩参数，约定 $d+\omega<a$，且截面读取采用这一 $d$。仍然是把有限个顶层公式分别写出。$R$ 的值只需由 $Z$ 取截面，不在顶层量化整张更高秩的函数图。

若在 $L$ 有 $\mathsf{Type}_F$，上端满足 $\psi_F(L,Z_*,d,D)$。只要还检验了 $\operatorname{Ref}_{\psi_F}$，由 (5)、$S\in U$ 和 (6) 得

$$
       \{\gamma\in S: V_L\models
                      \mathsf{Type}_F(d,\gamma,H_\gamma)\}\in U .       \tag{7}
$$

下端的高测度由反射的存在量词给出，未要求它等于 $h(D)$。不能把 (7) 错读成 $S\cap\gamma\in h(D)$。

## 四　逐层传递模型与有限检验的极限

固定全部一阶公式的递归枚举 $\varphi_n$。设 $\psi_{\rm stat}(a,Z)$ 仅说 $Z\subseteq a$ 在 $a$ 平稳，递归取有限表

$$
 \begin{aligned}
     F_0&=\{\varphi_{\rm resp},\operatorname{Ref}_{\psi_{\rm stat}}\},\\
     F_{n+1}&=F_n\cup\{\varphi_n,\operatorname{Ref}_{\psi_{F_n}}\}.
 \end{aligned}
$$

缩写 $\mathsf{Type}_n=\mathsf{Type}_{F_n}$。用 $\mathsf{Type}_{\rm fin}$ 表示同一组 $d,L,H$ 对全部 $n$ 满足 $\mathsf{Type}_n$，允许见证 $U$ 随 $n$ 改变。没有规定存在一列这样的见证。各原则均可作为集合论单句，通过对两座完整集合秩段的满足关系及公式码作检验。

* $\mathsf{Type}_0$ 由 (3) 给 $P(d,D)$。用 $Z=S$ 做平稳反射，得 $U$ 大的 $\gamma\in S$ 使 $S\cap\gamma$ 平稳，故在 $V_L$ 内有 $\mathsf{Span}(d,\gamma,H_\gamma)$。
* $\mathsf{Type}_{n+1}$ 在 $V_L$ 内给出 $\mathsf{Type}_n$，正是 (7)。$\mathsf{Type}_{\rm fin}$ 因而在 $V_L$ 内对每个 $n$ 都给出此项，允许目标 $\gamma$ 随 $n$ 变。
* 完整 $\mathsf{Type}$ 可以对 (7) 的全部 $n$ 用同一张 $U$ 取交。因此在 $V_L$ 内有 $\mathsf{Type}_{\rm fin}$，且这次所有有限表使用同一组 $(d,\gamma,H_\gamma)$。取交的是由 (7) 的定义直接给出的集合，没有选择有限表见证。

合起来，以下除第一行的直接蕴涵外，每个箭头都给出传递 ZF 集合模型：

$$
  \begin{gathered}
     \mathsf{Row}\ \Longrightarrow\ \mathsf{Type}
                   \quad\text{在同一组 }d,L,H\text{ 上},\\
     \mathsf{Type}\ \Longrightarrow\ \mathsf{Type}_{\rm fin}
       \ \Longrightarrow\ \mathsf{Type}_{n+1}
       \ \Longrightarrow\ \mathsf{Type}_n
       \ \Longrightarrow\ \cdots\ \Longrightarrow\
                     \mathsf{Type}_0\ \Longrightarrow\ \mathsf{Span}.
  \end{gathered}                                                       \tag{8}
$$

再接 111 与 107 的传递模型下界，可达 $\mathsf Z_{\rm cof}$、$\mathsf{Fork}^+$ 与 10 等原则。相对上界可用 108 中 [12](12-return-of-the-jump-set.md) 的一次响应。没有取得独立的一致性证明。

## 五　最小目标处不能统一测度

固定 $d$，取实现 $\mathsf{Type}_{\rm fin}$ 的最小 $L$。此处任一见证 $H$ 的对应 $E$，对于**不带 $D$ 作为参数**的任意公式 (2) 全都成立，因每条公式最终进入某个有限表。同时，对每个有限的检验要求都存在一张超滤 $U$ 把 $D$ 送出。但不存在同一张超滤同时完成全部要求。否则由 (7) 的可数交得到严格更小目标，仍保持 $d$。特别不存在 108 所需的有支撑的全层延长。类似地，最小 $\mathsf{Type}_n$ 目标上不能通过 $F_{n+1}$。

在最后一点还可与 136 共用模型。取 (7) 中某个 $\gamma$ 作为 136 的 $\Theta$，再在更高处取可数段。这样全部 $M_J$ 有同一个真实 $V_{\gamma+\omega\cdot3}$，其中已含 $H_\gamma$ 及检验所需的满足关系。在完整 $\mathsf{Type}$ 上界时，它们**同时**见到同一份 $\mathsf{Type}_{\rm fin}$。若下层实现 $\mathsf{Type}_{\rm fin}$，也可取其在全体目标中的最小目标 $\beta\le\gamma$，并带入相同的有限与统一分离。因所用秩段都真实，这个有界范围内的最小性没有因换模型而消失。
