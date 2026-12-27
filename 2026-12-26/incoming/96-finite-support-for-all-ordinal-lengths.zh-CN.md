# 96　任意序数长度的有限支持表示与所有严格增映射的作用

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[83](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md)、[85](85-exact-finite-support-and-all-range-intersections.zh-CN.md) 与[90](90-the-direct-limit-and-the-finite-intersections.zh-CN.md) 可以一起推到长下标。这次无需额外假定一个长下标作用。基础只是一张 $q:V_d\prec V_d$ 与 d 的封闭性。用[93 第一节](93-a-long-chain-with-one-external-cardinality.zh-CN.md) 的线性迭代记号，所用下标可为任意低于 d 的序数。

## 一　有限下标

把自然数 m 看成有限序数。若 $f:m\to n$ 严格递增，令 $Q_f:V_d\to V_d$ 为 83 式 (2) 所给的普通复合，其中遗漏处取 $n\setminus\operatorname{ran} f$。等价地，先把 f 延长到 $\omega$，在 m 以后依次取 $n,n+1,\ldots$。这样

$$
     Q_{gf}=Q_gQ_f,\qquad Q_{h_i^m}=q_i\quad(i\le m),
$$

$h_i^m:m\to m+1$ 跳过 i。特别地，$h_m^m$ 是自然包含。由 83 的应用关系，

$$
             Q_f:(V_d,\in,q_m)\prec(V_d,\in,q_n).
\tag{1}
$$

确实每次跳位时 $q_i\cdot q_m=q_{m+1}$，带谓词的初等性按 93 第一节在共同固定的反射段上验证。一般情形分解为这些跳位。

## 二　只用有限集合表示长迭代

对线性序 L，取其全体有限子集按包含排序。每个 m 元子集 S 配结构 $(V_d,\in,q_m)$。若 $S\subseteq T$，用包含在两边递增枚举下给出的严格增映射 f，转移图取 $Q_f$。记此系统的直接极限为 $\mathcal A(L)$，元素写成 $[S,x]$。

对序数 $\lambda<d$，

$$
                \boxed{\quad \mathcal A(\lambda)
                           \cong(N_\lambda,\in,q_\lambda).\quad}
\tag{2}
$$

在零处显然。若长度为 $\lambda+1$，可只用含末项 $\lambda$ 的有限子集。把各子集的末项删去，纯成员关系上的转移图不变，因为两边都添一个新的最大项，遗漏位置不变。因此纯结构仍为 $N_\lambda$。新谓词在原先 m 元子集处由 $q_{m+1}=q_m\cdot q_m$ 给出。应用用有界限制取并，逐点可由原谓词定义，故极限处为 $q_\lambda\cdot q_\lambda=q_{\lambda+1}$。从 $\lambda$ 到 $\lambda+1$ 的包含在每个 m 元子集处由 $Q_{h_m^m}=q_m$ 作用，所以就是 $q_\lambda$。极限序数处，任一有限子集都已在较早的初段内，所得结构和转移图正是各初段结构的通常直接极限。由线性迭代良基性，(2) 识别的是实际传递模型。

任意严格增 $f:\lambda\to\mu$ 都因而给出一张图

$$
     J_f:(N_\lambda,\in,q_\lambda)\prec(N_\mu,\in,q_\mu),
               \qquad [S,x]\longmapsto[f[S],x].
\tag{3}
$$

有限个参数可用同一个 S 表示，所以它是初等图，且 $J_{gf}=J_gJ_f$。若 f 是初段包含，$J_f=i_{\lambda\mu}$。所有图都在外部同时给出。特别地每个同长作用与最后的 $q_\lambda$ 交换。

## 三　最小支持和值域

对 $x\in V_d$ 令

$$
             I_m(x)=\{i<m:x\notin\operatorname{ran}q_i\}.
$$

对 $f:m\to n$ 有

$$
                      I_n(Q_f(x))=f[I_m(x)] .
\tag{4}
$$

若 $k<n$ 被漏去，分解 $f=h_k^{n-1}g$ 即得 k 不在左边。若 $k=f(i)$，把 $k+1$ 插入 f 的值列并将其后原有的各值加一，得 $H:m+1\to n+1$。则

$$
     h_k^n f=Hh_i^m,\qquad h_{k+1}^n f=Hh_{i+1}^m.
$$

用 85 式 (1) 在整个 $V_d$ 上的等值判据和 $Q_H$ 的单射性即得 (4)。

因此若 $S=\{s_0<\cdots<s_{m-1}\}$，定义

$$
       \operatorname{supp}([S,x])=\{s_i:i\in I_m(x)\}
$$

与表示无关。若某一项不在支持中，写 $x=q_i(y)$，便可删去 $s_i$ 而将代表改为 y。逐次删去所有多余项后，得到唯一的最小表示，唯一性用同一子集到极限的单射性。于是

$$
\begin{gathered}
 \operatorname{supp}(J_f(z))=f[\operatorname{supp}(z)],\\
 J_f(z)=J_g(z)\ \Longleftrightarrow\
                f\restriction\operatorname{supp}(z)
                    =g\restriction\operatorname{supp}(z),\\
 z\in\operatorname{ran}J_f\ \Longleftrightarrow\
                    \operatorname{supp}(z)\subseteq\operatorname{ran}f .
\end{gathered}
\tag{5}
$$

第二行取同域同目标。对任意多个值域，交即为允许下标交的递增枚举所给的初等值域，坍缩是相应序型的迭代模型。空支持的部分就是 $i_{0\lambda}[V_d]$。

## 四　临界列及内部整图的障碍

对 $\xi<\lambda$，$c_\xi=[\{\xi\},c_0]$。先把唯一的下标送到 $\xi$ 并计算至 $\xi+1$ 层，在那里正得 $c_\xi$，此后临界点都更高，所以该序数不变。故

$$
                       J_f(c_\xi)=c_{f(\xi)}.
$$

若 $f:\lambda\to\lambda$ 首动 $\xi$，$J_f$ 的临界点就是 $c_\xi$。因为所有低于 $c_\xi$ 的序数已在初段包含图 $i_{\xi\lambda}$ 的值域中，支持全低于 $\xi$。

这项长作用有一个必须保留的限定。设 f 非平凡，取 $\eta=\sup_n f^n(\xi)\le\lambda$。则 $c_\eta$ 在 $N_\lambda$ 中正则，因为它是 $N_\eta$ 内一张有界限制均在该模型的图的临界点，此后仍正则。由临界点列在极限处的连续性，

$$
                        c_\eta=\sup_{n<\omega}J_f^n(c_\xi).
$$

所以 $J_f$ 在 $c_\eta$ 下面的整张序数作用不可能属于 $N_\lambda$。外部的式 (3) 并不自动给出 $N_\lambda$ 内含这些完整图的族。
