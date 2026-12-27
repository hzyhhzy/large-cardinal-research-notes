# 100　任意有限层局部见证同时存在，整列是否出现有精确判据

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用[99](99-product-ranks-over-sets-of-measures.zh-CN.md) 的样本空间和秩，保留[98](98-every-internal-limit-also-has-the-two-club-filters.zh-CN.md) 的末模型 $N=N_a$。下文出现的有限层样本空间在各模型内按各自的定义计算。

## 一　先在外部作有限递归

令 $s_0=(c,k)$，给定 $s_n=(c,k,H_0,\ldots,H_{n-1})$ 后，取最小正整数 $l_n$ 满足 $q_j(s_n)=s_n$ 对所有 $j\ge l_n$ 成立。令

$$
        H_n=\{Z\subseteq S_n(c,k):s_n\in q^{l_n}(Z)\},
               \qquad s_{n+1}=(c,k,H_0,\ldots,H_n).
\tag{1}
$$

这里 $H_0$ 是 98 第一节的 H。存在性逐步如下。

* $s_0$ 由 83 的序数稳定性最终固定。
* 由此前各 $H_i\in\mathscr G_i(c,k)$ 和 $q^{l_n}$ 移动 c、k，$s_n\in q^{l_n}(S_n(c,k))$。在该种子处求值给出 99 的良序商，所以 $H_n\in\mathscr G_n(c,k)$，且充分晚的所有尾图都固定 $H_n$。
* 因而 $l_{n+1}$ 存在，且 $l_n$ 不降。(1) 仍可把 $l_n$ 换成任意更大的有限数，因 $q^{j+1}=q_jq^j$。

于是将 $H_n$ 向前 j 层截短的投影恰是 $H_j$，$j\le n$。用共同的有限幂检验即可。每个 $H_n$ 都 c 完备，在 c 以下的第一坐标处有多值正规性，在 k 以下的第二坐标处有弱正规性。种子证明同 97。

## 二　末模型内的逐层表

对 $\xi<a$ 记

$$
     M_\xi^n=[[\xi,\xi+l_{n+1}),H_n],\qquad
     M_a^n=i_{0a}(H_n).
$$

所有这些都是 N 的实际元素。若要用同一段表示有限多个 $M_\xi^n$，可把段长改为任意共同的较大有限数，因为新增的末端跳位已经固定相应标签。因而投影关系、完备性与两类正规性按有限子集的初等性全部成立。对每个 $\xi\le a$ 写

$$
          s_\xi^n=(c_\xi,k_\xi,M_\xi^0,\ldots,M_\xi^{n-1}).
$$

若 $\xi$ 为非零极限，则对每个 $Z\in\mathcal P^N(S_n(c_\xi,k_\xi))$，

$$
 \boxed{\quad
      Z\in M_\xi^n
       \quad\Longleftrightarrow\quad
               s_\eta^n\in Z\text{ 对充分靠近 }\xi
                                  \text{ 的全部 }\eta<\xi\text{ 成立}.
 \quad}
\tag{2}
$$

证明完全按 98 第二节作，这里写明新标签。取 $m=l_{n+1}$。在 $\xi<a$ 时，把 $[\xi,\xi+m)$ 加入 Z 的有限表示，设此前下标有 r 项，以后有 t 项。若 Z 在这个并中的标签为 z，则 $M_\xi^n$ 的标签为 $q^r(H_n)$，因为 $q_m(H_n)=H_n$。于是 (1) 给出

$$
       Z\in M_\xi^n
          \iff z\in q^r(H_n)
          \iff q^r(s_n)\in q_r^m(z).
$$

取充分靠近 $\xi$ 的 $\eta$，在原有 r 项之后插入 $[\eta,\eta+m)$。Z 的新标签正是 $q_r^m(z)$，而 $s_\eta^n$ 的标签是 $q^r(s_n)$，因为它的每个分量均被 $q_m$ 固定。于是得 (2)。$\xi=a$ 时将末段加到 $a+m$ 层，方法同 97 式 (3)。

## 三　逐层精确求和

记 $s_\eta^{n+1}$ 的最后一个测度为 $M_\eta^n$。若 $Z\in N$ 是 $S_n(c_\xi,k_\xi)$ 的子集，$\xi$ 为非零极限，则在 N 内

$$
 \boxed{\quad
 Z\in M_\xi^n
 \ \Longleftrightarrow\
 \{(x,y,B_0,\ldots,B_n):Z\cap S_n(x,y)\in B_n\}
                                      \in M_\xi^{n+1} .
 \quad}
\tag{3}
$$

只看左侧的极限下标来核对此式，在 $\xi$ 本身是后继极限的情形可能不够。这里用共同有限标签直接检验。

在前一节的共同表示里，取 m 至少为 $l_{n+2}$。仍记 Z 的标签为 z。$M_\xi^{n+1}$ 的判定是在种子 $q^r(s_{n+1})$ 处使用 $q_r^m$。右边事件因此等价于

$$
                q_r^m(z)\cap S_n(q^r(c),q^r(k))\in q^r(H_n).
$$

再用同一幂的判定，得到

$$
                              q^r(s_n)\in q_r^{2m}(z).
$$

因为 $q_r^{2m}=q_{r+m}^m q_r^m$，且 $q_{r+m}$ 固定 $q^r(s_n)$，这就等价于 $q^r(s_n)\in q_r^m(z)$，正是左侧。对 $\xi=a$ 也可直接将外部的同一计算沿 $i_{0a}$ 搬运。事实上这一有限证明在 $\xi$ 为后继时仍然适用。

## 四　整列的精确门槛

在 N 内有序列 $(M_a^n:n<\omega)$，它就是 $i_{0a}((H_n:n<\omega))$。对任意 $\xi<a$，

$$
       \boxed{\quad
       (M_\xi^n:n<\omega)\in N
                     \quad\Longleftrightarrow\quad\sup_n l_n<\omega .
       \quad}
\tag{4}
$$

若有共同有限界 m，直接用 $[\xi,\xi+m)$ 和标签 $(H_n:n<\omega)$ 表示整列。反向若整列在 N 中，则其每一项的支持都包含在整列的同一个有限支持中，因为各自然数的支持为空。由 96 的最小表示公式，

$$
          \operatorname{supp}(M_\xi^n)
               =\{\xi+j:q_j(H_n)\ne q_{j+1}(H_n)\}.
$$

若这些集合的并有限，则所有序列 $q_j(H_n)$ 都从同一个有限位置起不再变化，故从那里起各自等于 $H_n$。把 c、k 也计入，即得 $l_n$ 共同有界。

若右侧成立，还能在末端 a 处同时得到无限列的联合超滤。取共同 m，在外部用 $q^m$ 和种子 $(c,k,(H_n:n<\omega))$，底集为具有全部合法有限前缀的样本，沿 $i_{0a}$ 搬运。它逐层投影为 $M_a^n$。对 N 内的任一事件，97 的末段计算给出它的判定恰为该事件在 $(c_\xi,k_\xi,(M_\xi^n)_n)$ 上最终成立。

本篇没有确定 $l_n$ 是否总能有界。若它们无界，(4) 排除的是这些精确局部表组成的样本，并没有由此排除每一种与全部有限投影相容的抽象超滤。
