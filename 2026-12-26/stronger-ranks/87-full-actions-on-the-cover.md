# 87　全部低图在同一系统上作用，并延长到两段 $\omega$ 余量

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[86](86-cover-by-maps-with-the-same-image-measure.md) 的公理有两类作用。第一类来自同一环境中的真实自图，沿塔的实际包含总按限制相容。第二类从一次选定的起点搬运，沿全部初等转移相容。二者在第一幂集及以下相同。

## 一　直接极限中的图

设 $\mathsf{Cover}(L,U)$，沿用 $\mathcal T,\theta=\omega\cdot2,t<s,r_{ts},a,b$。令

$$
       I_t=\{i:V_a\prec V_a:F_i\in U_t\},
          \qquad I=\{z:V_L\prec V_L:F_z\in U\}.
$$

这是含恒等图的复合幺半群。对应用暂只用值仍在相应集合内的情形。

由 $r_{ts}(U_t)=U_s,\ t(U_t)=U$，有

$$
                  r_{ts}[I_t]\subseteq I_s,\qquad t[I_t]\subseteq I .
$$

任一 $z\in I$ 都是某个 $t(i)$，因为 (2) 的覆盖可容纳单项 $z$，且 $i\in I_t$ 由初等性拉回。两张这样的表示在任一共同上界处相合。故 $I$ 恰为这些转移下的直极限，普通复合和应用等式从每个阶段搬运。

给定 $t\in\mathcal T$ 及 $i\in I_t$，置 $z=t(i)$。$z(a)=a$，且对 $s>t$ 有 $z(b)=b$，见 86 式 (5)。并有

$$
                  z\restriction V_a=i,\qquad
                  z\restriction V_b=r_{ts}(i)
$$

因为 $s(r_{ts}(i))=t(i)$，$s$ 在 $V_b$ 上逐点恒等。于是

$$
                   R^t(i)=t(i)\restriction V_{a+\theta}
                               : V_{a+\theta}\prec V_{a+\theta}
                                                               \tag{1}
$$

有意义。它固定 $a$，且

$$
          R^s(r_{ts}(i))\restriction V_{a+\theta}=R^t(i).
                                                               \tag{2}
$$

这是对整个两段余量的实际包含相容。

在 $V_{a+1}$ 上，作用必为 $i^+$。因此每个 $i\in I_t$ 的 $i^+$ 都初等，并有

$$
                  r_{ts}\,i^+=(r_{ts}(i))^+\, r_{ts}
                                      \quad\text{在 }V_{a+1}\text{ 上}.
                                                               \tag{3}
$$

因为逐截段取像后取并的运算由 $i$ 的图定义，故 $r_{ts}(i^+)=(r_{ts}(i))^+$。同样 $t\,i^+=z^+\,t$ 在 $V_{a+1}$ 上成立。没有把 $r_{ts}$ 的图当作被 $z$ 固定的集合。

## 二　选一次起点，搬运整套作用

固定**一张** $t\in\mathcal T$。对所有 $n<\omega$ 定义表

$$
              R^t_n(i)=t(i)\restriction V_{a+\omega+n},
                                      \qquad i\in I_t .
$$

每一张表都在 $V_{a+\theta}$，虽然把整列合成一项未必仍在该段内。对 $s>t$ 及顶端分别定义

$$
       R^{t,s}(u)=\bigcup_{n<\omega}r_{ts}(R^t_n)(u)
                             \quad (u\in I_s),\qquad
       R^{t,\infty}(z)=\bigcup_{n<\omega}t(R^t_n)(z)
                             \quad (z\in I).
                                                               \tag{4}
$$

每个阶段的定义域是该层的**全体**许可低图，未限于由起点逐点送来的那一部分。对同一 $u$ 或 $z$ 的各个有限余量相容，各自对相应秩段初等，固定该层高度并延伸所给低图。这都由起点的表逐式搬运。由 [85 第二节](85-factorizations-at-every-proper-cut.md) 的有界参数真值集证明可知，(4) 在整个 $V_{b+\theta}$ 或 $V_{L+\theta}$ 上初等。

这些作用保持普通复合。对任意许可的 $i,j,i\cdot j\in I_t$，还可在起点用

$$
                        R^t_{n+6}(i)(R^t_n(j))=R^t_n(i\cdot j).
                                                               \tag{5}
$$

因为 $t$ 保持应用，且 $t(i)$ 固定 $a+\omega+n$，所以其作用于 $t(j)$ 的这个截段，恰为 $t(i\cdot j)$ 的对应截段。六层余量足以容纳函数图。对 (5) 作初等搬运，再取所有 $n$ 的并，得到顶端

$$
             R^{t,\infty}(z\cdot w)
                        =R^{t,\infty}(z)\cdot R^{t,\infty}(w)
                                 \quad(z,w,z\cdot w\in I).
                                                               \tag{6}
$$

各中间层也一样。这是对实际秩段上应用的等式。

若 $t\le s<v$，约定 $R^{t,t}=R^t$。从表的三角形相容性，逐个参数得

$$
       r_{sv}\,R^{t,s}(u)=R^{t,v}(r_{sv}(u))\,r_{sv},\qquad
              s\,R^{t,s}(u)=R^{t,\infty}(s(u))\,s .
                                                               \tag{7}
$$

作用的定义域已是整个相应的高秩段，因为任一个参数在某个有限余量内。特别，从原先起点的一张 $i\in I_t$ 出发，在任意后续层 $s>t$ 除 (7) 外还有

$$
        R^{t,s}(r_{ts}(i))\restriction V_{a+\theta}=R^t(i).
$$

这是因为 $V_{a+\theta}\subset V_b$，在 $V_b$ 上已经规定该作用等于 $r_{ts}(i)=t(i)\restriction V_b$。此处只把起点作为较早一层。

## 三　一个选择同时延长每个输入的响应

给定 $P(L,U)$ 的任何 07 响应 $K$，每张图及其所有有限复合、应用项都在 $I$ 中，因为每项固定跳点集的一段尾巴。因此用 (4) 的同一个 $R^{t,\infty}$ 得

$$
                  \widehat K=\{R^{t,\infty}(z):z\in K\}.
$$

它作用在 $V_{L+\omega\cdot2}$，固定 $L$，对给定的 $A\subseteq V_L$ 整体固定 $A$。它有原来的共同临界点与首跳集，首跳集属于 $U$。第一式在规定的低段上相同，第二式由 (6) 在整个 $V_{L+\omega\cdot2}$ 上成立。各较低层同样适用。此处首跳集在 $L$ 中共尾，并非在 $L+\omega\cdot2$ 中共尾。

这个延长规则先于输入和响应取定。在各个 $s\ge t$ 层，对整个族 $K_s$ 沿 $r_{sv}$ 送到的族 $K_v=r_{sv}(K_s)$，低图的逐点像和全族首跳支撑同由 (4)、(7) 与 86 式 (4) 运输。新层可能增加不在前层逐点像内的成员，但整张作用规则对它们也有定义。

## 四　兼容性的界限

(2) 中，每个下标都用自己的环境图取限制。(7) 中，所有下标共同使用同一张起点表的像。两者在各层第一幂集上相同，故那里对**全部**比较箭头同时满足包含与转移相容。在更高层对任一给定的起点及其所有后继也可如第二节同时得到两种相容性。尚未证明对任意中间层 $s>t$ 都有 $R^{t,s}=R^s$，因而未声称全系统在第二幂集及以上也能同时实现这两种相容性。
