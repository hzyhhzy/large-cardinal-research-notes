# 127　同一对作用沿整条超幂链交换，且在直极限中的相等部分恰是一层

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [126](126-the-successor-of-each-club-cut-is-an-exact-ultrapower.md) 的 $C,\bar R_a,\bar{\mathcal A}_a,r_a,l_{ab},U_a^0$。以下只把图看成外部的初等图，下一篇再将这种作用放到空表模型内。

## 一　外面的一对图

在 $W$ 中为每个 $a\in C$ 指定

$$
                       e_a:X\twoheadrightarrow\bar R_a .
$$

这些满射可同时取成一张表。对每个 $a$，按 [30 第一节](30-hereditary-small-model.md) 找到首次出现满射的序数标签，合并该标签处所有合格满射的求值。无效输入可填空集。表本身在 $W$ 内，类似还保留 32 的 $\Pi$。

给定 $W$ 中任意闭无界集 $B\subseteq K$。在 [123](123-a-common-divergent-pair-and-two-missing-full-actions.md) 中同时固定

$$
   B,\quad C,\quad\langle e_a:a\in C\rangle,\quad\Pi,\quad
   R,\quad\text{126 的全部结构、转移图、测度及参数表}.
$$

可固定 $W$ 中任意附加的有限个参数。得到的 $u,v$ 在 $X$ 上相同，且

$$
          k=u(k)<v(k)=\ell<K,\qquad
          \{\beta<K:u(\beta)=v(\beta)\}=k .                            \tag{1}
$$

同 124，$k\in B$ 并且是 $C$ 的极限点，$\ell\in B$ 也为 $C$ 的极限点。任给 $\xi<d$ 可使共同临界点大于 $\xi$，同时高于 $\tau$。还可要求第一个分歧点 $k$ 超过 $K$ 以下的任意给定界。

进一步可使

$$
         (\exists k'<K)(\forall\beta\in[k',K))\quad
                           u(\beta)>\beta,\quad v(\beta)>\beta.         \tag{2}
$$

对最初的一对图，按 123 第二节另取一对 $w_0,w_1$，具有相同标记，额外固定 $k,\ell$，且从 $k'>\ell$ 起处处分歧。令 $w=w_0\circ w_1$。则 $w(\beta)\ge\max\{w_0(\beta),w_1(\beta)\}$，故 $w$ 在该尾段逐点移动。把两张旧图同时后复合 $w$ 即可，不改变 (1) 的 $k,\ell$。对有 (2) 的任一图，$W$ 内均无 $K$ 上函数最终界住它，因为按 123 第二节的可数迭代会产生尾段上的不动点。

## 二　整条链上的实际方块

对 $q=u,v$，有 $q(C)=C$。取

$$
             q_a=q\restriction\bar R_a:
                     \bar R_a\prec\bar R_{q(a)}\qquad(a\in C).
$$

这是在实际传递集合上的限制。因 $q(\bar R_a)=\bar R_{q(a)}$，初等性由集合满足关系得到。记 $t=u\restriction V_d=v\restriction V_d$，则

$$
 \begin{aligned}
         q_a(e_a(x))&=e_{q(a)}(t^+(x)) &&(x\in X),\\
         q_b l_{ab}&=l_{q(a),q(b)}q_a  &&(a<b\text{ 在 }C),\\
         Y\in U_a^0&\iff q_a(Y)\in U_{q(a)}^0
                             &&(Y\in\mathcal P(a)^{\bar R_a}).
 \end{aligned}                                                         \tag{3}
$$

第一行也证明单张 $q_a\in H$。因为 $e_a,e_{q(a)}\in H$，$t\in X$。每张图保持 $\bar{\mathcal A}$ 的结构和每个下标，也保持从 126 的原参数得到的各层常元。限制到任意下标 $J$ 后仍满足转移方块。若 $b$ 是 $a$ 的相邻后继，$q(b)$ 也是 $q(a)$ 的相邻后继，而且

$$
                 q_b\big(l_{ab}(f)(a)\big)
                    =l_{q(a),q(b)}(q_a(f))(q(a)).
$$

故整套作用与每次超幂代表的求值相容。

## 三　直极限的相等部分

记 $M_*=\bigcup_{a\in C}M_a$，$\bar R_*$ 为其传递坍缩，$l_{a*}:\bar R_a\prec\bar R_*$ 为直极限图。两张外图都保持整个 $M_*$，在 $\bar R_*$ 上诱导 $u_*,v_*$，有 $q_*l_{a*}=l_{q(a),*}q_a$。

对于 $y\in\bar R_*$，令

$$
                   b(y)=\min\{a\in C:y\in\operatorname{ran}(l_{a*})\}.
$$

在任何更高的单层内，也相应用到该层为止的全部转移定义最早出现层，允许到本层的恒等图。这一定义在各层向上搬运时不变。因为各值域递增，转移图单射，且三角形交换。若 $y=l_{a*}(z)$，那么在 $\bar R_a$ 计算出的 $z$ 的最早层就是 $b(y)$。这里所说的计算是使用外加的表，并不要求它是 $\bar R_a$ 的元素。

既然两张图保持整表，必有

$$
                        b(q_*(y))=q(b(y)).                            \tag{4}
$$

若 $u_*(y)=v_*(y)$，则 $b(y)<k$。反向，给定 $a\in C\cap k$，由 (1) 和 (3) 第一行有 $u_a=v_a$。由 $k$ 为极限切点，

$$
 \boxed{\quad
         \{y\in\bar R_*:u_*(y)=v_*(y)\}
                          =\operatorname{ran}(l_{k*}).\quad}            \tag{5}
$$

特别 $u_k:\bar R_k\prec\bar R_k$ 是一张实际自图，且

$$
                                v_k=l_{k\ell}u_k .                      \tag{6}
$$

把 (5) 用在 $l_{k*}$ 的每个值上，再消去 $l_{\ell *}$ 即得。对任何 $J\subseteq\tau$，在第 $J$ 座模型上的相等部分也恰为从第 $k$ 层该模型得到的值域，因为 $l_{k*}$ 保持模型常元并反映成员关系。

## 四　迭代越过每个有界段

令

$$
      s_0=k,\qquad p_i=u(s_i),\quad q_i=v(s_i),\qquad
                           s_{i+1}=\max(p_i,q_i).
$$

这里 $p_i,q_i$ 仅表示序数值。由 (1)，$s_i$ 严格递增，并且所有 $s_i,p_i,q_i$ 都在 $B$ 中且是 $C$ 的极限点。它们在 $K$ 中共尾。否则上确界在 $K$ 以下，由可数连续性是两图的共同固定点，违反 (1)。因此 (2) 可改为要求两张图从某一个 $s_m$ 起均逐点移动。

这条真无穷列不属于 $W$。然而它的每个有限段都能用一个 $t\in X$、一个自然数 $m$ 和有限个序数 $(k,p_i,q_i)$ 在 $W$ 中核验。确实，已知 $s=s_i,\ p=u(s)$，则对 $\beta\le s$

$$
                   u(\beta)=\pi_p(t^+(x))
                        \quad\text{只要 }\pi_s(x)=\beta.               \tag{7}
$$

这里把 $\beta$ 作为 $s$ 的子集，连 $\beta=s$ 也包括。任取一个 $x$ 即可，输出与选择无关。另一张图同理。故可先恢复全部涉及的序数值，再由 (3) 第一行恢复所有涉及的模型图。公式 (4) 也能在每张单层图上按相应的最早层等式核验。下一篇利用这个有界读取法在 $W$ 内取得真实的无穷列，届时其上确界会是 $K$ 以下的一个极限切点。
