# 142　外部的首次纯反例比内模型低一秩

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md) 的单个平稳两式族，外层为封闭高度 $V_\Lambda$，共同临界点为 d，$X=V_{d+1}$，$W_0=(\operatorname{HOD}_X)^{V_\Lambda}$。对模型 N 中的传递集 M，要求 $d\in M$。令 $r(N,d)$ 为首个出现这种 M 却没有临界点低于 d 的初等自图的秩。

**定理。**

$$
             \boxed{\qquad r(V_\Lambda,d)=d+1,\qquad
                                   r(W_0,d)=d+2 .\qquad}
\tag{1}
$$

两边有完全相同的 X、完全相同的 X 上初等自图以及完全相同的 d 完备超滤。两个反例都可取成没有任何非恒等初等自图的纯传递集。

## 一　不提升秩的编码

先只用 ZF。设 d 是无限极限序数，$1\le n<\omega$，$X_k=V_{d+k}$。下列两个断言等价。

* 对每个 $D\subseteq X_n$，$(X_n,\in,D)$ 有临界点低于 d 的初等自图。
* 对每个传递 $M\subseteq X_n$ 且 $d\in M$，$(M,\in)$ 有临界点低于 d 的初等自图。

前向直接用 D 标记 M 并限制图。d 从 $X_n$ 的最大序数退 $n-1$ 步得到，因而被固定。反向把任意 D 编入一个纯传递集。对 $z\in X_k$ 定义

$$
 T_0(z)=\langle0,z\rangle,\qquad
 T_{k+1}(z)=\{1\}\cup\{T_k(y):y\in z\}.
$$

$T_k$ 是 $X_k$ 到自身的单射，值非空且不含 0，故非序数。各式均可在相应域内一阶检验。取

$$
 J_1=\{\langle1,\alpha\rangle:\alpha<d\},\qquad
 J_n=\{d+n-2\}\quad(n\ge2).
$$

对 $Y\in X_n$ 及 $\epsilon=0,1$，写

$$
 E_\epsilon(Y)=J_n\cup\{\epsilon+1\}
                \cup\{T_{n-1}(z):z\in Y\}.
$$

各码都是 $X_{n-1}$ 的子集，秩恰为 $d+n-1$，非空且不含 0。取

$$
 M=X_{n-1}\cup\{d\}\cup\{E_0(Y):Y\in X_n\}
                         \cup\{E_1(Y):Y\in D\}.
$$

这是秩恰为 $d+n$ 的传递集。若 $n=1$，最大序数是 d，$X_0$ 在 M 中由“属于某个元素”识别。因为 $V_d$ 中每个元素的单点集仍在 $V_d$，且没有元素包含任何秩为 d 的对象。若 $n\ge2$，最大序数 $m=d+n-2$，$X_{n-1}$ 由 $m\notin x$ 识别。两种情形都能识别 d、额外的非序数、两类标记及编码的内容。

在 M 内用 $E_0(Y)$ 表示 Y。$z\in Y$ 等价于 $T_{n-1}(z)\in E_0(Y)$，$Y\in Y'$ 则等价于存在 $z\in X_{n-1}$ 具有 Y 的全部成员且 $T_{n-1}(z)\in E_0(Y')$。检查相同内容是否还有第二标记，就得到 D。于是 $(X_n,\in,D)$ 已在 M 中无参数解释。每个 $z\in X_{n-1}$ 都由自身唯一定义其代表，故所诱导自图和原图在 d 以下作用相同。反向得证。

而且 M 上若有初等图逐点固定 d 中的序数，则它逐点固定 $V_d$。这是在已识别的 $V_d$ 上按秩归纳，所有 $V_\alpha$、$\alpha<d$ 均固定。再从 $V_d$ 一层层用幂集内的成员检验，直到固定 $X_{n-1}$ 的每一项。所有新增元素都是这个域的子集，故也逐点固定。这说明若谓词 D 排除了低临界点图，所得 M 已完全没有非恒等初等自图。

## 二　外层只需一个短外图

设有 $e:V_{d+1}\prec V_{b+1}$，临界点为 d。由[原稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md)，有一列 d 上的超滤 $(D_n:n<\omega)$，使任何非平凡 $t:V_d\prec V_d$ 都有一个 n 满足 $F_t\notin D_n$，其中 $F_t=\{\xi<d:t(\xi)=\xi\}$。这些超滤由 e 以种子求得，故为 d 完备。此处只需短外图，不需要先有两式族。

把所有 $n<\omega$、$A\subseteq d$ 满足 $A\in D_n$ 的二元组用标签编码成一个 $D\subseteq X$。若 $j:(X,\in,D)\prec(X,\in,D)$，则 $j(d)=d$，每个 $D_n$ 满足

$$
                        A\in D_n\iff j(A)\in D_n .
$$

令 $t=j\restriction V_d$。按 $\xi<d$ 递归定义

$$
                      \xi\in A\iff \xi\notin t(A\cap\xi).
$$

在 $t(\xi)>\xi$ 处，$t(A\cap\xi)=j(A)\cap t(\xi)$，故 A 与 $j(A)$ 的真值相反。若 $d\setminus F_t\in D_n$，就会违反上一等价式。所以 $F_t\in D_n$ 对每个 n 成立。63 迫使 t 平凡。因此这个 D 排除全部低临界点图。

使用第一节 $n=1$ 的编码，便得到纯反例。任何含 d 的集合秩至少 $d+1$，所以这一秩精确。将原两式族任一成员限制到 X 即得所需短外图，它是 $V_\Lambda$ 中的集合。故得 (1) 左半。右半由[141](141-first-pure-transitive-obstruction-at-rank-d-plus-two.zh-CN.md) 的结论及第一节 $n=2$ 的编码给出。

## 三　差别不在单张图和单张超滤

X 在两模型中相同。对 X 上的任一初等自图 j，$t=j\restriction V_d$ 是 $V_d$ 的子集，属于 X。又 $j[d]$ 在 d 中共尾，故对 $Y\in X$，

$$
                          j(Y)=\bigcup_{\alpha<d}t(Y\cap V_\alpha).
$$

整张 j 因此在 W₀ 中可由 t 恢复。反向初等性对相同集合结构绝对。全部 d 完备超滤相同已见 138 第一节。

特别地，外部检验列的每一项和每一个有限前缀都属于 W₀，但整列不属于 W₀。否则在 W₀ 内可作第二节的编码，而[133](133-a-transitive-model-for-arbitrary-predicates-one-rank-higher.zh-CN.md) 在 W₀ 内的规则对任何这样的单一谓词都给出低临界点图。这里真正换掉的是可以一并给出的谓词及纯传递集。两侧的失败秩差异不能从单张低图的存在性看出。
