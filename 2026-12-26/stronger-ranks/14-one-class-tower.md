# 14　以一座真类塔同时处理所有低处自图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [13](13-unbounded-jumps-to-samples.md) 的高度 $\Theta$、族 $K$、临界点 $a$ 及首个幂集上的等式。以下先取

$$
                 d\in S\cap\operatorname{Lim}(S),\qquad j(a)=d,\quad j\in K .
$$

只取一次 $j$。文末另说明有共同外测度时如何令模型高度直接等于 $\Theta$。

## 一　基础塔与自图的共同延伸

在传递模型 $V_d$ 上考虑两个类谓词。第一个对每个 $a+\omega<\nu<d$ 给出

$$
       U_\nu=\{D\subseteq\mathcal P(V_\nu):j[V_\nu]\in j(D)\}.
$$

第二个给所有 $t:V_a\prec V_a$ 同时指定

$$
                              r_t=j(t):V_d\prec V_d .
$$

第一个谓词编码为 $(\nu,D)$ 的关系，第二个为 $(t,x,r_t(x))$ 的关系。两者均为 $V_d$ 上的类，均由外部的集合给出。由于 $d$ 封闭，$V_d$ 对这两个谓词以及 $S\cap d$ 满足带谓词的分离与替换。这里使用的是一个带有限多个谓词的传递模型，没有要求该模型包含其全体子类构成的集合。

每个 $U_\nu$ 都细且满足任意关系的多值正规性。它们按取交投影相容，因为

$$
      j[V_\mu]\cap V_{j(\nu)}=j[V_\nu]\qquad(\nu<\mu<d).
$$

临界点 $a$ 以下任一给定长度的序列版多值正规性也成立，证明同 13 第三节。每个 $r_t$ 都延伸 $t$。此外
$r_{s\circ t}=r_s\circ r_t$，若使用应用运算，则 $r_{s\cdot t}=r_s\cdot r_t$。这些是沿 $j$ 搬运的等式。

## 二　从同一塔取出染色和间隙所需的测度

固定 $\nu$ 及 $t$，令 $\gamma=r_t(\nu)$，$Y=r_t[V_\nu]$。在这个带谓词的模型内定义

$$
 D\in W_\nu(t)
 \quad\Longleftrightarrow\quad
 \{M\subseteq V_\gamma:M\cap Y\in r_t(D)\}\in U_\gamma ,
 \qquad D\subseteq\mathcal P(V_\nu).
$$

右边只读 $r_t$ 和基础塔，$Y$ 是一项集合长度的逐点像。事实上令 $J_t=j\circ r_t$，就有

$$
 D\in W_\nu(t)\quad\Longleftrightarrow\quad
                           J_t[V_\nu]\in J_t(D).
$$

因为 $j[V_\gamma]\cap j(Y)=j[Y]=J_t[V_\nu]$。特别地，各 $W_\nu(t)$ 自动按取交投影相容，且每个 $t$ 都使用同一座基础塔。

对每个 $A\subseteq V_a$，由 13 第一节有单个 $\kappa<a$，使对每个 $\kappa<\alpha<a$ 存在相应的 $t$，保持 $A$ 且首跳超过 $\alpha$。这一张 $t$ 随后对所有目标 $\nu$ 同时有效。由 13 第三节，$W_\nu(t)$ 满足[任意秩取样](../principles/04-arbitrary-ranks.md)的全部测试，亦有每个长度小于 $\kappa$ 的序列版多值正规性。因 $S\cap d$ 在 $d$ 无界，13 第二、四节还给出真类

$$
                                 \{a\}\cup(S\cap d)
$$

上全部有限递增元组的分布一致性。比较两个有限元组时只须在二者之上的任意一层塔中计算。序型是模型中任意非零极限序数的切点列以及其上确界处的闭无界集检验也随之成立。

若另有 [05](05-coherent-family.md) 的固定点测度条件，则可同时要求这些 $t$ 满足 $F_t\in U_K$，故 $r_t(a)=a$ 且 $J_t(a)=d$。测度条件在这最后一句之前均未使用。

## 三　有共同外测度时的整个模型

若 [10](10-outer-measure.md) 在 $\Theta$ 成立，设其外图为 $p$。仍由第一次响应取 $K,a,S$。在 $p(K)$ 中取 $g(a)=\Theta$。因为 $p(S)\cap\Theta=S$，有 $\Theta\in p(S)\cap\operatorname{Lim}(p(S))$。以上证明对

$$
                    (p(K),g,\Theta)\quad\text{替代}\quad(K,j,d)
$$

完全适用。因此可直接在 $V_\Theta$ 给出那两个类谓词，并保留原来的全部切点 $S$。每个 $X\subseteq V_a$ 有

$$
                     g(X)=\bigcup_{i\in K}i(X).
$$

取任意 $i$，在上层用 $p(i)<g$ 时的截断公式以及 $p$ 逐点固定 $V_\Theta$ 即得。特别地所有 $r_t$ 已由低处的族唯一确定。这里只选一张 $g$，没有在 $S$ 上选代表。

在 [07](07-stationary-equations.md) 下，第一、二节可在无界多个 $d$ 上实行。在 10 下，第三节更给出原模型的类谓词扩张。若只给 13 的无界跳点，尚不能从任意有限段的相容性推出整座真类塔。以上推导是相对于这些假设的模型下界，未建立反向推导或相容性。
