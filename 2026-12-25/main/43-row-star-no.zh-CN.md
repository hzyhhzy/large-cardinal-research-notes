# 43　单行自检不能用另一份被搬运的测度修补

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

下面是[第 42 篇](42-one-action-no.zh-CN.md)的另一项后果。保留 $H,r,R,J_f$ 及其中的约定。给一条从同一作用中取得的吸收行

$$
k_i=J_{f_i},\qquad k_i k_j=k_j\ (i<j),\qquad
\operatorname{crit}(k_i)=d .
$$

令 $S=\{\lambda:k_\lambda(d)=\lambda\}$。

**定理。** 对每个 $\lambda\in S$ 和 $d$ 上每个正规测度 $U$ 都有

$$
R\cap\lambda\notin k_\lambda(U),\qquad
S\cap\lambda\notin k_\lambda(U).
$$

这里 $U$ 可随 $\lambda$ 改变，并不要求它来自原行。

证明。$d=r_a$，令 $f=f_\lambda$。由跳跃严格递增知 $f_i(a)\ge i$。因而

$$
\lambda=r_{f(a)}\ge f(a)\ge\lambda,
$$

故 $r_\lambda=\lambda$，$f(a)=\lambda$。$\lambda$ 为封闭高度，$a\le d<\lambda$，所以 $\beta=\sup_{\xi<a}(f(\xi)+1)<\lambda$。

取 $g$ 在 $[\beta,\lambda)$ 上将每项送到其后继，在其余地方恒等。则 $g\circ f=f$，所以 $v=J_g$ 满足 $v k_\lambda=k_\lambda$。特别地，$v$ 固定 $\lambda$ 和 $W=k_\lambda(U)$。沿用[对角不动点论证](42-one-action-no.zh-CN.md)，$v$ 在 $W$ 几乎处处不动。但 $v$ 移动所有 $r_i$，$\beta\le i<\lambda$。其余较小的高度值有界，故 $R\cap\lambda\notin W$。$S\subseteq R$ 给出第二式。$\square$

## 在任意吸收行中的判据

以上证明只需要一张固定 $k_\lambda(U)$ 而移动其中几乎所有指定端点的图。对普通吸收行，设有一个初等自图 $v$ 满足 $v k_\lambda=k_\lambda$。就有

$$
S\cap\lambda\in k_\lambda(U)\quad\Longrightarrow\quad
\{\rho\in S\cap\lambda:v(\rho)=\rho\}\in k_\lambda(U).
$$

因此把许多局部移动合成一张图时，必须检验所得作用是否真的在**测度所在的秩层**仍为初等且保持该测度。只在序数上做合成，会丢失这个关键性质。
