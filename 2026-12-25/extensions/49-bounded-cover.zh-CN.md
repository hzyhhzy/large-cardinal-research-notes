# 49　不必指定全套见证，只给没有选择的秩界

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇把[第 47 篇](47-low-union.zh-CN.md)的单点提前与[第 48 篇](48-coherent-second-image.zh-CN.md)的第二像相容用在同一问题上。不需要任何图的吸收等式。

## 49.1　一个加强的覆盖条件

令 $L$ 为封闭高度，$P\subseteq V_L$。称 $\mathsf R_b(a,L,P)$ 成立，如果 $a<L$ 封闭，有一个函数 $u:L\to L$，对每个 $x\in V_L$ 分别存在

$$
g:(V_L,\in,P)\longrightarrow(V_L,\in,P)
$$

为初等自图，满足

$$
\begin{gathered}
c=\operatorname{crit}(g)\text{ 封闭},\quad g(c)=a,\quad x\in g[V_a],\\
\forall\alpha<L\quad \operatorname{rank}(x)<\alpha\ \Longrightarrow\ g(\alpha)<u(\alpha).
\end{gathered}
$$

下标 $b$ 指有界性。令

$$
\mathsf R_*(L)\quad\Longleftrightarrow\quad
\forall P\subseteq V_L\quad\exists a<L\quad\mathsf R_b(a,L,P).
$$

每个给定 $P$ 只共用一个关于秩的函数，没有给出 $x\mapsto g_x$。如果真有同时选图的函数，那就可取

$$
u(\alpha)=\sup_{x\in V_\alpha}(g_x(\alpha)+1)
$$

并用 $L$ 封闭；反向未作假设。更不能认为不同的 $P$ 能共用取图函数。

这里有两个候选。较低的是 $\mathsf R_*(L)$。较高的是同一个 $L$ 同时满足 $\mathsf R_*(L)$ 和某个 $a<L$ 的 $E_2(a,L)$。后者中的 $a$ 不必是前者在任意固定 $P$ 下所选的高度。

## 49.2　较低候选的实质效果

每个给定 $P$，令 $\mathsf R_b(s,L,P)$ 成立。则

$$
(V_s,\in,P\cap V_s)\prec(V_L,\in,P).
$$

证明同第 47 篇，在同一个值域中同时放入低处参数和高处见证。每个 $g$ 的临界点 $c$ 也给更低的这种初等包含，由把 $g$ 限在 $V_c$ 得到。

$V_L$ 里 $\mathsf U(s)$ 成立，且 $s$ 通过第 48 篇第二节的全部大宇宙测试。这里连 $P$ 本身作为谓词也可以加上。为了让临界点落在指定闭无界集，同样把该集作为 $x$ 的一部分即可。随着 $P$ 改变，这样的 $s$ 在 $L$ 中平稳。因为给定 $L$ 中的闭无界集，可将它和原有的任意谓词一起编码成一个新 $P$，初等包含迫使 $s$ 是该集的极限点。

尤其，令 $P$ 编码 $V_L$ 上任意给定的附加谓词以及一套相应的更高检验，均可一次保留，只要这些信息能合成一个 $V_L$ 的子集。不能因此把所有 $V_L$ 的子集同时当作给定的谓词。

## 49.3　高一层给出低一层完整模型

**定理。** 若 $\mathsf R_*(L)$ 和 $E_2(a,L)$，则

$$
\boxed{\mathsf R_*(a),\qquad
V_a\models \mathrm{ZF}+\text{“有无界多个 }s\text{ 满足 }\mathsf R_*(s)\text{”}.}
$$

**证明。** 任给 $A\subseteq V_a$。从 $E_2$ 取得 $B\subseteq V_L$ 和平稳多个第二像。对 $B$ 使用 $\mathsf R_*(L)$，得到 $s,u$。取合格的 $b>s+\omega$，使

$$
u[b]\subseteq b,\qquad (V_b,\in,B\cap V_b)\prec(V_L,\in,B).
$$

两项都只要求落在闭无界集中，且 $b$ 是一张初等图对封闭高度 $a$ 的像，因而也是封闭高度。

给定 $x\in V_b$，选择高处针对这个 $x$ 的一张图 $k$。由于 $u[b]\subseteq b$，对任一 $\xi<b$ 可取

$$
\max(\xi,\operatorname{rank}(x))<\alpha<b,
$$

从而 $k(\xi)<k(\alpha)<u(\alpha)<b$。于是 $k[V_b]\subseteq V_b$，由带谓词初等包含，$k$ 的限制就是 $V_b$ 上的合格初等自图。其临界点及首像 $s$ 没有变，原像仍在 $V_s$ 中。取 $u\restriction b$ 为统一界。故

$$
V_L\models\mathsf R_b(s,b,B\cap V_b).
$$

这里 $\mathsf R_b$ 的下标仍是“有界”的标记。选对应的 $g$，有 $g(a)=b,\ g(A)=B\cap V_b$。对上式先把 $s$ 作存在量化再沿 $g$ 拉回，得到 $V_L\models\exists t<a\ \mathsf R_b(t,a,A)$。所用对象及检验在 $V_L$ 内完整，因而外部判断也成立。取遍 $A$ 即得 $\mathsf R_*(a)$。

由 $E_2(a,L)$ 已有 $V_a\prec V_L$。对每个 $\xi<a$，$V_L$ 用 $a$ 见证“$\xi$ 以上有一个满足 $\mathsf R_*$ 的高度”，故 $V_a$ 中亦然。证毕。

第 48 篇的 $\Pi^1_2$ 转移本身没有直接给本定理。$\mathsf R_*$ 的见证量词位于每个 $x$ 之后。这里是共同秩界 $u$ 让所有 $x$ 的检验在一个高度处同时保持，避开把无穷多张图选入一张表。

## 49.4　对照更强的错误要求

不能把秩界 $u$ 统一用于所有 $P$。若能，则令 $P$ 编码这张 $u$ 的图。按第 2 节，$(V_s,\in,P\cap V_s)\prec(V_L,\in,P)$，故 $u[s]\subseteq s$。再针对 $x=\varnothing$ 取一张图，临界点为 $c<s$。第 1 节的界要求

$$
s=g(c)<u(c)<s,
$$

矛盾。更一般地，任何实际有效的 $u$ 都不能由本次 $P$ 及 $V_s$ 中的有限多个参数在 $V_L$ 里定义成总函数。

也不能要求所有 $P$ 共用同一个首像 $s$。令 $P=\{s\}$。见证图会固定 $s$，但它又把严格较小的临界点送到 $s$，违反单射性。第 1 节中 $s,u$ 均可随输入改变。
