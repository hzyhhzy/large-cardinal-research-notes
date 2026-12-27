# 84　无穷多张图可以同时固定任意有限批序数

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

这是在 ZF 下对[第 83 篇](83-synchronous-tails.zh-CN.md)的改进。图之间可以毫无关系，既不需要相等的临界点，也不需要共同的吸收图。仍设高度 $\lambda$ 封闭。

## 1. 每一步换一张图

给定任意一列初等自图 $t_n:V_\lambda\to V_\lambda$，令

$$
u_0=\operatorname{id},\qquad u_{n+1}=u_n\circ t_n,\qquad
v_n=u_n\cdot t_n=\bigcup_{\xi<\lambda}u_n(t_n\restriction V_\xi).
$$

**定理。** 对每个 $\alpha<\lambda$，只有有限多个 $n$ 满足 $v_n(\alpha)\ne\alpha$。

取高于 $\alpha$ 的极限高度 $\Gamma<\lambda$ 为所有 $t_n$ 共同不动点。从 $\alpha+1$ 起递归，每步严格超过上一步在所有 $t_n$ 下的像，最后取 $\omega$ 步的上确界。这里用正则性和各图连续于可数共尾的极限。记 $T_n=t_n\restriction V_\Gamma$。所有有限复合均固定 $\Gamma$，故 $v_n\restriction V_\Gamma=u_n(T_n)$。

对 $m\le n$ 令

$$
v_{m,n}=(t_m\circ\cdots\circ t_{n-1})(T_n),
\qquad B_m=\{\xi<\Gamma:\text{有无穷多个 }n\ge m\text{ 使 }v_{m,n}(\xi)\ne\xi\}.
$$

其中空复合给出 $T_m$。这些有界对象都在 $V_\lambda$ 中。因为 $t_m$ 固定所有自然数，它将尾列 $(v_{m+1,n})_{n\ge m+1}$ 送到 $(v_{m,n})_{n\ge m+1}$。去掉一项不影响无穷多次，故

$$
t_m(B_{m+1})=B_m.
$$

若 $B_0\ne\varnothing$，则它们全非空。取 $\beta_m=\min B_m$，有

$$
\beta_m=t_m(\beta_{m+1})\ge\beta_{m+1}.
$$

故从某个 $N$ 起恒为 $\beta$。于是每个 $n\ge N$ 都有 $t_n(\beta)=\beta$，并由搬运得 $v_{N,n}(\beta)=\beta$。这与 $\beta\in B_N$ 矛盾。

## 2. 有限次复合即可同时处理整个有序族

给定非空的良序编号族 $(s_i:i<\tau)$，每个 $s_i$ 都是高度 $\lambda$ 的初等自图。对任意有限 $B\subseteq\lambda$，存在原族成员的一个有限复合 $u$，使

$$
\boxed{\quad (u\cdot s_i)(\alpha)=\alpha\qquad(i<\tau,\ \alpha\in B).\quad}
$$

从恒等图开始。只要还有一项 $u_n\cdot s_i$ 移动 $B$ 的某成员，就取最小的这种 $i$，用 $t_n=s_i$，令 $u_{n+1}=u_n\circ t_n$。若不停，便有有限集中的某个序数被无穷多个 $v_n$ 移动，违反第一节。选取最小下标仅用于避免选择公理。

若全族共同临界点为 $\kappa$，则新族共同临界点为 $u(\kappa)$。若每一对相应的原图满足第 83 篇的低一层吸收等式，则新族相应的等式在 $V_{u(\kappa)}$ 的全部子集上成立，因为每一对都可以在有界高度单独检验。若原族每个成员保持同一类 $A\subseteq V_\lambda$，则新族也都保持该类，证明与第 83 篇相同。

## 3. 任意长度的吸收图

把 $S_m,Q_m$ 中的图数改成非零序数 $\tau$，要求有一整列图，按下标先后逐对吸收。于是有两个推广。

* 若 $S_\tau(\lambda)$、$\tau<\lambda$ 且 $\lambda$ extendible，则 $Q_\tau(\lambda)$ 成立。允许同时固定任何给定的有限多个域内序数。沿[第 83 篇第二节](83-synchronous-tails.zh-CN.md)的证明，将一整列图沿外图 $f$ 搬到 $V_{f(\lambda)}$，因 $f(\tau)=\tau$，仍是逐项的像。用本篇第二节使它们同时固定 $\lambda$、目标高度与追加的有限参数。共同临界点是原临界点经同一个有限复合所取的像，所以仍低于 $\lambda$ 并属于指定的闭无界集。
* 给定一行 $\tau+1$ 张图，令末图为 $j$，共同临界点为 $\kappa$，$\tau<\lambda$。若 $0<\sigma<\lambda$ 且 $j(\sigma)\le\tau$，则 $V_\lambda\models Q_\sigma(\kappa)$，也允许任意有限多个额外序数。特别地，$\tau=\omega$ 时可以取 $\sigma=\omega$。

为证后一结论，对任意低处输入 $A,D,\theta$，先前 $j(\sigma)$ 张图都固定 $j(\kappa),j(A),j(D)$。用第二节使它们同时固定 $j(\theta)$ 与其他有限标记的像。共同临界点仍在 $j(D)$，因为 $\kappa\in j(D)$ 且每个因子固定 $j(D)$。新图列截到 $V_{j(\theta)}$ 后属于 $V_\lambda$，沿 $j$ 拉回存在性就得到要求。

如果 $\sigma<\kappa$，后一结论另有更短的证明。固定低处的 $A,D,\sigma$。若在 $V_\lambda$ 对 $\kappa,A,D,\sigma$ 有一个失败的目标高度，取最小者（有有限个额外序数时固定个数，取字典序最小的失败元组）。沿 $j$ 搬运，它成为对 $j(\kappa),j(A),j(D),\sigma$ 的最小失败元组。此前 $\sigma$ 张图固定全部定义参数，于是唯一的最小失败元组全部固定。将这些图限制到其目标高度就在 $V_\lambda$ 内给出所缺的解，矛盾。

这里能同时处理的**图数**可以无穷。要它们固定的**任意序数参数数目**仍是有限的。[第 79 篇](79-predicate-lifts.zh-CN.md)给出的可数参数障碍仍有效。
