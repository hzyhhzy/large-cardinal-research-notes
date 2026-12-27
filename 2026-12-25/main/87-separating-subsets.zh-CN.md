# 87　两张保持关系的自图迫使低图留下新的子集

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

给封闭高度 $\Lambda$ 上的非平凡初等自图 $q,p$。假设 $p$ 对 $(V_\Lambda,\in,q)$ 初等，且

$$
h=\operatorname{crit}(p)>\nu=\sup_{m<\omega}q^m(\operatorname{crit}(q)).
$$

也可在足够高的共同固定秩段中工作。对 $q$ 作应用尾移，直至 $q(h)=h$。$p$ 仍保持新 $q$，它的临界点仍小于 $h$。下文用 $q$ 表示换过的图，$L=p(h)$。令

$$
B(q,h)=\{q(f)(x):f\in V_\Lambda,\ x\in V_h,\
                q(f)\text{ 是函数且在 }x\text{ 处有定义}\}.
$$

取 $f$ 为常值函数也包含了所有像点。定义允许任意低秩参数，不要求 $x$ 为序数。

**定理。** 必有 $A\subseteq h$ 不属于 $B(q,h)$。更强，两个 $h$ 完备超滤能在 $B(q,h)$ 包含的全部 $h$ 子集上完全一致，却在整个 $\mathcal P(h)$ 上不同。

## 证明

$p$ 保持 $q$，故在此处的所有参数上 $p(q(x))=q(p(x))$。又 $q(L)=L$。取两图共同固定的极限高度 $\gamma>L+\omega$，令 $P=p\restriction V_\gamma$。则 $q(P)$ 与 $P$ 都是 $V_\gamma$ 的初等自图，它们都逐点固定 $V_h$。给定任一高秩 $f$ 可以把 $\gamma$ 选得还高于 $f,q(f)$，做法是交替迭代两张图的序数上界再取可数上确界。对于 $q(f)(x)\in\mathcal P(h)$，

$$
q(P)(q(f)(x))
  =q(P)(q(f))(x)
  =q(p(f))(x)
  =p(q(f))(x)
  =p(q(f)(x)).
$$

把 $P$ 换作选得更高的限制不改变 $q(P)$ 对低处子集的值，因为所有限制相容，且 $q(h)=h$。

对每个 $\eta<L$，记

$$
D_\eta=\{A\subseteq h:\eta\in p(A)\},\qquad
D'_\eta=\{A\subseteq h:\eta\in q(P)(A)\}.
$$

故二者在 $B(q,h)\cap\mathcal P(h)$ 上相同。二者均 $h$ 完备，且当 $q(\eta)=\eta$ 时有 $D'_\eta=q(D_\eta)$。

取[第 63 篇](63-countable-test.zh-CN.md)的 $\beta_0=h$、$\beta_{n+1}=\rho(D_{\beta_n})$。若每个 $\beta_n$ 都固定，由比较秩的移动引理，$q$ 固定全部相应超滤，矛盾。因此存在第一处 $n$ 使得 $q(\beta_n)=\beta_n$ 但 $q(\beta_{n+1})>\beta_{n+1}$。此时

$$
q(D_{\beta_n})\ne D_{\beta_n},
\qquad
q(D_{\beta_n})=D'_{\beta_n}.
$$

这就是所需的两枚超滤。事实上它们有严格的局部比较关系
$D_{\beta_n}\lhd q(D_{\beta_n})$。

## 一个更强的缺失

令 $\mathcal B=B(q,h)\cap\mathcal P(h)$。由两枚超滤的 $h$ 完备性，它们一致的集合族对补、对少于 $h$ 个集合的并及交封闭。于是从 $\mathcal B$ 用这些布尔运算作任意层次的良基生成，仍得不到全部 $\mathcal P(h)$。这也排除了把每个 $h$ 子集写成少于 $h$ 个可表示子集的并。

在 totally Reinhardt 的高度，给定一张低图 $q$，把它的图作为谓词即可取得任意高临界点的保谓词图 $p$。若希望不更改低图，可改用应用尾项 $q_m$。每个实际 $h$ 都对所有充分大的 $m$ 同时具有上述缺失。这没有排除这种双图配置本身。

## 可指定的反例

实际可取

$$
A=\operatorname{Fix}(q)\cap h.
$$

因 $p$ 保持 $q$ 而 $p(h)=L$，有 $p(A)=\operatorname{Fix}(q)\cap L$，故 $A\in D_{\beta_n}$。由第 63 篇移动引理本身的证明，$D_{\beta_n}\ne q(D_{\beta_n})$ 就给出 $h\setminus A\in q(D_{\beta_n})$。因此这一个明确的 $A$ 已在上一节描述的全部良基布尔生成之外。
