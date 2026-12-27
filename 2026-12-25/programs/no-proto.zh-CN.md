# 用一次序数递归迫使两张高处自图分离

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本稿独立复核[第 79 篇](../extensions/79-a-fork.zh-CN.md)的两图反证，并进一步简化了高度选取与局部比较。在 ZF 里，假定 $\delta$ 是 proto-Berkeley 序数，即每个传递集 $M\ni\delta$ 都有初等 $j:M\to M$，其最小被移动的序数严格小于 $\delta$。不要求临界点在 $\delta$ 以下共尾。下文会导出矛盾。本文是供排错的工作稿。

## 一　固定参数

对任一充分高的极限高度 $\eta$ 及任一有限组 $V_\eta$ 的元素，都能取自图 $q:V_\eta\to V_\eta$ 固定各参数且 $\operatorname{crit}(q)<\delta$。把参数合为有序元组 $a$。考虑传递集

$$
V_\eta\cup\{V_\eta,\{V_\eta,a\}\}.
$$

最后那个二元集是唯一不属于其他成员的元素。其两个成员又由 $a\in V_\eta$ 分开。故它们都固定，在 $V_\eta$ 上限制即可。$\delta$ 可加进参数中。限制不改变临界点。

## 二　任意序数上的超滤秩

这一节写出非封闭端点需要的修改，依照 [Goldberg，Theorem 4.2 和 Lemma 4.6](https://arxiv.org/pdf/2106.05916#page=17) 的比较思想。以下无需把可数完备性当作良基性。

对每个序数 $\alpha$，令 $\mathcal W_\alpha$ 为其上所有真超滤 $D$ 中满足以下条件的那些。对每个序数 $\gamma$，将 $\alpha\to\gamma$ 的函数在 $D$ 下取商，所得线性序是良序。记函数 $f$ 在该商中的位置为 $\iota_D^\gamma(f)$。

对 $E\in\mathcal W_\alpha$，若 $w_\xi\in\mathcal W_\xi$ 在 $E$ 下几乎处处成立，写

$$
A\in\Sigma_Ew\quad\Longleftrightarrow\quad
\{\xi<\alpha:A\cap\xi\in w_\xi\}\in E
\qquad(A\subseteq\alpha).
$$

可在不合法处填空。这个和仍在 $\mathcal W_\alpha$。超滤律在各坐标检查。对固定 $\gamma$，令 $\widehat f(\xi)=\iota_{w_\xi}^{\gamma}(f\restriction \xi)$，不合法处填零。所有这些序数存在共同的严格上界 $\gamma'$，只需对全体函数 $f$ 及全体合法坐标用替代取界。比较 $\widehat f,\widehat g$ 模 $E$ 正好等同于比较 $f,g$ 模 $\Sigma_Ew$。而 $\gamma'$ 值函数模 $E$ 的商确是良序。

记 $D\lhd E$ 当且仅当 $D=\Sigma_Ew$。按 $\alpha$ 归纳证明此关系良基。假设下方所有 $\xi<\alpha$ 的比较秩 $\rho_\xi$ 均已得到。取共同序数上界 $\gamma$ 严格超过所有这些秩。对 $D\lhd E$ 令

$$
s_E(D)=\min\{\iota_E^\gamma(a_w):D=\Sigma_Ew\},\qquad
a_w(\xi)=\rho_\xi(w_\xi)
$$

并在不合法位置填零。若 $C=\Sigma_Dv$，取达到上式最小值的一个 $w$。在 $E$ 几乎处处，$v\restriction\xi$ 的合法位置组成 $w_\xi$ 大集，故可令 $u_\xi=\Sigma_{w_\xi}(v\restriction\xi)$。其余位置填空。则 $u_\xi\lhd w_\xi$ 在 $E$ 下几乎处处，对每个 $A\subseteq\alpha$ 展开两次上面的求和等式得到 $C=\Sigma_Eu$。因而

$$
C\lhd E,\qquad s_E(C)<s_E(D).
$$

每个非空子集先取一个 $E$。若它在该子集有前驱，取其中 $s_E$ 最小的一个，已是极小元。这就给出了良基性与 $\rho_\alpha$。各阶段的关系、良基性与秩都由一阶公式唯一给出，故上述取界只用替代。

## 三　留够空间

对序数 $k$，取 $B(k)$ 足够大，满足以下每一项。

1. 严格高于 $k+\omega$ 及所有 $\xi\le k$ 的 $\rho_\xi$ 的全部值。
2. 对每个 $\xi\le k$ 及其上不在 $\mathcal W_\xi$ 的真超滤，严格高于使其函数商失败的最小序数 $\gamma$。
3. 在上述全体序数的上确界以上再留 $\omega\cdot 2$。

这些都是集多个序数。取以上第一、二项所列序数的上确界加 $\omega\cdot 2$，所得 $B$ 非降，无需选择坏函数。对任何极限 $L\ge B(k)$，$V_L$ 能从 $k$ 单独正确计算 $\mathcal W_\xi$（$\xi\le k$）、比较关系及 $\rho_k$。确实，固定 $\gamma<L$ 后的良序性检验只涉及序数、函数、函数族、等价类和子集，所需对象都在 $\max(k,\gamma)$ 以上有限秩内。所有坏超滤都有可见的失败高度。和的定义及其见证也在低秩内。真实的秩函数图属于 $V_L$，由其递归方程唯一确定。无须假设 $V_L$ 满足全套替代。

**取迹。** 若 $u:V_R\to V_R$ 是初等图，$R$ 为极限，$a<R$，$\xi<u(a)$，令 $D=\{A\subseteq a:\xi\in u(A)\}$。它是真超滤，且 $V_R$ 认为 $D\in\mathcal W_a$。给每个 $\gamma<R$，将 $[f]$ 送到 $u(f)(\xi)$ 就保序嵌入 $u(\gamma)$。当 $R\ge B(a)$ 时还可直接推出真实的 $D\in\mathcal W_a$。

**固定秩迫使固定超滤。** 若 $p:V_L\to V_L$ 初等，$L\ge B(k)$ 为极限，$p(k)=k$，$D\in\mathcal W_k$ 且 $p(\rho_k(D))=\rho_k(D)$，则 $p(D)=D$。反设不等。$p$ 在 $k$ 中的移动点集必属于 $p(D)$。否则对每个 $A\subseteq k$，$A$ 和 $p(A)$ 在 $p(D)$ 大的固定点集上一致，故 $A\in D\iff A\in p(D)$。对各个移动点 $\xi<k$，因 $\xi<p(\xi)$，上段取迹给出

$$
w_\xi=\{Y\subseteq\xi:\xi\in p(Y)\}\in\mathcal W_\xi .
$$

由求和公式 $D=\Sigma_{p(D)}w$，故 $\rho_k(D)<\rho_k(p(D))=p(\rho_k(D))$，矛盾。

## 四　两张高图不能在一个高位置给出足够分离的值

设 $d:V_{\Gamma_d}\to V_{\Gamma_d}$ 与 $e:V_{\Gamma_e}\to V_{\Gamma_e}$ 为初等自图，$\Gamma_d,\Gamma_e$ 均为极限且可不同，$d\restriction\delta=e\restriction\delta$。设 $h>\delta$ 为二者定义域中的极限序数，$k=d(h)$、$L=e(h)$，且

$$
\Gamma_d>B(k),\qquad \Gamma_e>B(L),\qquad k<B(k)\le L .
$$

构造序列

$$
\beta_0=k,\qquad D_n=\{A\subseteq h:\beta_n\in e(A)\},
\qquad \beta_{n+1}=\rho_k(d(D_n)).
$$

若 $\beta_n<L$，第 3 节知 $V_{\Gamma_e}$ 判定 $D_n\in\mathcal W_h$。由于两个高度都超过 $B(h)$，该判断真实且在 $V_{\Gamma_d}$ 中仍成立。沿 $d$ 搬运，$V_{\Gamma_d}$ 判定 $d(D_n)\in\mathcal W_k$，由 $\Gamma_d>B(k)$ 得其真实成立。因此新值仍小于 $L$。$D_n$ 及整列 $\vec D$ 的秩都在 $h+\omega$ 以内。无需把定义整列时所用的高图或整列 $\beta_n$ 放在 $V_h$ 附近。

称非平凡初等 $t:V_h\to V_h$ 合格，若 $\operatorname{Fix}(t)=\{\xi<h:t(\xi)=\xi\}$ 属于所有 $D_n$。存在临界点小于 $\delta$ 的合格图。用第 1 节在高处取固定 $h,\vec D$ 的自图 $q$。各个 $D_n$ 都被它固定。按 $\xi<h$ 递归定义

$$
\xi\in U\quad\Longleftrightarrow\quad \xi\notin q(U\cap\xi).
$$

在移动点 $\xi$ 有 $\xi<q(\xi)$，故 $\xi\in q(U)\iff \xi\in q(U\cap\xi)$。因此移动点上 $U,q(U)$ 相反。由于 $q$ 固定 $D_n$，$U,q(U)$ 在 $D_n$ 中的判定相同，两者一致的点集属于 $D_n$。这保证每个 $D_n$ 包含固定点集。限制 $q$ 到 $V_h$ 即可。

取全部合格图中临界点最小的一个 $t$，令 $c=\operatorname{crit}(t)<\delta$。这个最小值仅从 $h,\vec D$ 定义，没有把 $\delta$ 当作定义条件。沿 $d$ 搬运得 $d(c)$ 为 $k,\langle d(D_n):n<\omega\rangle$ 对应的最小值。相应计算在 $V_{\Gamma_d}$ 与 $V_L$ 中都正确。全部候选图、$V_k$ 的满足关系及其余检验在 $k+\omega$ 内。

$V_{\Gamma_e}$ 也能正确计算 $t$ 的初等性，故 $p=e(t):V_L\to V_L$ 是初等图。由合格性，

$$
\beta_n\in e(\operatorname{Fix}(t))=\operatorname{Fix}(p)
$$

对每个 $n$ 成立。特别地 $p(k)=k$，且 $p$ 固定每个 $d(D_n)$ 的比较秩，由第 3 节固定每个 $d(D_n)$。它便固定这整条可数序列及由此确定的 $d(c)$。另一方面

$$
p(d(c))=p(e(c))=e(t(c))>e(c)=d(c),
$$

矛盾。这个论证未假定 $e$ 固定 $V_h$，未假定 $p$ 固定 $\delta$，也未把 $D_n$ 和 $d(D_n)$ 混为一物。

## 五　只需长度 $\delta$ 的一次对角

以下代替[早期的轨道方案](orbit.zh-CN.md)，只用序数递归及替代。两张图的高度可以不同这一点让对角简单得多。

固定极限序数 $h>\delta$。对 $s:\delta\to\delta$ 和序数 $k$，记 $K(h,s,k)$ 表示存在极限序数 $\Gamma>B(k)$ 和初等自图 $d:V_\Gamma\to V_\Gamma$，满足

$$
h<\Gamma,\qquad d(\delta)=\delta,\qquad
d\restriction\delta=s,\qquad d(h)=k .
$$

这是一阶条件，因为只检查集合结构上的满足关系。每个至少有一个像的 $s$ 都有最小可能像 $k_s$。第 4 节说明所有同一 $s$ 的像都小于 $B(k_s)$。否则取一张达到最小像的图及另一张达到相隔至少此界的图，就得到第 4 节的矛盾。两张图的高度均可由各自的见证直接给出，并未要求存在同一高度上的两张图。

所有 $s$ 在一个集合中。因此用分离和替代可定义

$$
A(h)=\sup\left(\{h\}\cup
  \{B(k_s):s\in{}^\delta\delta,\ \exists k\,K(h,s,k)\}\right)+\omega .
$$

没有同时挑选任何一列嵌入。现在按序数递归取严格递增的极限序数列

$$
a_0=\delta+\omega,\qquad
a_{\xi+1}=A(a_\xi),\qquad
a_\lambda=\sup_{\xi<\lambda}a_\xi
\quad(\lambda\text{ 非零极限}),
$$

下标取到 $\delta$。取极限序数 $\Gamma$ 严格超过所有 $B(a_\xi)$，并让整列属于 $V_\Gamma$。用固定参数工具取初等自图 $q:V_\Gamma\to V_\Gamma$ 固定 $\delta$ 和整个序列，且某个 $\xi<\delta$ 被移动。那么

$$
k=q(a_\xi)=a_{q(\xi)}\ge a_{\xi+1}=A(a_\xi).
$$

由于 $q(\xi)<\delta$，高度 $\Gamma$ 严格超过 $B(k)$。因此 $q$ 本身给出 $K(a_\xi,q\restriction\delta,k)$，按 $A$ 的定义须有 $k<A(a_\xi)$，矛盾。

此处既不需要所选的高图固定比较界的定义，也不需要 $V_\Gamma$ 满足替代。只有元论证在 ZF 内用到了替代，局部图仅涉及集合结构上的初等性。
