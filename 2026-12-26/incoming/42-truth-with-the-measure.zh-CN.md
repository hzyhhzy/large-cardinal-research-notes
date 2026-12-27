# 42　带测度的真值表与可定义类上的精确外图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [41](41-capturing-prescribed-classes.zh-CN.md) 记号。该篇第四节保证共同支撑的图 $\ell$，其外图 $p_\ell$ 把测度 $B_\ell=\ell(U)$ 送到 $\ell(D)$。本篇保持同一个 $\ell$，使 $B_\ell$ 与 $p_\ell^{-1}D$ 在一个指定参数的全部可定义子集上相同，并在由这些定义生成的传递结构中把测度谓词精确送到 D。没有把可定义结构冒充整个后继秩。

## 一　同时保留带测度的完整真值

给定 $A\subseteq V_b$，写

$$
    \mathcal R(x,B,Z)=(V_{x+\omega\cdot4},\in,x,B,Z).
$$

在 41 第四节可要求 $\ell$、$g=g_\ell$ 及 $B_\ell$ 还有以下性质。任意公式 $\varphi$ 和任意 $\vec u\in V_g^{<\omega}$ 均满足

$$
  \mathcal R(g,B_\ell,A\cap V_g)\models\varphi(\vec u)
   \quad\Longleftrightarrow\quad
  \mathcal R(b,D,A)\models\varphi(\vec u).
\tag{1}
$$

这里的量词在所给完整秩段中取值。可同时加入任意预先指定的有限个 $V_{b+1}$ 参数及低处截断，也可用一项编码代替有限多项。

令 $T_A\subseteq V_b$ 为右侧真值表，记录公式码与所有 $V_b$ 内的参数元组。先在 [41 第二节](41-capturing-prescribed-classes.zh-CN.md) 一起收进 $A,T_A$，并在起点 $h_0$ 另要求 (1)。起点仍存在。沿 $r=i\cdot k$ 搬运后，低处为 $b,D,A$，高处为 $d,r(D),r(A)$，而 $r$ 在 $V_b$ 上恒同，这就给出全部等价式。

随后换成 $\ell=h_0\circ u$，$u\in H$。图 $h_0(u|V_T)$ 把 $g_{h_0}$ 送到 g，把 $B_{h_0}$ 送到 $B_\ell$，并固定 $A,T_A$。把起点左侧模型的真值为 $T_A$ 的相应截段这个断言搬过去，便得到 (1)。这里不需要 $h_0(u|V_T)$ 保持 D。由此 41 第四节的归一化完全适用，成功的 g 仍构成 D 大集。

在共同平移中一并指定最初两张种子测度，得到 [36 第四节](36-normalizing-the-family.zh-CN.md) 的高图族 $\mathcal Q$，共同临界点 g，首跳共尾于 b，固定 b、D 和 $M_\ell$ 每个成员。故 $A,T_A$ 都被逐项固定，且

$$
              M_\ell=\{Y\in V_{b+1}:\forall q\in\mathcal Q\
                                                q(Y)=Y\}.          \tag{2}
$$

## 二　可定义类由原 $p_\ell$ 正确搬运

设 $Y\subseteq V_g$ 在左侧结构中由某公式和有限个 $V_g$ 参数唯一定义。用右侧同一公式和同一组参数定义 $Y'$。由 (1) 它存在且唯一，且 $Y'\cap V_g=Y$。因每个 q 固定右侧结构及参数而固定 $Y'$，由 (2) 得 $Y'\in M_\ell$。在 $M_\ell$ 中一个类由它的 $V_g$ 截段唯一确定，所以

$$
                             Y'=p_\ell(Y).
\tag{3}
$$

特别地，当 $Y\subseteq g$ 时，(1) 对归属测度的公式给出

$$
                   Y\in B_\ell\quad\Longleftrightarrow\quad
                   p_\ell(Y)\in D .                                 \tag{4}
$$

由 41 第五节，$p_\ell^{-1}D$ 也是非主正规 g 完备超滤。式 (4) 是这两张测度在所有上述定义上的精确一致。

## 三　一个显式的传递结构

对上述的一侧参数 $(x,B,Z)$，令 $N_0=V_x\cup\{x,Z\}$。给定 $N_\alpha$ 后，以 $N_{\alpha+1}$ 表示 $N_\alpha$ 加上 $(N_\alpha,\in,x,Z,B\cap N_\alpha)$ 中用有限个已有参数可定义的全部子集。最后一项作一元谓词。极限处取并。令 $N=N_{\omega\cdot2}$。

这是传递集合。所有层及有关满足关系都可在 $\mathcal R(x,B,Z)$ 中统一构造，因为所用递归及其各层的实际秩有 $x+\omega\cdot4$ 的余量。每个 $N$ 元素均由有限个 $V_x$ 参数在该结构中唯一定义。对后继层把有限多个参数此前的定义代入，极限层回到某个较早层即可。用 $N_g,N_b$ 表示两侧结果，分别给它们加上 $B_\ell\cap N_g,D\cap N_b$ 的一元谓词。

将 $N_g$ 中对象的定义原样搬到 b 处，得到

$$
         \pi:(N_g,\in,g,A\cap V_g,B_\ell\cap N_g)
                \prec (N_b,\in,b,A,D\cap N_b).
\tag{5}
$$

定义与表示无关、保留任意公式，都由 (1) 对相应集合结构的满足关系推出。$\pi$ 的临界点是 g，$\pi(g)=b$。在 $N_g\cap V_{g+1}$ 上它就是原 $p_\ell$，由 (3) 可知。若取其中一层 $N_\alpha$ 的测度谓词当成集合，它在下一层已经出现，(5) 送它到对应一层的测度谓词。

每张 $q\in\mathcal Q$ 限制为 $N_b$ 上的初等自图，逐点固定 $\pi[N_g]$，且共同临界点为 g，首跳共尾于 b。其在 b 以下的固定点集合在真正的 D 中。没有断言这些自图的图形属于 $N_b$，也没有断言 $N_b$ 内有整个 D 作为成员。

## 四　保留更大的低处定义域

第三节的固定长度只是方便书写。对于任何预先由自然数或固定的低处参数指定，并在第一节秩余量内可完成的生成，若起点和每个生成规则均由相应结构统一定义，且每个结果对象在此结构中可由 $V_x$ 内有限参数唯一定义，证明完全相同。也可先扩大第一节的秩余量。不可因此把所有 $Y\subseteq V_g$ 都视为已经有定义的参数。正是 (3) 需要 q 固定定义 Y 所用的全部参数。
