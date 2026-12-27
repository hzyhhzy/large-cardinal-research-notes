# 48　同一张真图的每个有界邻域中都可达到共尾高的像

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[47](47-application-retains-the-whole-first-jump.zh-CN.md) 取了一个会随图自然变动的输入段。其实可以一次把所有输入段都登记。这样同一张 z 适用于任意给定的 $\alpha<d$，包括超过其临界序列上确界的输入段。

## 一　结论

沿用 47 全部记号和资格要求。对于每个稳定秩列 v，可选定**一张**实现它的强候选 z，使

$$
   \boxed{\displaystyle
     \forall\alpha<d\qquad
     \sup\{z'(\lambda_d): z'\text{ 为合格真图},\
        v(z')=v,\ z'|V_\alpha=z|V_\alpha\}=K_d .}
\tag{1}
$$

其中“合格”如 47 第一节，包括首跳 b、全部指定谓词读数、以及带指定支撑的一整批高层响应。若把 $z'(\lambda_d)$ 换成 $\rho_d(z'(k(U)))$，式 (1) 仍成立。

## 二　证明

在 b 以下采用 47 的强、弱候选 $\mathcal N,\mathcal N'$。对**所有** $\alpha<b$ 作记录

$$
               a_\alpha(\ell)=(\alpha,\ell(\beta),v(\ell),\ell|V_\alpha).
$$

它属于 $V_b$，因为 $\ell(\alpha)<b$。按 47 第四节的方式，以 $\mathcal N'$ 在该记录下的全体 $u(\lambda_b)$ 是否共尾以及第一个严格上界下标定义一张 $f:V_b\to\omega$。记录本身含 $\alpha$，故该表一次处理所有输入段。

要求强候选 $\ell$ 捕获 f。对 47 第二节的 $t=\ell\cdot h$ 及 $m=t\cdot\ell$，有

$$
          t(a_\alpha(\ell))=a_{t(\alpha)}(m),\qquad
          f(a_\alpha(\ell))=f(a_{t(\alpha)}(m)).
$$

因为 $m\in\mathcal N'$，只要左边对某一个 $\alpha$ 非零，右边的同一个自然数就会对全部 h 给出 $m(\lambda_b)$ 的统一严格上界。与 47 的式 (3) 矛盾。因此

$$
                    \forall\alpha<b\quad f(a_\alpha(\ell))=0 .
$$

这里无需要求 $t(\alpha)=\alpha$。比较的是两个不同记录上的同一个自然数，秩上界的实际序数从未沿 t 搬运。

用满足最后全称断言的强候选定义 $T_g^*$，同时捕获这张表和 f，再按 44 的删除过程保留稳定集。沿 r 在 b 处求值，输入段的范围就从全部 $\alpha<b$ 变成了全部 $\alpha<d$，得到 (1)。

## 三　一个直接读法

固定 z，给定任何 $I\in V_d$ 以及任一由 I 编号、取值于 $V_d$ 的地面族。d 封闭，所有这些值在同一个有界秩段中，因此可要求 $z'$ 在整族的每个输入上与 z 相同，同时令 $z'(\lambda_d)$ 超过指定界。

此外，若预先给 $\eta<K_d$，以 $z|V_\alpha$ 为节点、由满足 $z'(\lambda_d)>\eta$ 的地面图实现的所有限制组成一棵树，则 $z|V_d$ 是其中的地面分支。即便 $\eta>z(\lambda_d)$ 也成立。这里没有从每个有界段有高实现推出同一张高实现同时保留整条分支。整张 $z|V_d$ 的秩不再低于 d，因此不能作为本篇的有界记录处理。
