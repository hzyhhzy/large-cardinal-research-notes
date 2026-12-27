# 111　应用运算也能在整个新结构上内在计算

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[110](110-parameter-free-bi-interpretability.zh-CN.md) 给出普通复合的同构。设其低图条件成立，写 $H=\mathcal H_d$。对 $X\in H$，若在 H 中有一个秩低于 d 的集合的子集部分满射到 X，就称 X 为小集。这里 d 是 H 的最大基数，且秩低于 d 的集合及其全部子集都在 H 中。这个定义在 H 内可用一阶公式表达。

**定理。** 设 $f,g:H\prec H$。每个小集 X 都有 $g\restriction X\in H$，且

$$
       \boxed{\quad f\circledast g=
              \bigcup_{X\text{ 小}} f(g\restriction X):H\prec H.\quad}
\tag{1}
$$

这个公式在外部解释对所有小集取并，每个被 f 作用的输入都是真的 H 元素。由限制到 $V_d$，这恰好对应于通常的应用。所以临界点、普通复合、应用和所有由这两种运算给出的等式都可以保留。

## 一　任意小集上的限制都在 H 中

若 $x_i$ 是用低秩域 I 编号的一族 H 元素，则[105 第三节](105-the-canonical-union-and-its-ordinal-height.zh-CN.md) 说明整族在 H 中。其值域属于 H，因为取定义域、值域等运算可在含整族的某个 $L(V_\beta)$ 中完成，秩仍然低于 $\Omega_d$。因此任意外部可用低秩域编号的 H 的子集都是小集。用 $(x_i,g(x_i))$ 代替 $x_i$ 得所需的图限制。两个小集的并仍小。

## 二　各像的域确实覆盖 H

若 $X\subseteq Y$ 都小，则 $f(g\restriction X)$ 是 $f(g\restriction Y)$ 对 $f(X)$ 的限制。由于小集对二元并封闭，这些图可合并。对整个 H 的覆盖需要额外核对，因为 $f(X)$ 还可以含有不是逐点像的元素。

对 $\beta<d$，令

$$
      X_\beta=\{\operatorname{val}_d(s): s\in V_\beta
                      \text{ 是 110 的合法低码}\}.
$$

由第一节它是小集，且在 H 内从 $\beta$ 和最大基数唯一定义。合法性的判定和求值在 110 第三节已证明绝对。于是

$$
                 f(X_\beta)=X_{f(\beta)},\qquad
                  \bigcup_{\beta<d}f(X_\beta)=H .
$$

后式利用 $f(\beta)\ge\beta$ 以及每个 H 对象都有低码。故 (1) 的域确为 H。

对每个固定公式，$g\restriction X$ 在 X 中的有限输入上保持并反映 H 的真值。这一项是关于 H 的一条带集合参数的句子，沿 f 搬运得 $f(g\restriction X)$ 的相应断言。任意有限多个参数可放入同一像域，故 (1) 初等。

## 三　与原来应用的对应

每个 $V_\alpha$，$\alpha<d$，都是小集。$g\restriction V_\alpha\in V_d$，且 $f(V_\alpha)=V_{f(\alpha)}$。所以

$$
     (f\circledast g)\restriction V_d
        =\bigcup_{\alpha<d}
          (f\restriction V_d)((g\restriction V_d)\restriction V_\alpha)
        =(f\restriction V_d)\cdot(g\restriction V_d).
$$

再由 110 的唯一性得到

$$
                      (u\cdot v)^\uparrow=u^\uparrow\circledast v^\uparrow .
$$

整个并没有把定义域为 $V_d$ 的图加入 H。若图是 H 中的集合，它的定义域也会属于 H，与 $V_d\notin H$ 矛盾。因而 (1) 特地对小集取并，不能随意将其中的 X 换成所有低于 $\Omega_d$ 的秩段。
