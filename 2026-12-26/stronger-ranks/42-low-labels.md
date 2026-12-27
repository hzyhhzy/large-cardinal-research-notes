# 42　较低图的标签唯一性和两张超滤的共同投影

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 $W'$ 内使用 [41](41-universal-local-support.md) 的 $k,\mathfrak H_k$，并将 $B$ 专指该篇第二节由最小图 $s:\mathfrak H_\theta\to\mathfrak H_\theta$ 导出的那一张。令 $a=s\restriction H_k$，$D_*$ 仍用 [37](37-all-bounded-predicates.md) 的图 $u,v$ 给出。

对 $d<\alpha\le k$ 定义 $T_\alpha\subseteq X$，成员为 $\mathfrak H_\alpha$ 上初等自图的 $V_d$ 限制，要求临界点小于 $d$。若 $H_\alpha$ 不传递或序数高度不为 $\alpha$，或未承载常元 $d,X$，可约定 $T_\alpha=\varnothing$。以下记 $T=T_k$，并写

$$
                   S_t=\{\alpha\in(d,k): t\in T_\alpha\}
                      \qquad(t\in X).
$$

在 $H$ 内这些定义使用 $E,\Pi,P$ 等已指定的类。所有局部自图的图都是 $H$ 成员。

## 一　低标签只决定一张图

两张 $\mathfrak H_k$ 的初等自图 $p,q$ 若在 $V_d$ 上相同，就在整个 $H_k$ 相同。它们在 $X$ 上的作用均由同一个低标签 $t$ 的自然延伸给出。对任意 $\xi<k$，从它上面起反复取严格大于两图当前值的最小序数，取可数上确界，得到某个 $\xi<\beta<k$ 同时被两图固定。这用到 $k$ 正则及两图在可数共尾点连续。由 $\pi_\beta$ 可知它们在每个小于 $\beta$ 的序数上相同。再用 $E$ 即得整图相等。

## 二　向下消去一张图的作用

**引理。** 对任意 $p:\mathfrak H_k\prec\mathfrak H_k$ 和 $t\in X$，

$$
                         p(t)\in T\ \Longrightarrow\ t\in T .
                        \tag{1}
$$

设 $q$ 是低标签 $p(t)$ 的一张图。则 $t$ 本身是非平凡 $V_d$ 初等自图，这一点在 $H_k$ 可直接检验，因而可沿 $p$ 反推。在 $X$ 上有

$$
                        q(p(x))=p(t^+(x))\quad(x\in X).
$$

对任一 $\alpha<k$，取大于它的共同固定点 $\beta<k$，取 $x$ 使 $\pi_\beta(x)=\alpha$。于是

$$
              q(p(\alpha))=\pi_\beta(q(p(x)))
                            =p(\pi_\beta(t^+(x))).
$$

右侧用到的求值确是序数，因为左边是序数，且 $p$ 初等。故 $q$ 将 $p$ 的序数值域映入自身。再用 $E$ 可知 $q$ 将 $p[H_k]$ 映入自身。于是

$$
                       p^{-1}\circ q\circ p
$$

在 $H_k$ 上处处有定义，初等，低标签正是 $t$，证明 (1)。

反向也成立。若 $t$ 是 $r$ 的标签，把 $r$ 限制到逐渐增大的 $H_\xi$，沿 $p$ 取像再并起。这里每张 $r\restriction H_\xi$ 都在 $H_k$ 中，因为 $r\restriction\xi$ 在 $H_k$ 中，且 $r[H_\xi]\subseteq H_{r(\xi)}$，可用低标签和 $E$ 读出取值。对每个固定有限公式，$H_\xi$ 内的有限参数组在 $\mathfrak H_k$ 满足该公式的关系是 $H_k$ 的集合，因 $H_k$ 对给定类参数满足分离。沿 $p$ 搬运这种逐式真值关系，即得并起的图在 $\mathfrak H_k$ 初等。其低标签为 $p(t)$。所以

$$
                    t\in T\quad\Longleftrightarrow\quad p(t)\in T .
                         \tag{2}
$$

(2) 只断言谓词 $T$ 的逐点保持，尚未说 $p$ 在加入 $T$ 后仍全初等。

## 三　同一组局部问题的答案相同

由 $B$ 的种子定义，$S_t\in B$ 等价于 $s(t)\in T$。的确 $H_\theta\prec\mathfrak H$，故它对 $k$ 及更小下标的标签检验正确。用 (2) 的 $p=a$，即得 $S_t\in B\iff t\in T$。同样由 $v(t)=u(t)$ 与 $u(T)=T$，有

$$
                       S_t\in B\quad\Longleftrightarrow\quad
                 t\in T\quad\Longleftrightarrow\quad S_t\in D_* .
                       \tag{3}
$$

这里 $u(T)=T$ 因 $u$ 在整个 $\mathfrak H$ 上作用且固定 $k$，不只是 $\mathfrak H_k$ 上的图。

还有内在表述。若 $t\in T$ 且 $r$ 为其唯一低图，则 $S_t$ 含 $k$ 的一个闭无界集。事实上 $H_\alpha\prec\mathfrak H_k$ 的切点包含闭无界集。为核对此项，可利用 $H_k$ 的收集，以每个 $H_\xi$ 的有限参数组和一条公式为单位收集见证。对每条公式、每个 $\xi$ 取最小的见证下标界，再合并可数个界。由 $k$ 正则，取该函数的闭点得到存在见证判据。传递性和序数高度用 [36](36-the-seed-cut.md) 的 $X$ 满射论证和对 $E$ 下标的同一闭包。再与 $r$ 在 $k$ 上的闭点集相交。对所得的 $\alpha$，$r[H_\alpha]\subseteq H_\alpha$，且 $r\restriction H_\alpha$ 初等，故 $t\in T_\alpha$。反向由任一张超滤包含所有闭无界集和 (3) 立即得到

$$
                     t\in T\quad\Longleftrightarrow\quad
                     S_t\text{ 含 }k\text{ 的一个闭无界集}.
                       \tag{4}
$$

由 [41 第三节](41-universal-local-support.md)，$B,D_*$ 却在最小临界点图的固定点集上相反。不能由 (3) 推出两者相等。

## 四　无界多处可用和真可用之间有缺口

(2) 的逐点保持只决定谓词在 $p[X]$ 上的交，不能直接据此断言 $p(T)=T$。而 (4) 对全部闭无界集的检验也未必能在 $H_k$ 里量化。因此比较以下完全能在 $H_k$ 内判断的条件。

令

$$
                    T^\circ=\{t\in X:S_t\text{ 在 }k\text{ 中无界}\}.
$$

它是 $H_k$ 的无参数可定义集合，所需公式只量化本结构内的序数和各局部图。对 $\alpha<k$ 的局部图检验由 $H_k\prec\mathfrak H$ 正确。按 (4) 有 $T\subseteq T^\circ$。若最小临界点相同，取 $T$ 中最小临界点图，便要固定 $T^\circ$ 的最小临界点，与自身临界点矛盾。故

$$
                 \min\{\operatorname{crit}(t):t\in T^\circ\}
                 <\min\{\operatorname{crit}(t):t\in T\}.
$$

因此有一个更低临界点的固定低标签在无界多个局部段上可用，却不能在整个 $H_k$ 上使用。
