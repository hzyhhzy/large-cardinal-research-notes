# 100　整个商的外延性，恰好等价于真实生成集的初等性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [96](96-well-founded-extender-from-cover.md) 的框架下，全部项的关系良基。能否得到真正的传递 ZF 模型，只余一个可以分开检验的问题。本篇证明它恰好等价于某个单一的真实生成集初等，因而也可作为一项新的加强。

## 一　四种等价说法

设 $\mathsf{PredCover}(L,U)$，固定给出覆盖的 $E$。令 $\mathcal Q_E$ 为 96 的全部项按等价关系取商所得的结构，不预先作坍缩。对 $t\in\mathcal T_E$，置 $a=\operatorname{crit}(t)$，令

$$
       H(t)=\{t(f)(x):f:V_a\to V_a,\ x\in M_a\}\subseteq V_L .
$$

这里 $M_a=V_{a+\theta}$，$\theta=\omega\cdot2$。这个生成集用到 $M_a$ 的**每个**元素作种子，比 95 中的单种子生成集大得多。

下列条件等价。

1. $\mathcal Q_E$ 外延。
2. 对某个 $t\in\mathcal T_E$，$H(t)\prec V_L$。
3. 对每个 $t\in\mathcal T_E$，$H(t)\prec V_L$。
4. 全部项对 $V_L$ 上任意预先指定的有限元谓词满足完整超积真值定理，按 97 式 (2) 解释这些谓词。

## 二　从外延性得到生成集初等

$\mathcal Q_E$ 外延等价于下列带 $E$ 的第一类断言

$$
    \forall u,v\quad
      \Big(\forall w\ [w\mathrel\epsilon u\iff w\mathrel\epsilon v]\Big)
                         \Longrightarrow u\sim v ,
$$

变量只取项。用 90 第一节，沿每张 $t^*$ 双向搬运，再用 96 的实际求值，可知它等价于 $H(t)$ 上的成员关系外延。

现在假定该生成集外延。对参数 $t(f_i)(x_i)$ 及任一固定公式 $\varphi$，若

$$
            V_L\models \exists y\
                     \varphi(y,t(f_1)(x_1),\ldots,t(f_k)(x_k)),
$$

在 $V_a$ 上定义一张函数 $g$，对每个编码元组 $\vec u$ 返回公式
$\varphi(y,f_1(u_1),\ldots,f_k(u_k))$ 的**所有最低秩见证**组成的集合，若无见证或输入无效就填空。各值都在 $V_a$，函数的图是 $V_a$ 的子集。此处只对给定的固定公式相对化。初等搬运得

$$
                   t(g)(\vec x)\in H(t)
$$

恰为目标侧的所有最低秩见证组成的集合。它非空，且空集也在 $H(t)$。若无元素属于 $H(t)$，这两个不同的集在 $H(t)$ 上就有完全相同的成员，违反外延性。故有一个见证在 $H(t)$ 内。由初等子结构的见证判据得到 $H(t)\prec V_L$。

反向初等性显然蕴含外延性。这就给出前三项等价，且表明只要有一张合格图通过，其余全部自动通过。

## 三　任意谓词的真值定理

对存在量词的归纳步，假设一组参数项 $[f_i,x_i]$ 在 $D_{\vec x}$ 几乎处处有见证，允许任意给定谓词。仍取按编码元组返回全部最低秩见证的 $g:V_L\to V_L$。则 $[g,\vec x]$ 与空集的常值项不同。由外延性和空常值项确无前驱，存在某个 $[h,y]$ 满足

$$
                       [h,y]\mathrel\epsilon[g,\vec x].
$$

于是 $D_{(y,\vec x)}$ 几乎处处，$h$ 的值属于这个见证集合，故确实是见证。反向用投影，剩下的归纳步见 97。第四项反过来给出外延公理。

这里还有一个完全不涉及公式的等价检验。对任意 $g:V_L\to V_L$ 和 $x\in M_L$，若

$$
                  \{u:g(u)\ne\varnothing\}\in D_x ,
$$

则存在 $h:V_L\to V_L$、$y\in M_L$ 使得

$$
                  \{(u,v):h(v)\in g(u)\}\in D_{(x,y)} .
                                                               \tag{1}
$$

这是上面用到的非空项有前驱。单设 (1) 也足够证明同一真值定理。它允许增加一个种子，未要求给原集合族选取逐项代表。

## 四　一项附加原则和相对上界

写 $\mathsf{ExtCover}(L,U,E)$ 表示给定表的 $\mathsf{PredCover}$ 加上第一节等价条件中的任一条。若对 [93](93-interleaving-outer-maps-and-covers.md) 的 $T_1(d,D,p)$ 另有

$$
            \{p(f)(x):f:V_d\to V_d,\ x\in M_d\}\prec V_{p(d)},
                                                               \tag{2}
$$

则

$$
                     \mathsf{ExtCover}(d,D,E^p).
$$

事实上 93 第二节先给出覆盖，源端的项关系按 $E^p$ 求值就是 (2) 的成员关系，因而外延。此结论已在 $V_{p(d)}$ 内，再由 $V_d\prec V_{p(d)}$ 得 $V_d$ 内有无界多个 $\mathsf{ExtCover}$ 高度。

这项上界仍需 (2)。没有从普通 $10^+$ 自动得到 (2)，也未从 96 的良基性直接推出外延性。下篇说明若通过这一额外检验，会得到怎样的共同目标与实际图。
