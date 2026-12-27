# 88　在同一个遗传最终稳定模型中，两处可数共尾点同时恢复正则性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[87](87-perfect-eventually-dominating-families-of-tests.zh-CN.md) 取了两图的普通复合。这里用上[固定方程路线 123 式 (2)](../stronger-ranks/123-a-common-divergent-pair-and-two-missing-full-actions.md) 中首次分歧点还具有的正则性。本篇先给不依赖入射图的引理，再代回。

## 一　条件与两处高度

在封闭的 $V_d$ 上给定一张非平凡初等自图 q。设 $K<d$ 被 q 固定，有外部不可数正则基数 $k<K$ 满足

$$
             q[k]\subseteq k,\qquad
           (\forall \beta\in[k,K))\quad q(\beta)>\beta .
\tag{1}
$$

写 $q_i=q^i(q)$ 为[83](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md) 的应用尾图。这一写法在共同固定的充分高段中理解。令

$$
  c=\operatorname{crit}(q),\quad c_i=q^i(c),\quad
  \delta=\sup_i c_i,\qquad k_i=q^i(k).
$$

记 W 为 83 中的遗传最终稳定模型。它是高 d 的传递 ZF 模型，含全部序数和 $V_\delta$，每个 $q_i$ 对 W 初等，每个 W 中的对象都被充分晚的全部 $q_i$ 固定。

先看 $c<k$ 的情形，此时 $\delta<k$。$c_i$ 严格递增共尾于 $\delta$。$k_i$ 严格递增共尾于 K，因为若其上确界小于 K，就给出 (1) 排除的不动点。每个 $k_i$ 在外部仍正则，且

$$
     q_i[k_i]\subseteq k_i,\qquad
     q_i(\beta)>\beta\quad(k_i\le\beta<K),\qquad
     q_i(k_{i+j})=k_{i+j+1}.
\tag{2}
$$

前三个断言靠搬运，最后的移位也可由 $q_i\circ q^i=q^i\circ q$ 直接核对。在 $k_i$ 以下，$q_i$ 的固定点无界。给定任意下界，从更大的序数出发按 $q_i$ 普通迭代可数次，再取上确界。用正则性、第一条包含和可数连续性即可。

若 $c=k$，同样的序列合并为一条，下述关于 K 的结论也成立，其中低位的正规性可直接使用。

## 二　正则性

**定理。** W 同时认为 $\delta$ 与 K 正则。更精确地，若 $B\in W$ 在 K 中无界，则凡 $q_i(B)=B$ 就有

$$
                        \sup(B\cap k_i)=k_i .
\tag{3}
$$

若不然，取 $q_i$ 固定的 $\lambda$ 使

$$
               \sup(B\cap k_i)<\lambda<k_i .
$$

沿 $q_i$ 普通迭代得对每个自然数 j 都有

$$
          \sup(B\cap k_{i+j})=q_i^j(\sup(B\cap k_i))<\lambda .
$$

由 $k_{i+j}$ 共尾即得矛盾。

现在若 W 有共尾函数 $f:\nu\to K$ 且 $\nu<K$，在外部取 i 使 $q_i(f)=f$ 且 $\nu<k_i$。外部正则性给 $\sup(\operatorname{ran} f\cap k_i)<k_i$，与 (3) 冲突。$\delta$ 的同一证明只需将 $k_i$ 换成 $c_i$，该处所有更小的序数都固定。这和[64 第二节](64-first-new-seed-breaks-extensionality.zh-CN.md) 的低位计算相符。

(3) 对 W 认为无界的集合可直接使用，因为无界性在两处绝对。它还表明 W 中的每个 K 上 club 都包含所有充分晚的 $k_i$。

## 三　两张超滤及它们的联合分布

在外部定义

$$
\begin{aligned}
 U&=\{B\in\mathcal P^W(\delta):\text{所有充分大的 i 都有 }c_i\in B\},\\
 D&=\{B\in\mathcal P^W(K):\text{所有充分大的 i 都有 }k_i\in B\},\\
 M&=\{B\in\mathcal P^W(\delta\times K):
             \text{所有充分大的 i 都有 }(c_i,k_i)\in B\}.
\end{aligned}
$$

这三张表都在 W 中。事实上任意 $q_j$ 把用到的原序列从第 j 位起同时左移一项，保持 W 作谓词，因而固定这三个定义的结果。各表的元素本来就在 W 中，故结果遗传最终稳定。各表是 W 中的超滤，因为对给定的 B，取 i 使 $q_i(B)=B$，以后所有项的成员真值都与第 i 项相同。更精确地，对每个 i 只要 $q_i(B)=B$，在相应超滤中的成员判定就可使用第 i 项。

三张表都在 W 中 $\delta$ 完备。对任一长度 $\eta<\delta$ 的表列，取 i 使整列被固定且 $\eta<c_i$，即可在第 i 项上同时判定全部成员。U 和 D 的无界性及均匀性来自两列共尾及两处正则。M 的两边投影为 U、D。

U 在 W 中正规，甚至 M 上任何取值小于第一坐标的函数均在 M 下几乎处处常值。取 i 固定该函数，在 $(c_i,k_i)$ 处的值小于 $c_i$，所以被 $q_i$ 固定，沿序列即得。D 在 W 中弱正规，更一般地有

$$
   \{(x,y):F(x,y)<y\}\in M\ \Longrightarrow\
      (\exists\lambda<K)\ \{(x,y):F(x,y)<\lambda\}\in M
\tag{4}
$$

对每个 W 函数 F 成立。取充分大的 i 固定 F，并在 $F(c_i,k_i)$ 和 $k_i$ 之间取 $q_i$ 固定的 $\lambda$，再逐项搬运。这里的弱正规指退缩函数在超滤下几乎处处有界。尚未从 (4) 推出 D 的 K 完备性或正规性。

D 含 W 的所有 club，集中在 W 的不可数正则基数上。事实上它还给出对每一正集的反射。对任意 $A\in D$，取充分大的 i，使 $q_i(A)=A$ 及 $k_i\in A$。若 $C\in W$ 是 $k_i$ 上的 club，则

$$
          k_i\in q_i(C)\cap q_i(A\cap k_i).
$$

左边的成员关系是因为 $q_i[C]$ 共尾于 $k_i$，右边的成员关系由 $q_i(k_i)=k_{i+1}$。按初等性，W 认为 $C\cap A\ne\varnothing$。所以

$$
  \{\xi<K:\xi\text{ 不可数正则且 }A\cap\xi
                          \text{ 在 }\xi\text{ 驻}\}\in D
\tag{5}
$$

在 W 内成立。这里沿 $q_i$ 比较的是 W 自身的驻性计算。没有把任意的外部 club 当作 W 内的参数。

## 四　从分歧对代入

在 87 第二节选取 123 的 $u,v$ 时，记回 $k=u(k)<v(k)$ 的原名。它在外部不可数正则，两图在 k 以下对一切序数相同。在 $V_d$ 上取 $q=(u\circ v)|V_d$。因 $u(k)=k$，两图均把 k 以下的序数映到 k 以下，所以 $q[k]\subseteq k$。在 $[k,K_a)$ 上两图处处相异，使 q 满足 (1)。于是得到

$$
       W\models \text{“}\delta\text{ 可测，}K_a\text{ 正则，且有 (4)、(5) 的超滤”},
              \qquad \delta<a<k<K_a .
$$

此处 $K_a$ 是外部算好的那个序数，没有断言 W 重新计算全部 a 完备超滤后会得出同一高度。外面 $\delta,K_a$ 都是可数共尾。83 的全部增映射及[85](85-exact-finite-support-and-all-range-intersections.zh-CN.md) 的精确值域计算在这同一座 W 上成立。各 $J_f$ 固定 U、D、M，因为已由每个 $q_i$ 固定。

本篇真正用到的是 (1) 和 k 的正则性。获得这样一张 q 可以使用 87 的入射图，亦可直接使用 123 所列的其他充分条件。没有把这些条件的存在性当成 ZF 定理。
