# 71　给定低处的整张图，原顶点可作精确目标，还能越过任意高处

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这是[第 69 篇](69-top-in-the-image.zh-CN.md)的新结果。前提仍为 $K(\delta,L)$。条件结论比“$V_L$ 里有很多较低点”强，后面的任意高见证均在**外部宇宙**中取得。

## 71.1　把封闭的顶点本身变成精确目标

固定一次响应 $T\in\mathscr C$、其中的 $\lambda$ 及对应的低处谓词 $R$。取任一适用的

$$
u:(V_\lambda,\in,R)\longrightarrow(V_\lambda,\in,R).
$$

给定任何高度界 $\tau$，都有某个封闭高度 $b>\tau$ 和适用自嵌入

$$
p:V_b\longrightarrow V_b,\qquad
p\restriction V_\lambda=u,\qquad p(\lambda)=L.
$$

若原输入高谓词 $P$ 编入了 $A\subseteq L$，还能令 $p(A\cap\lambda)=A$。

证明。由原响应的低处部分，对每个 $\nu\in T\setminus(\lambda+1)$，有适用 $V_L(P)$ 自图延拓 $u$ 并将 $\lambda$ 送到 $\nu$。这是关于 $T,L,P,\lambda,u,\delta$ 的一个有界秩陈述。

现在用 $T$ 作下一次的旧输入。在新高谓词中同时标记单点 $\lambda,u$ 和原谓词 $P$ 以及 $T$。把第二次图记为

$$
i:V_\eta\to V_\zeta,\qquad \eta>\max(L+\omega\cdot3,\tau).
$$

于是 $i(\lambda)=\lambda,\ i(u)=u$。第二次目标集仍包含于 $T$，故 $L\in i(T)$。在搬运后的有界秩陈述中取目标 $L$，便得

$$
p:V_{i(L)}\longrightarrow V_{i(L)}
$$

满足要求。取 $b=i(L)>\eta$。若 $P$ 带有 $A$，则 $i(A)\cap L=A$。此时 $p$ 保持高处 $i(A)$ 这个谓词，且 $p(\lambda)=L$，故 $p(A\cap\lambda)=A$。最后一步是对 $i(A)\cap\lambda$ 的定义应用 $p$。

## 71.2　继续把精确目标移到任意大

在上节取 $p,b$ 后，再用一次 $K$，选择源高度超过 $b+\omega\cdot3$ 的图 $k$，以低处标记令 $k(\lambda)=\lambda,\ k(u)=u$。于是

$$
k(p):V_{k(b)}\to V_{k(b)},\qquad
k(p)\restriction V_\lambda=u,\qquad k(p)(\lambda)=k(L)>b>\tau.
$$

自图仍适用，$k(b)$ 封闭。这给出**逐图**任意高延拓，不仅是每个低谓词有某张图能被延拓。

若 $A$ 如 71.1 且 $\lambda\in A$，第一次所得 $p$ 满足 $\lambda\in p(A\cap\lambda)$。还可令 $k$ 固定 $A\cap\lambda$，于是

$$
\lambda\in k(p)(A\cap\lambda).
$$

这里 $A$ 必须是原高谓词能读出的指定集合，不能随意换成事后才出现的所有输入。

## 71.3　无界多个外部 $J$，以及更强的删项版本

对 $\lambda\in T$，任给新的低处谓词和规定临界点范围，按原第一条取相应的适用 $u$。用 71.2 后限制到任意指定的大源高度，即得[第 61 篇](61-discontinuity.zh-CN.md)的 $J(\delta,\lambda)$，在外部成立。

令 $K^-(\delta,\mu)$ 为 $K$ 删去“$\mu$ 落在新目标集的像里”这一项，仍要求同一张图对任意高的源都可给出。只要 $\mu\in T$ 外加 $K_0(\delta,\mu)$，就能在外部推出 $K^-(\delta,\mu)$。

确实，取给 $\mu$ 的外层守卫 $R_\mu$。在 $\mu$ 内使用 $K_0$ 时，把 $R_\mu$ 额外编入当次高谓词。任意适用低图先按 $K_0$ 延拓成 $V_\mu$ 上保持 $R_\mu$ 的自图，再按 71.2 延拓为任意高的自图，把 $\mu$ 送过规定高度。限制到指定源高度即可。这个推导还保留了“先在某个更高的封闭秩段上实现为自图”的附加信息。

由第 69 篇 69.5，在任意给出的 $T$ 上有平稳多处同时满足 $K_0$ 和 $F$。因此

$$
\boxed{
\{\mu<L: K^-(\delta,\mu)\land F(\delta,\mu)\land J(\delta,\mu)
\}\quad\text{在 }L\text{ 平稳，三个条件都在外部成立。}
}
$$

## 71.4　为什么尚未自降矛盾

若能在 71.3 的每次延拓中对于**当次**较低目标集 $D\subseteq\mu$ 也要求 $\mu\in j(D)$，就能在低处再得完整的 $K$，由最小高度反证。71.2 只为最外层预先编码的 $A\cap\mu$ 保证这一点。低处的 $D$ 可在选好 $\mu$ 以后才依请求出现，一个新的外层高谓词允许改变整批高度，未必仍能保住该 $\mu$。

也不能直接预先给所有可能的 $D$ 一张低参数表。若在某个 $\mu$ 能用 $\mu$ 以下参数给出 $K_0$ 的全部目标集的一个基，即每个目标集都包含某个按 $x\in V_\mu$ 编号的固定集合 $D_x$，则给所有 $D_x$ 同时编码各自首个高于 $\operatorname{rank}(x)$ 的点。只要 $D_x$ 无界，选中的点在 $D_x$ 内，且可用原谓词和参数 $x$ 定义。任何包含 $D_x$ 的精确移动集都无法移动这个点并固定 $x$，矛盾。

## 71.5　补充，实际上整个响应上都成立

对同次响应的 $\lambda<\nu$，存在 $V_L$ 上固定 $\delta$ 而把 $\lambda$ 送到 $\nu$ 的自图。低处有界秩性质 $K_0(\delta,\lambda)$ 与 $F(\delta,\lambda)$ 在 $V_L$ 中计算准确。因此每个性质一旦在响应中一点成立，就在全部点成立。第 69 篇已给出两者在同一点成立。故 71.3 的三个外部条件对 $T$ 的每个成员都成立。

此外，若精确目标本来就是 $\nu<L$，而非 71.1 的 $L$，任意高 $V_b$ 自图同样存在。只需在 71.1 的第二次高处谓词里把 $\lambda,u,\nu$ 全部固定。
