# 105　第一次同迹分歧的精确上确界

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

以下在 ZF 中假设有 rank Berkeley 基数 $\delta$。这是必要条件，没有证明该假设矛盾。

取[低标签树定理](../programs/low-tag-tree.zh-CN.md)中的首个无界外移点 $h$，以及任一极限序数 $\delta\le\nu<h$。令 $X=V_{\nu+1}$。写

$$
\theta=\min\{\gamma:\text{没有由有限个序数参数定义的部分满射 }X\rightharpoonup\gamma\}.
$$

这里的可定义性均在整个宇宙中取。可用“某个秩段中有序数定义”的等价表述统一形式化。给满射再用一个 $X$ 的成员作参数也不改变此数，因为可对参数取所有允许的值再合并输入。极限高度使得有限多个 $V_\nu$ 的子集连同一个自然数能统一编码成一个 $V_\nu$ 的子集。

下面构造仅由 $\delta,h,\nu$ 给定的序数函数 $f$。结论为

$$
R=\operatorname{ran}(f)\subseteq\theta,\qquad
\operatorname{otp}(R)=\theta,\qquad \operatorname{cf}^{V}(\theta)=\omega .
$$

其中 $R$ 全由正则基数组成。对任意 $\xi<\theta$ 和任意给定的有限组序数，可以在任意高的两座秩段上实现首次序数分歧

$$
\xi<k=d(k)<e(k)=L<\theta,\qquad
d(i)=e(i)\ (i<k),\qquad d(i)\ne e(i)\ (k\le i<\theta).
$$

两图在 $V_\nu$ 上相等，固定 $\delta,h,\nu,\theta$ 和给定的序数，临界点均小于 $\delta$。两个高度允许不同。“任意高”指可同时超过任一给定的界。

## 一　稍改最小化条件

记

$$
Z(a,x)=h\cdot(2+a)+\omega^2\cdot x,\qquad
G(a,x)=Z(a,x)+\omega^2 .
$$

这里 $x<h$，$h$ 是极限基数。$b<a$ 时，前一整段 $G(b,x)$ 到 $Z(a,0)$ 之间都有充分的秩余量。

对每个 $a$，在如下见证中取最小上目标 $L$，记为 $f(a)$。

* $d,e$ 为 $V_\sigma,V_\tau$ 的初等自嵌入，固定 $a,h,\delta,\nu$，临界点低于 $\delta$，在 $V_\nu$ 上相同。
* 存在 $\nu<x\le d(x)=k<e(x)=L<h$，且 $\sigma\ge G(a,k),\ \tau\ge G(a,L)$。

由低标签树定理第二节，取共同的极高域即可给出候选。先不规定 $x=k$，使最小性也能用于检验所有较低处的相等性。

**实际必有 $x=k$。** 否则在 $V_{G(a,x)}$ 的自图中，取固定 $a,h,\delta,\nu,x$ 且临界点小于 $\delta$ 的图 $t$，使其临界点 $c$ 最小。存在性来自[有限序数标记引理](../obstructions/27-rank-berkeley-finite-obstructions.zh-CN.md)。定义此最小值的计算在两域都正确。于是 $q=d(t),p=e(t)$ 分别是 $V_{G(a,k)}$ 和 $V_{G(a,L)}$ 的初等自图，固定 $k$ 和 $L$，在 $V_\nu$ 上相同。后一项由将 $t$ 的有界截段分别取像再取并得到。若 $p$ 固定 $k$，它能正确计算并固定由 $a,h,\delta,\nu,k$ 定义的 $G(a,k)$ 处相应最小临界点 $d(c)$，却有 $d(c)=e(c)=\operatorname{crit}(p)$。故 $k<p(k)<L$，两新图给出更小上目标。

同一最小性还给出 $d,e$ 在 $k$ 以下逐点相等。$k$ 不是后继，否则前驱已经分歧。若 $\eta=\operatorname{cf}(k)<k$，则 $d(\eta)=\eta=e(\eta)$。把一条 $\eta$ 长的共尾列沿 $e$ 取像，由 $e[\eta]$ 共尾可知 $e[k]$ 共尾于 $L$，但 $e[k]=d[k]\subseteq k$。因此 $k$ 正则，$L=e(k)$ 也正则。

## 二　任一最小分歧都有可定义的小树见证

简写 $Z_x=Z(a,x)$。令 $A_x$ 为 $V_{Z_x}$ 的自图中固定 $a,h,\delta,\nu,x$ 且临界点低于 $\delta$ 者。对 $x=k$ 和 $x=L$，同一低标签 $\ell(u)=u\restriction V_\nu$ 的两张图在 $x$ 以下的序数上作用相同。否则由第一节定义给出更小上目标。两像都小于 $x$，故高度 $Z_x$ 达到相应要求。特别地，标签决定不动点集。

使用[低标签树定理](../programs/low-tag-tree.zh-CN.md)第三、四节的构造。对 $A_k$ 的标签词 $w$，设 $S_w\subseteq k$ 为每个非空前缀的末字母沿前面字母的普通复合做应用后都移动的那些位置。空词取 $k$。对

$$
D=\{Y\subseteq k:k\in e(Y)\},\qquad T_D=\{w:S_w\in D\}
$$

用 $w\mapsto e(w)$ 逐字取像，这棵树嵌入 $A_L$ 在 $k$ 处的点树，故良基。记根秩为 $r$。节点可编码在 $X$ 中，故 $r<\Theta(X)<h$，这里 $\Theta$ 不限制定义参数。

进一步有 $r<\theta$。事实上对 $s=e\restriction V_\nu$，$e$ 作用在 $X$ 上完全由 $s$ 给出。对 $Y\subseteq V_\nu$ 有

$$
e(Y)=\bigcup_{\xi<\nu}s(Y\cap V_\xi).
$$

于是 $T_D$ 可以只从 $s$ 和 $a,h,\delta,\nu,k,L$ 重建。取 $A_k$ 的全部合法词，逐个检验它们沿此公式取像后是否落在 $A_L$ 的 $k$ 点树中。在良基树上，每个小于等于根秩的序数均被某个节点取得。用 $s$ 及一个节点作输入，允许 $s$ 在 $X$ 中遍历，排除非法标签、非良基树和超过 $r$ 的输出，即得到仅使用序数参数的部分满射到 $r+1$。

## 三　树秩严格超过分歧点

有 $k<r$。反设 $r\le k$。在 $A_k$ 中取 $t$，满足

$$
\operatorname{Fix}_k(t)\in D,\qquad t(r)=r,
$$

并使临界点 $c$ 最小。为证存在，另取一张高图固定 $a,h,\delta,\nu,k,Z_k,r$ 和[变宽乘积](93-product-rank.zh-CN.md)的商序型 $R^\times(D)$ 后限制至 $V_{Z_k}$。乘积宽度序列至 $k$ 的计算在 $h$ 以下，理由见[带权秩稿第三节](../obstructions/47-shifted-tree-rank.zh-CN.md)。商的良序性由在种子 $k$ 处沿 $e$ 求值得到。高图固定 $D$，故其不动点集属于 $D$，证明也见该节。

令 $p=e(t)$，$E=d(D)$。则 $p$ 作为 $V_{Z_L}$ 的自图固定 $k$，从而固定 $Z_k$。若 $r<k$，则 $p$ 固定 $d(r)=e(r)$。若 $r=k$，则 $p$ 也固定 $d(r)=k$。因此 $p$ 固定 $T_E$ 的根秩 $d(r)$。低标签树定理第四节的前插字母引理给出 $p(E)=E$，否则根秩严格升高。这里 $p\restriction V_{Z_k}\in A_k$，且全部定义和根秩证书都在 $V_{Z_L}$ 中。于是 $p$ 固定按 $d$ 搬运的最小临界点 $d(c)$，而 $d(c)=e(c)=\operatorname{crit}(p)$，矛盾。

由此得到

$$
k<r<\theta . \tag{1}
$$

这一证明没有断言从点树的普通秩可推出 $r\le k$。试图用首个秩达到 $\alpha$ 的位置做归纳时，沿 $u$ 搬运后对应的是秩达到 $u(\alpha)$，而非达到 $\alpha$。

## 四　谱的精确长度

如[第 104 篇](104-fork-spectrum.zh-CN.md)第二节，$b<a$ 且 $d(b)=e(b)=b'$ 时，取 $V_{G(b,k)}$ 的最小临界点图，得到

$$
f(b')<f(a). \tag{2}
$$

置 $\mu=\operatorname{otp}(R)$，$r_0:\mu\to R$ 为递增枚举，$z(i)$ 为 $r_0(i)$ 第一次出现的位置。用替代取 $B$ 严格大于所有 $z(i)$，再取足以正确计算 $f\restriction B$ 的高度。把 $B$、更高界和任意有限个指定序数编码成足够大的 $a$。任何实现 $f(a)$ 的两图都固定 $B,f\restriction B,R,r_0,z,\mu$。取任意 $i<\mu$，可再指定 $i$。由 (2) 得

$$
i\le r_0(i)=f(z(i))<L .
$$

因 $r_0(i)$ 被 $e$ 固定而 $e(k)=L$，实际 $r_0(i)<k$。由 (1) 得 $r_0(i)<\theta$。从而 $R\subseteq\theta$，$\mu\le\theta$。

若 $\mu<\theta$，取一张序数可定义的部分满射 $g:X\rightharpoonup\mu$。将定义参数和正确识别它的反射高度编入 $a$，使 $d,e$ 都固定 $g$。由两图在 $X$ 上逐点相等，它们在 $\mu$ 以下有相同的序数作用。对达到 $L=f(a)$ 的下标 $i$，沿 $z$ 用 (2) 得 $L=r_0(i)\le r_0(d(i))<L$。故 $\mu=\theta$。

最后，只要 $i\in[k,\mu)$ 且 $d(i)=e(i)$，(2) 便给出

$$
L\le e(r_0(i))=r_0(d(i))<L,
$$

矛盾。$\mu$ 为极限序数，若共尾性大于 $\omega$，从 $k$ 以上交替对两图取像并取共同的可数极限，就有一个共同不动点。这证明 $\operatorname{cf}^V(\theta)=\omega$。

由于 $\theta$ 的定义，$V$ 中见证上述共尾性的列不可能由有限个序数和一个 $X$ 参数定义。否则，对每个较小的目标序数都可统一取最小的序数定义编码来指定一张部分满射，再将该列中的满射按自然数合并。后续问题是能否通过两个嵌入共同确定的额外结构恢复这条列。
