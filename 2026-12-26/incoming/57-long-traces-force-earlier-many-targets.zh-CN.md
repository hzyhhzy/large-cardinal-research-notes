# 57　保留一项更长的种子记录，就能把任意给定极限长度的目标列反射到更低临界点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [54](54-one-more-seed-coordinate.zh-CN.md) 与 [55](55-a-nonreal-normal-limit-with-all-local-tests.zh-CN.md) 的游戏和固定背景高度 $\Lambda$。这里讨论的向外图允许有**任意**序数目标，不要求图延伸到 $\Lambda$。因此本篇的结论也允许一张向外图只有首个幂集那么长。

## 一　记录和目标

对封闭 $a<\Lambda$，称下式为目标 L 处的一张图。

$$
     p:V_{a+1}\prec V_{L+1},\qquad
     \operatorname{crit}(p)=a,\qquad p(a)=L .
$$

L 封闭。对 $\delta<a$ 递归置

$$
 \begin{split}
  t_\delta^p&=\langle W_\gamma^p:\gamma<\delta\rangle,\\
  W_\delta^p&=\{Y\subseteq V_a:(a,t_\delta^p)\in p(Y)\}.
 \end{split}
$$

每张 $W_\delta^p$ 是 $V_a$ 上的超滤。全部记录的秩小于 $a+\omega$，所以取任一给定的 $\delta<a$ 时，右端的种子确实属于 $V_L$。从 $W_0^p$ 即可求

$$
                   U_p=\{X\subseteq a:a\in p(X)\}.
$$

只须让 Y 在形如 $(x,\varnothing)$ 的输入处检验 $x\in X$。

设 $\alpha<a$，$\nu<a$ 为非零极限序数。记 $B(a,\alpha,\nu)$ 为存在一个共同记录 $t_{\alpha+1}$，使得

* 有序型至少为 $\nu$ 的不同目标 L，每个目标处有一张图拥有该记录。
* 由该记录确定的 $U_p$ 满足

$$
       (\forall X\in U_p)(\forall\xi<a)\quad P(a,\xi;X).
\tag{1}
$$

第一条是关于序数目标集的断言，不要求选择一列图。无限目标的情形就是 $\nu=\omega$。若需要，可在 B 中再要求 [56 第四节](56-decreasing-real-supports-and-regular-gaps.zh-CN.md) 的 $R(a)$，下文保持这一项。

**定理。** 若 $B(d,\alpha+1,\nu)$ 由共同记录 t 和测度 E 给出，则

$$
             \boxed{\quad
     \{a<d:a>\max(\alpha,\nu),\ B(a,\alpha,\nu)\}\in E .
                    \quad}
\tag{2}
$$

而且可在右侧 B 的第一条中只使用目标 $L<d$。

在无界首跳族的第一条方程下，取 $\Lambda$ 为充分晚的首跳，$\beta$ 为共同临界点。则对任意非零极限 $\nu<\beta$，

$$
              m_\nu(\alpha)=\min\{a>\max(\alpha,\nu): B(a,\alpha,\nu)\}
                \quad(\alpha<\beta)
$$

存在，严格递增，且每项均小于 $\beta$。

## 二　实际目标数由下一项记录保护

在 d 处以 $H\subseteq V_d$ 记录以下真值。对 $a<d$ 封闭、$a>\max(\alpha,\nu)$、$\delta<\nu$，

$$
    H(a,u,\delta)\iff
 \text{有序型大于 }\delta\text{ 的目标 }L<d
          \text{ 可以在 a 处实现 }t_{\alpha+1}=u .
$$

其余位置填否。这里只计算向外图和记录，不检验 (1)。图的秩余量、实际的 $V_{a+1}$ 与 $V_{L+1}$、满足关系及有界记录都在 $V_d$ 中，所以沿任何一张 d 处的图 p 搬运后，$p(H)(d,u,\delta)$ 正确计算有多少目标小于 $p(d)$。参数 $\alpha,\nu,\delta$ 均被 p 固定。

取第一节中同记录 $t_{\alpha+2}=t$ 的全部图。记 $u=t|(\alpha+1)$。对任意给定的 $\delta<\nu$，其中有一张图 p，其目标以下已有序型大于 $\delta$ 的同记录目标。这里恰用 $\nu$ 为极限。因此 $p(H)(d,u,\delta)$ 为真。把最后的参数绑定在谓词内，作

$$
       Y_\delta=\{(a,v)\in V_d:H(a,v,\delta)\}.
$$

于是 $Y_\delta\in W_{\alpha+1}^p$。记录相同说明对**每一张**同记录图 q 都有 $q(H)(d,u,\delta)$。对所有 $\delta<\nu$ 成立，故得

$$
 \operatorname{otp}\{L<q(d):\text{在 d 处有图实现 }t_{\alpha+1}=u\}
                              \ \ge\nu .
\tag{3}
$$

特别地，取同记录图中目标最小的一张 q 也成立。先前那些目标只须实现短一项的记录。

## 三　游戏的全称条件同样能反射

记 $Q(a,X,\xi)$ 为 55 的低处失败表，即 $P(a,\xi;X)$ 的否定。由 [55 第二节](55-a-nonreal-normal-limit-with-all-local-tests.zh-CN.md)，对满足 (1) 的 E，

$$
      \{a<d:\forall\xi<a\ \neg Q(a,X\cap a,\xi)\}\in E
                    \qquad(X\in E).
\tag{4}
$$

该节证明不使用 d 的最小性。取第二节的任一张 q，因为 $q(X)\cap d=X$，式 (4) 蕴涵

$$
          (\forall X\in E)(\forall\xi<d)\quad
                         \neg q(Q)(d,X,\xi).
\tag{5}
$$

这没有把 $q(Q)$ 当作重新计算过的高游戏。

反设 (2) 中只准 $L<d$ 的版本失败，记反例集合为 $C\in E$，去除非封闭点及不超过 $\max(\alpha,\nu)$ 的点。于是下列断言在 $V_{d+1}$ 成立。每个 $a\in C$ 和每个记录 v，只要 $H(a,v,\delta)$ 对所有 $\delta<\nu$ 成立，就有 $X$ 属于 v 确定的正规测度及 $\xi<a$ 使 $Q(a,X,\xi)$。若另加 R，则加上 $R(a)$ 这个前件即可。

沿 q 搬运，在 $d\in q(C)$ 及 $v=u$ 处用 (3)，和 (5) 冲突。附加的 $R(d)$ 在 $V_{q(d)}$ 内正确计算，故也不改变结论。对非封闭点的移除只用 q 及 d 封闭。

## 四　在首跳族中的应用

取共同临界点 $\beta$。任一早于 $\Lambda$ 的原图限制到 $V_\Lambda$ 后即可给出 (1)。任意两张不同首跳的原图 i、k，若 $i(\beta)<k(\beta)$，则

$$
                 i(Y)=k(Y)\cap V_{i(\beta)}
                                  \qquad(Y\subseteq V_\beta).
$$

这是首个幂集方程的直接截段形式。所有记录的秩都低于每个首跳，故按 $\delta$ 归纳，得到所有 $t_{\delta+1}$ 在所有原图上相同。即使 $\Lambda$ 以下只有很少几个原跳也无碍，因为第一节允许目标超过 $\Lambda$。

因此 $B(\beta,\alpha,\nu)$ 对所有 $\alpha,\nu$ 成立。$B(a,\alpha',\nu)$ 自动蕴涵短记录的要求。沿 (2) 得 $m_\nu(\alpha)<m_\nu(\alpha+1)$，再用单调性就有全部严格比较。$\alpha+1<\beta$ 因而 $m_\nu(\alpha)<\beta$。

另由 E 的正规性，对任一固定 $\nu$，若 d 处每个长度都有这样的记录且共同用 E，则 E 几乎所有 a 处对全部 $\alpha<a$ 均有 $B(a,\alpha,\nu)$，甚至可将 $\nu$ 一同对角化。此处的低处测度及记录可随长度变化。未得到一整列相容记录，也没有要求那些记录能由一张共同的图实现。这是将定理再用于此类低处 a 时留下的具体问题。
