# 83　用一张复合图同时移动任意有限组图

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

## 1. 一次移动全部因子

设 $\lambda$ 封闭，$s_0,\ldots,s_{m-1}$ 是 $V_\lambda$ 的初等自图，$m\ge1$。把普通复合写成

$$
u=s_0\circ\cdots\circ s_{m-1}.
$$

取 $u^r$ 为 $r$ 次普通迭代。记

$$
b_{r,i}=u^r\cdot s_i
=\bigcup_{\xi<\lambda}u^r(s_i\restriction V_\xi),
\qquad u_r=u^r\cdot u.
$$

每个 $b_{r,i}$ 仍为初等自图，且

$$
b_{r,i}(u^r(x))=u^r(s_i(x)),\qquad
u_r=b_{r,0}\circ\cdots\circ b_{r,m-1}.
$$

第一条在任一包含 $x$ 的截段上检验。第二条在一个截段的有限次作用都落在下一个够大的截段内时，直接把复合等式搬运即可。所需的界存在，因为 $\lambda$ 封闭。初等性还有一个不要求高度正则的证明。对每条固定的公式 $\varphi$，令

$$
A_{\varphi,\xi}=\{\bar x\in V_\xi^k: V_\lambda\models\varphi(\bar x)\}.
$$

它属于 $V_\lambda$，且对该固定公式，可在 $V_\lambda$ 中由 $\xi$ 定义，所以 $u(A_{\varphi,\xi})=A_{\varphi,u(\xi)}$。给定 $\xi$ 选 $\eta$ 使 $s_i[V_\xi]\subseteq V_\eta$，可直接取 $\eta=s_i(\xi)$。限制图在 $A_{\varphi,\xi}$ 和 $A_{\varphi,\eta}$ 之间保持并反映成员关系，把这条集合断言沿 $u$ 搬运，便知 $u\cdot s_i$ 在 $V_{u(\xi)}$ 上对原公式保真。取并即得初等性。这里只需所用秩加有限层仍在顶层内，也适用于共尾性为 $\omega$ 的极限高度。由复合公式可对 $u^r$ 同样使用。

**同时不动性。** 给定任一有限集 $B\subseteq\lambda$，对一切充分大的 $r$，

$$
\forall i<m\quad b_{r,i}\restriction B=\mathrm{id}_B.
$$

由[第 86 篇](../extensions/86-orbits-collapse.zh-CN.md)的尾项论证，$u_r$ 最终逐点固定 $B$。每个因子在序数上都不减，故无论它在复合中的位置如何，均有 $\alpha\le b_{r,i}(\alpha)\le u_r(\alpha)$。结论立得。

若各 $s_i$ 有公共临界点 $\kappa$，则新图的公共临界点为 $u^r(\kappa)$。若原图满足

$$
i<j<m,\quad X\subseteq V_\kappa
\quad\Longrightarrow\quad s_i(s_j(X))=s_j(X),
$$

则新图在**全部** $X\subseteq V_{u^r(\kappa)}$ 上满足同样的式子。这是一个在下方某秩段即可检验的全称断言，沿 $u^r$ 搬运即可。若某个集合 $A\in V_\lambda$ 本来被所有图固定，它也被所有新图固定，因为 $u^r(A)=A$。

这里的有限复合很重要。对可数多项分别寻找起效时间不能保证统一的有限时间，更没有定义无穷项的普通复合。

## 2. 多一张低图可以换到任意高度

把[第 80 篇](../extensions/80-predicate-window.zh-CN.md)的单层吸收推广到 $m$ 张，记为 $S_m(\lambda)$。对每个 $P\subseteq V_\lambda$ 及闭无界 $C\subseteq\lambda$，有 $m$ 张保持该谓词的自图，共同临界点 $\kappa\in C$，并对每个 $i<j<m$ 满足第 1 节的等式。类似地把[第 79 篇](79-predicate-lifts.zh-CN.md)的 $Q$ 改为 $Q_m$，要求所给高度的 $m$ 张图都固定 $\lambda,P$，同样有公共临界点且满足相同等式。

**定理。** 一行 $m+1$ 张 $S_{m+1}$ 图的任一实际临界点 $\kappa$ 都满足

$$
\boxed{\quad V_\lambda\models Q_m(\kappa).\quad}
$$

写最末图为 $j$，其余为 $s_0,\ldots,s_{m-1}$。给定 $A\subseteq V_\kappa$、闭无界 $D\subseteq\kappa$ 和 $\kappa+\omega<\theta<\lambda$。各 $s_i$ 共同固定 $j(\kappa),j(A),j(D)$，且 $\kappa\in j(D)$。用上一节构造新图，让它们同时固定 $j(\theta)$。新临界点仍在 $j(D)$，因为 $u$ 固定该集合。

把新图限制到 $V_{j(\theta)}$，其图和所有初等性检验都属于 $V_\lambda$。于是 $V_\lambda$ 里对 $j(\kappa),j(A),j(D),j(\theta)$ 的问题有解。沿 $j$ 拉回即得。$\kappa$ 的封闭性由它是初等图的临界点得到。

另有一个向上提升。若 $S_m(\lambda)$ 且 $\lambda$ extendible，就有 $Q_m(\lambda)$。使用第 79 篇的高图 $f$ 同时作用于各低图，在 $V_{f(\lambda)}$ 上做第 1 节的复合，让所有新图同时固定 $\lambda$ 及目标高度。因低图保持 $P,C$，其提升均按谓词保持 $f(P),f(C)$。这两个类未必是工作秩段的元素。对任一这样的类 $B$，每个原因子 $v$ 满足 $v(B\cap V_\alpha)=B\cap V_{v(\alpha)}$，复合 $u$ 也如此。沿 $u^r$ 搬运，在共尾多个 $u^r(\alpha)$ 处便得到新因子相同的截段等式，再取限制可用到任意高度。新图的临界点属于 $f(C)$，且通过取 $f$ 的像可知它是原先低处复合的临界点轨道中的一项，仍小于 $\lambda$。截回 $\lambda$ 得 $P,C$，再截到目标高度即可。

## 3. 只靠两张图得到的内外差异

设有 $S_2(\lambda)$，共同临界点 $\kappa$。则 $V_\lambda$ 满足 $Q(\kappa)$，且有一张外图把 $\kappa$ 送去 $j(\kappa)$。取上段 $j$ 的一个足够长但仍在 $\lambda$ 以下的限制，就满足第 82 篇关于外图的要求。第 79、80 篇中为小覆盖所用的图，只需源超过 $\kappa+\omega\cdot2$，像高超过这一界且封闭。早先的 extendible 假设在此可以省掉，因为 $Q$ 已有，比较秩及各个商序型在封闭的 $j(\kappa)$ 中均算得正确。

具体地，设

$$
N=V_\lambda,\qquad X=V_{\kappa+1},\qquad M=\operatorname{HOD}(X)^N.
$$

那么 $M$ 包含 $N$ 的每一张 $\kappa$ 完备超滤。由[第 81 篇](81-wide-partial.zh-CN.md)及[第 82 篇](82-external-change.zh-CN.md)，

$$
M\models G(\kappa)+\text{“$\kappa$ 不能作为临界点将 $V_{\kappa+1}$ 移到更高整层”},
$$

$$
\Theta=\Theta^M(X),\qquad M\models\operatorname{cf}(\Theta)=\Theta,
\qquad N\models\operatorname{cf}(\Theta)=\omega.
$$

在 $N$ 中则实际有上述向外图。两个模型的分歧一直出现在共同的 $V_{\kappa+1}$ 以上。随输入的闭无界集变化，这种 $\kappa$ 在 $\lambda$ 中平稳。

因而多一张吸收图的一个具体作用，是使下面整层真实映射的部分延拓和向外移动能在两个嵌套的世界里同时实现，并给出它们必须在哪一个序数的共尾性上发生差异。
