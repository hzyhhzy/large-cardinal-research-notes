# 36　种子生成集的原像恰是一个更高的初等段

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

按 [35](35-condensation.md) 取满射 $E:K\times X\to H$。以下

$$
                        H_b=E[b\times X]\qquad (b\le K)
$$

只表示这张表的初段值域，并不先假设它传递。对 $b<K$，有 $H_b\in H$，因为域小，且每个像的传递闭包小，可以使用 [30](30-hereditary-small-model.md) 的小并封闭性。

任给 $P\in\mathcal C$，取 [31](31-two-external-actions.md) 的图 $u,v$，同时保持 $P,E,\Pi,X,d$。以下初等性相对于 $\mathfrak H=(H,\in,P,E,\Pi,X,d)$ 而言，谓词按图的关系来写。记

$$
        d<k=u(k)<v(k)=\ell<K,\qquad
        T=\{v(f)(k):f\in H,\ \operatorname{dom}(f)=k\},
        \qquad D_*=\{A\subseteq k:k\in v(A)\}.
$$

幂集在 $W'$ 中取，$D_*\in H$。图可在 $V_L$ 中使用，结论涉及的有界结构和超滤则属于 $W'$。

## 一　两处切点

**定理。** 存在 $k<\mu\le\ell$，使

$$
\begin{aligned}
       H_k&=\{x\in H:u(x)=v(x)\},\\
       H_\mu&=\{x\in H:u(x)\in T\}.
\end{aligned}
\tag{1}
$$

三处 $b=k,\mu,\ell$ 均有 $H_b$ 传递，$\mathrm{Ord}\cap H_b=b$，且

$$
                          H_b\prec\mathfrak H .
$$

先看 $H_k$。若 $x=E(\beta,y)$，$\beta<k,\ y\in X$，则 $u(x)=v(x)$。反向，令 $\rho(x)$ 是最小的序数下标 $\beta$，使得某个 $y\in X$ 满足上式。若 $u(x)=v(x)$，则 $u(\rho(x))=v(\rho(x))$，从而 $\rho(x)<k$，这里使用 [31](31-two-external-actions.md) 的全尾分歧。

对第二行，令

$$
                    \mu=\min\{\beta<K:u(\beta)\notin T\}.
$$

存在性及 $\mu\le\ell$ 由 [33](33-omitted-images.md) 给出。因 $v[H]\subseteq T$ 且 $u(k)=k\in T$，有 $\mu>k$。若 $\gamma>\mu$ 且 $u(\gamma)\in T$，用 [32](32-uniform-coding.md) 取 $y\in X$ 使 $\pi_\gamma(y)=\mu$。于是 $u(\mu)=\pi_{u(\gamma)}(v(y))\in T$，矛盾。故第二行右侧的序数恰为 $\mu$。同理，利用 $u(y)=v(y)\in T$ 以及 $T$ 对带给定类参数的唯一定义封闭，得到

$$
                    u(x)\in T\iff u(\rho(x))\in T
                                 \iff \rho(x)<\mu .
$$

这给出了第二行。

(1) 右侧的两个集合均含 $X$ 全部成员，均对 $\mathfrak H$ 的唯一定义封闭。为证初等性，若带参数的存在式在 $\mathfrak H$ 中为真，先取能用 $E$ 给出某个见证的最小序数下标。它由原参数唯一定义。再取相应的任意 $X$ 输入，就有一个见证在所考察的集合里。故 $H_k,H_\mu$ 均为初等子结构。

这些子结构也是传递的。若 $A$ 为其中一个成员，在 $H$ 中有从 $X$ 的子集到 $A$ 的满射。由初等性，某张这样的满射在子结构内。全体 $X$ 输入都在子结构内，故 $A$ 的每个成员也都在里面。对 $H_\ell=v(H_k)$ 的对应结论由沿 $v$ 搬运得出。这里 $v$ 保持集合 $H$、诸类和 $\mathfrak H$ 本身，故可搬运关于集合结构的初等性判断。

## 二　较小段上的公共图可以在较大段内恢复

对 $b=k,\mu,\ell$，[32](32-uniform-coding.md) 给出的 $\mathcal P(\beta)$ 在 $\beta<b$ 时属于 $H_b$，且它的全部成员也在 $H_b$ 内。这个论断使用 $H$ 中的全幂集，不限于某个较小构造层已经列出的子集。

写 $t=u\restriction V_d\in X$。在 $H$ 中，由 $k,t$ 与给定类唯一决定 $H_k$ 以及

$$
                     u\restriction H_k=v\restriction H_k .
$$

确实，若 $\beta<k$，用 $\pi_k(y)=\beta$ 得 $u(\beta)=\pi_k(t^+(y))$。再沿 $E$ 读出 $H_k$ 上的作用即可。$H_k$ 及限制图的存在性由 [30](30-hereditary-small-model.md) 保证。因此两者都属于 $H_\mu$，也都属于 $H_\ell$。

而 $D_*\notin H_\mu$，正是 [33](33-omitted-images.md) 的对角线和 (1) 第二行。它是 $H$ 内一张 $k$ 上的超滤，作用在 $H_\mu$ 所含的完整 $\mathcal P(k)$ 上。

## 三　所有较低段的超滤都可写成同一张超滤的和

若 $B\in H_\mu$ 是 $k$ 上的任意超滤，则有一张表 $w\in H$ 满足

$$
     \{\alpha<k:w(\alpha)\text{ 是 }\alpha\text{ 上的超滤}\}\in D_*,
$$

且对每个 $A\subseteq k$，

$$
             A\in B\quad\Longleftrightarrow\quad
               \{\alpha<k:A\cap\alpha\in w(\alpha)\}\in D_* .
                 \tag{2}
$$

事实上，按 (1) 取 $w$ 使 $u(B)=v(w)(k)$。沿 $v$ 在 $k$ 求值得第一项。$\mathcal P(\alpha)$ 在相关段内计算完整。第二项由

$$
               A\in B\iff u(A)\in u(B)
                  \iff v(A)\cap k\in v(w)(k)
$$

及 [33 第一节](33-omitted-images.md) 即得。若 $B$ 满足可数完备、非主或包含所有闭无界集等无外参数的性质，可同时要求 $w(\alpha)$ 在 $D_*$ 几乎处处有相应性质。

(2) 本身没有宣称全体超滤的比较关系良基。也没有把 $D_*$ 误当作属于较小段的超滤。若把 $B=D_*$ 放进 (2)，对角递归会立即给出矛盾。
