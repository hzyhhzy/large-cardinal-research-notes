# 任意两段迭代的不动点集何时相同

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [119](119-all-veblen-levels.md)。在 $N$ 内写

$$
 \rho\star\tau=\rho+D_\rho(\tau),\qquad
 p(\rho)=\sup_{n<\omega}\rho^{\star n},\qquad
             \rho^{\star0}=0,
$$

及两类序数

$$
 \begin{split}
 W&=\{\delta>0:\ \forall\rho,\tau<\delta\
                              \rho\star\tau<\delta\},\\
 T&=\{\delta>0:\ \forall\rho<\delta\
                              \rho\star\delta=\delta\}.
 \end{split}
$$

本稿的 $W$ 是长度类，不是前面各稿的秩段。记 $w_\nu$ 为 $W$ 从零开始的严格递增枚举。

**定理。** $W$ 闭无界，有

$$
        w_0=1,\qquad w_{\nu+1}=p(w_\nu),\qquad
           w_\lambda=\sup_{\nu<\lambda}w_\nu\quad(\lambda
                          \text{ 为非零极限}).                      \tag{1}
$$

任意 $\rho>0$ 满足

$$
 \boxed{\qquad w_\nu\le\rho<w_{\nu+1}
      \quad\Longrightarrow\quad
           \operatorname{Fix}D_\rho=\operatorname{ran}D_{w_{\nu+1}} .
       \qquad}                                                       \tag{2}
$$

不同区间给出严格递减的不动点集。进一步有

$$
 \boxed{\qquad 1<\delta\in W,\quad \delta<\Theta
       \quad\Longrightarrow\quad
      (\delta\in T\ \Longleftrightarrow\
             J(\operatorname{cf}^N\delta)=\operatorname{cf}^N\delta).
      \qquad}                                                       \tag{3}
$$

同一闭包层级在共同不动点计算和有限项计算中起两种作用。$W$ 由在界以下取有限复合是否越界来判断。$T$ 还要检验每个较早因子是否固定界本身。

## 1　首个越过给定长度的闭包点

$\rho\star\tau$ 在第二变量上严格递增，在第一变量上不降。后者因为 $\rho\le\eta$ 时有 $D_\rho(\tau)\le D_\eta(\tau)$。对正的 $\rho$，从零开始反复作用 $\rho\star{\cdot}$ 得严格递增序列，其极限 $p(\rho)$ 是该函数的最小不动点。因而 $\rho^{\star n}\star p(\rho)=p(\rho)$ 对所有 $n$ 成立。将任一 $\xi<p(\rho)$ 用某个 $\rho^{\star n}$ 压住，可得

$$
                   \xi\star p(\rho)=p(\rho).
$$

故 $p(\rho)\in T\subseteq W$，后一个包含用第二变量的严格递增性。

若 $\delta\in W$ 且 $\delta>\rho$，所有 $\rho^{\star n}$ 均低于 $\delta$，因而 $p(\rho)\le\delta$。所以 $p(\rho)$ 既是首个严格高于 $\rho$ 的 $W$ 点，也是首个严格高于它的 $T$ 点。$W$ 对非空集的上确界封闭，由定义立即得到，于是有 (1)。

由 119 §2 给出的单元素判据，

$$
                  \operatorname{Fix}D_\rho
                                 =\operatorname{ran}D_{p(\rho)} .
$$

故有 (2)。不同区间中，长度较大者的不动点集包含在前一个之中。各自不动点集在 $\kappa$ 以上的首个成员为 $c(p(\rho))$，因此包含严格。

## 2　连续性判据

$W$ 中大于 $1$ 的点必为极限，因 $D_\rho(\tau)\ge\tau$，故它们加法不可分。给定这样的 $\delta$，有

$$
     \sup_{\tau<\delta}D_\rho(\tau)=\delta\quad(\rho<\delta).
$$

因此 $\delta\in T$ 等价于每个 $D_\rho\ (\rho<\delta)$ 在 $\delta$ 连续。置 $\gamma=\operatorname{cf}^N\delta$。在 $N$ 取从 $\gamma$ 到 $\delta$ 的严格递增共尾函数并施 $q_{0,\rho}$，便知在 $\delta$ 的连续性等价于在 $\gamma$ 的连续性。

若 $\gamma<\Theta$ 且 $J$ 在 $\gamma$ 连续，那么所有 $D_\rho$ 都在 $\gamma$ 连续。先说明有限步。在本稿 (3) 所需的 $\gamma<\Theta$ 情形，$J(\gamma)$ 在 $N$ 也正则。这是因为 $M,N$ 及一步目标在 $\Theta$ 以下有相同的有界序数子集，见 [118](118-veblen-iteration.md) 的输入。因此 $J$ 在 $\gamma$ 连续就使 $J(\gamma)=\gamma$，反向也成立。于是 $D_m(\gamma)=\gamma$，每个有限长度 $m$ 也都在 $\gamma$ 连续。

由 [118 §1](118-veblen-iteration.md) 任一 $\xi<D_\rho(\gamma)$ 用 $m$ 个位置的项表示。忘掉位置之间的间隔，当作长度 $m$ 的项，则低于某个以 $\beta<\gamma$ 为值的常值项。插回原位置，此比较保持，故 $\xi<D_\rho(\beta)$。这给出任意长度在 $\gamma$ 的连续性。反过来若 $J(\gamma)>\gamma$，长度 $1$ 已经不连续，故 (3) 得证。此处实际只要求 $\gamma<\Theta$，不要求 $\delta<\Theta$。

一般地，即使 $\gamma\ge\Theta$，也有

$$
 \delta\in T\quad\Longleftrightarrow\quad
                \forall m<\omega\ \ D_m
                         \text{ 在 }\gamma\text{ 连续}.
$$

充分性仍如前面的有限支撑论证，必要性用 $1<\delta\in W$ 时 $\delta\ge\omega$。

## 3　与 Veblen 长度类的关系

若 $1<\delta\in T$，则 $\delta$ 是 $i\mapsto\rho\star i\ (\rho<\delta)$ 的首个共同不动点。确实 $0<i<\delta$ 时取 $\rho=i$ 即排除，$i=0$ 时若 $\delta>1$ 取 $\rho=1$。故对 $\delta>1$ 有

$$
              \operatorname{ran}D_\delta
                      =\bigcap_{\rho<\delta}\operatorname{Fix}D_\rho.
$$

记 $t_\nu$ 为 $T$ 的严格递增枚举，$t_0=1$。则对所有 $\nu$，

$$
                 t_\nu\in\{a_\nu,a_{\nu+1}\}.                    \tag{4}
$$

因为 $t_{\nu+1}=p(t_\nu)$，且 $a_{\nu+1}=p(a_\nu)$，后者用 $\star$ 在第一变量上不降。于是后继步成立。若 $\nu$ 为非零极限，由归纳

$$
         \sup_{\xi<\nu}a_\xi=\sup_{\xi<\nu}t_\xi=b.
$$

由于 $t_\nu$ 被所有较早 $\rho\star{\cdot}$ 固定，故 $b\le a_\nu\le t_\nu$。如第二个不等式严格，则 $a_\nu$ 已超过每个较早 $t_\xi$，故 $p(a_\nu)=t_\nu$，给出 (4)。

若 $b\in T$，直接有 $a_\nu=b=t_\nu$。若 $b\notin T$，则 $a_\nu>b$，否则 $b$ 被所有 $a_\xi\star{\cdot}\ (\xi<\nu)$ 固定，因 $a_\xi$ 在 $b$ 共尾使 $b\in T$。在此情形 $t_\nu=p(b)$。例如 $\nu=\kappa$ 时 $b=\kappa\in W\setminus T$，由 [120](120-first-index-boundary.md) 有 $a_\kappa=p(\kappa)=t_\kappa$。这里还未对其余例外极限断言 (4) 必取哪一项。
