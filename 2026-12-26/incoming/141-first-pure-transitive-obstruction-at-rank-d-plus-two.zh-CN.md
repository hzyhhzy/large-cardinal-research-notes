# 141　纯传递集上的首次失败恰在秩 d 加二

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在[138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md) 的 W₀ 中，所有幂集和自图均按 W₀ 计算。记 $X=V_{d+1}$。

**定理。**

$$
 \boxed{\quad
  \min\{\operatorname{rank}(M): M\text{ 传递},\ d\in M,\
     (M,\in)\text{ 没有临界点低于 d 的初等自图}\}=d+2 .
        \quad}
\tag{1}
$$

在秩 $d+1$ 处，甚至任意有限关系扩张都有[140](140-all-transitive-sets-and-all-finite-expansions.zh-CN.md) 所列的一整族图。阻塞实例是秩 $d+2$ 的一个纯传递集，未断言它就是整个 $V_{d+2}$。

## 一　少一层时

若 $\operatorname{rank}(M)\le d+1$，则 $M\subseteq X$，故可由 X 编号。只要 $d\in M$，即适用 140。另一方面，由 Cantor 对角法，$Z=\mathcal P(X)=V_{d+2}$ 不能由 X 编号。故存在 Z 上有限多个关系，使扩张后的 Z 没有低临界点自图。

先把这些关系编成 Z 上的一个谓词 $B\subseteq Z$。给出具体的有限元编码。若 $z\in X$，则 $z\subseteq V_d$，对不同 i 取不交编码

$$
             T_i(z)=\{\langle i,0,0\rangle\}
                       \cup\{\langle i,1,y\rangle:y\in z\}.
$$

这仍是 X 的元素。对关系符号编号和各个坐标使用不同标签，有限元组 $(Y_1,\ldots,Y_m)\in Z^m$ 可用一个符号标记和全部 $T_i(z)$，$z\in Y_i$ 组成的 X 子集编码。符号标记取保留的标签作用在空集上的值。Z 内从 d 一阶可定义这些编码。d 也是 Z 内最大序数 $d+1$ 的前驱，故任何初等自图都固定它。让 B 由原来各关系中成立的全部编码组成即可。

## 二　不提高秩地去掉谓词

对 $z\in X$ 定义

$$
            T(z)=\{\langle3,0\rangle\}
                       \cup\{\langle4,y\rangle:y\in z\}.
$$

这是 X 内非序数的单射编码，因为它非空且不含 0。对 $Y\in Z$ 和 $\epsilon=0,1$ 定义

$$
                  E_\epsilon(Y)=\{d,\epsilon+1\}
                                   \cup\{T(z):z\in Y\}.
$$

它是 X 的子集，秩恰为 $d+1$，不含 0，因而不是序数。两个标记分别可由是否含 1、2 识别。

现在取

$$
               M=X\ \cup\ \{E_0(Y):Y\in Z\}\
                         \cup\ \{E_1(Y):Y\in B\}.
$$

它传递，包含 d，秩为 $d+2$。其中最大序数正是 d，且 X 由条件 $d\notin x$ 定义，因为每个新增元素都含 d。$T(z)$ 的定义可以在 M 中照原式核对，所需的有序对全在 $V_d$ 中。

在 M 内用含 d、1 的新增元素作为 Z 的代表。$z\in Y$ 当且仅当 $T(z)\in E_0(Y)$。因此 $Y\in Y'$ 当且仅当有 $z\in X$，满足

$$
     (\forall w\in X)\ (w\in z\ \longleftrightarrow\
                           T(w)\in E_0(Y)),\qquad T(z)\in E_0(Y').
$$

$Y\in B$ 也能表达，只需有相同 T 内容而带另一标记的新增元素。这里 $X$ 是定义出的域，公式用它作量词限制，不需把 X 本身点名为 M 的元素。

故 $(Z,\in,B)$ 在 $(M,\in)$ 中无参数可解释。对每个 $z\in X$，其代表 $E_0(z)$ 由 z 在 M 中唯一定义。因此 M 的任一初等自图在所解释结构上的作用，与它在 X 的原作用一致。特别地，若其临界点低于 d，就给出第一节已排除的图。证得 (1)。

这条秩界说明，高一层谓词的两式规则能使全部底层传递对象具有丰富的自图，却仍可在下一秩找到无额外谓词的失败实例。结论是关于特定传递 ZF 模型内的精确区分，没有将该模型内部缺图误作外部缺图。
