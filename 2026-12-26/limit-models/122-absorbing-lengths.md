# 共同不动点的迭代长度恰好枚举全部 $T$ 点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [119](119-all-veblen-levels.md) 至 [121](121-fixity-intervals.md) 的类 $W,T$，相应的枚举为 $w_\nu,t_\nu$。$D_\rho=q_{0,\rho}|\mathrm{Ord}$，$F_\nu=D_{a_\nu}$，$p(\rho)=\sup_n\rho^{\star n}$。

**定理。** 对全体序数成立

$$
 \boxed{\qquad T=\{\delta\in W:J(\delta)=\delta\},
                \qquad a_\nu=t_\nu.\qquad}                       \tag{1}
$$

特别地，若 $\nu$ 为非零极限、$b=\sup_{\xi<\nu}a_\xi$，则

$$
           a_\nu=
             \begin{cases}
                 b,&J(b)=b,\\
                 p(b),&J(b)>b .
             \end{cases}                                           \tag{2}
$$

所以 121 式 (4) 的二选一总能取第一项。以下只用迭代的内部定义、有限支撑表示及有序数值的初等图。

## 1　在闭包点上只需检验第一步

$1$ 属于两类且被 $J$ 固定。取 $1<\delta\in W$，则 $\delta$ 是加法不可分的极限。如果 $\delta\in T$，取 $\rho=1$ 就有 $J(\delta)=\delta$。反过来若 $J(\delta)=\delta$，每个 $D_m(\delta)=\delta\ (m<\omega)$，故在相应有限积中所有 $\delta$ 值项都低于某个以 $\beta<\delta$ 为值的常值项。因为 $\delta$ 是极限，常值项的序号 $D_m(\beta)$ 在 $\delta$ 共尾。

插入任意位置后，和这个常值项的比较仍成立，因此任意 $D_\rho$ 都在 $\delta$ 连续。对 $\rho<\delta$ 用 $W$ 的闭包知 $D_\rho(\delta)=\delta$，于是也有 $\rho\star\delta=\delta$。这就证明第一式。这里不限制 $\delta$ 与 $\Theta$ 的大小关系。

## 2　例外极限的计算

对第二式归纳。零步为 $1$，后继步有 $t_{\xi+1}=p(t_\xi)$ 及 $a_{\xi+1}=p(a_\xi)$，见 121 §3。设 $\nu$ 为非零极限，$b$ 如题，则 $b\in W$，且 $a_\nu$ 正是所有 $i\mapsto\rho\star i\ (\rho<b)$ 的首个共同不动点。用到的是 $a_\xi\ (\xi<\nu)$ 在 $b$ 共尾，$\star$ 对第一变量不降。特别 $a_\nu\ge b$，且 $b\in T$ 时有 $a_\nu=b=t_\nu$。

设 $b\notin T$，则 $J(b)>b$。由 $a_\xi=\omega^\xi$ 对 $\xi<\kappa$ 成立，此时必有 $\nu\ge\kappa$。记 $h=a_\nu$。由 119 式 (2)，$h=c(h)$ 是加法不可分的极限序数。我们已有

$$
                         b<h\le p(b)=t_\nu.
$$

为证反向不等式，令

$$
              f(x)=\sup_{\tau<x}D_\tau(b).
$$

关键是在 $\rho<b$ 时，对每个极限 $x\ge b$ 有

$$
                 D_\rho(f(x))=f(D_\rho(x)).                       \tag{3}
$$

确实，用内部迭代作用于定义 $f(x)$ 的整段函数，所得为

$$
 \begin{aligned}
      D_\rho(f(x))
       &=\sup_{\eta<D_\rho(x)}q_{\rho,\rho+\eta}(D_\rho(b))\\
       &=\sup_{\eta<D_\rho(x)}D_{\rho+\eta}(b)
        =f(D_\rho(x)).
 \end{aligned}
$$

这里 $\rho+D_\rho(x)=D_\rho(x)$，因为 $\rho<b\le D_\rho(x)$ 且 $b$ 加法不可分。因此 $\rho+\eta$ 的上述取值在 $D_\rho(x)$ 共尾。第一步让 $\eta$ 取遍整个像序数，不能只取 $D_\rho[\!x]$ 中的点。

从 $x_0=b$ 开始，递归取

$$
                x_{n+1}=\sup_{\rho<b}D_\rho(x_n).
$$

所有 $x_n$ 均为不小于 $b$ 的极限序数，故在这些输入上 $D_\rho$ 与 $\rho\star{\cdot}$ 相同。由可数连续性及 $h$ 的最小性，$\sup_n x_n=h$。另一方面还有

$$
                            x_{n+1}=f(x_n).
$$

零步就是定义。若 $x_n=f(x_{n-1})$，则由 (3) 和 $f$ 对上确界的保持性，

$$
   x_{n+1}
     =\sup_{\rho<b}f(D_\rho(x_{n-1}))
     =f\big(\sup_{\rho<b}D_\rho(x_{n-1})\big)
     =f(x_n).
$$

$f$ 的保持性只用所有小于该上确界的下标均已在某一初段出现。故 $f(h)=h$。

最后对任一 $\tau<h$，由 $h$ 为极限及 $J(b)>b$，

$$
             D_\tau(b)<D_\tau(J(b))=D_{\tau+1}(b)\le f(h)=h .
$$

因为 $h$ 加法不可分，进一步有 $\tau\star b<h$。由结合律归纳，一切 $b^{\star n}<h$，所以 $p(b)\le h$。这就证明了 (2) 和 (1)。

## 3　从已经得到的长度反读不动点集

若 $0<\rho$ 且 $a_\xi\le\rho<a_{\xi+1}$，则

$$
          \operatorname{Fix}D_\rho
               =\operatorname{ran}F_{\xi+1}
               =\operatorname{Fix}F_\xi.                          \tag{4}
$$

第一式是 $p(\rho)=a_{\xi+1}$，第二式用 $F_\xi$ 的每个不动点已被更早层固定。若 $\rho$ 落在 $b\le\rho<a_\nu$ 且 $\nu$ 为 (2) 第二种情形，则

$$
        \operatorname{Fix}D_\rho
                   =\operatorname{ran}F_\nu
                   =\bigcap_{\delta<\nu}\operatorname{Fix}F_\delta.
$$

两种情况穷尽所有正的 $\rho$。也可统一写成

$$
       \boxed{\qquad \operatorname{Fix}D_\rho=\operatorname{ran}F_\nu,
          \qquad \nu=\min\{\xi:a_\xi>\rho\}.\qquad}                \tag{5}
$$

这是因为 $a_\nu$ 现在恰好是全部 $T$ 点，而 $p(\rho)$ 是首个严格更大的 $T$ 点。
