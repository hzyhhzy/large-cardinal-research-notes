# 33　局部计算的分歧见证、最早逃逸序数与高序号的精确端点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延用 [27](27-unbounded-upper-fork.md) 和 [28](28-all-parameters.md)。这里外界递归仍在 $L+1$ 停止。以下允许上像 $y>L$，只要求在见证自身的秩段内递归达到 $y$。不能由此认为外界的 $G(y)$ 存在。

## 1　局部见证

一个局部见证由极限高度 $\tau$、$y<\theta$ 及 [27 §2](27-unbounded-upper-fork.md) 的图对 $(d,e,x)$ 构成，满足

* $V_\tau$ 内用固定参数 $p$ 的递归算出了 $G(y)$，且 $\tau>G(y)+\omega^2$。
* $e$ 是高度 $\tau$ 的真图，$d$ 是高度至多 $\tau$ 的真图，两者在 $V_b$ 相同，$x\le d(x)<e(x)=y$，并按前项的计算有 $G(d(x))\le a(d)$。

在讨论这个见证时，$G,A,D,m$ 等一律用 $V_\tau$ 的计算。对 $u<y$，$D_u$ 是集合且有界，定义 $f(u)=\operatorname{otp}D_u$。用 $D_y$ 表示域内能检测到的全部更早项。凡需 $u\le L$ 处的全局正确性，均另行要求 $\tau>G(L)+\omega^2$，并在这个要求下应用 [27 §3](27-unbounded-upper-fork.md)。

有一个只涉及同一段内部的正确性结论。若 $u\le y$、$\rho<\tau$ 为极限，且 $\rho>G(u)+\omega^2$，则在 $V_\rho$ 中计算直到 $G(u)$，所得与 $V_\tau$ 一致。只需逐项重复 [27 §3](27-unbounded-upper-fork.md) 的归纳，因为每张 $V_\tau$ 看见的、上像低于 $u$ 的合格对，域高加 $\omega^2$ 都不超过 $A(u)$。反向每张 $V_\rho$ 看见的图对都是真正的图对，只有更早门槛需要归纳。这里的归纳在外界进行，不需要 $V_\tau$ 满足 ZF。特别，$V_\tau$ 中的每个 $D_u$ 成员 $\rho$，与其任一见证，给出了外界的一个局部见证，且它的序号计算相同。

## 2　可在局部重复的结论

记 $c=\operatorname{crit}(e)$。有

$$
 \begin{gathered}
     x=d(x)<y,\qquad x,y\text{ 外界不可数正则},\qquad
     d\restriction x=e\restriction x,\qquad e[x]\subseteq x,\\
     c=\operatorname{crit}(d)=m(x),\qquad e(c)=m(y),\\
     e(G(x))=G(y),\qquad e(D_x)=D_y,\qquad e(f(x))=\alpha=\operatorname{otp}D_y,\\
     \tau=\sup_{n<\omega}e^n(G(x)).
 \end{gathered}
 \tag{1}
$$

下图先限制到域高 $G(x)$。这里 $D_y$ 在 $V_\tau$ 内成为集合是结论，$\alpha$ 称为本见证的局部序号。

先用第 1 节的内部正确性，按 [27 §§4–6](27-unbounded-upper-fork.md) 原样证明输入等于下像、两图在其下方一致、及临界点计算。所有反例合格对都在 $V_\tau$ 内，故上界 $A(y)$ 已够排除它们。自图存在性由外界 rank Berkeley 的有限标记引理提供，所需较矮的图和计算均在 $V_\tau$ 中。再按 [28 §§1–2](28-all-parameters.md)，$D_x$ 和 $f(x)$ 的计算有 $A(x+1)$ 提供余量。转移得到 $D_y$ 和 $\alpha$。若 $G(x)$ 的迭代上确界严格低于 $\tau$，该上确界给出一个更早的 $D_y$ 高度，仍违反 $e(A(x+1))$ 给出的内部界。

## 3　最早逃逸位置的显式计算

对 $u=x,y$ 定义

$$
                         r(u)=\sup_{v<u}G(v).
$$

这些表和上确界在域内存在，$r(u)<G(u)$，并且

$$
                  e(r(x))=r(y),\qquad \operatorname{cf}r(x)=x .
$$

事实上对极限 $u$，$A(u)=\sup_{v<u}A(v)$，因为每张有关合格对的上像已在某个更早截断下出现。所以

$$
    r(u)\le H+A(u)+\omega^2\cdot u<G(u).
$$

共尾性由 $G$ 严格递增和正则性得到。

有

$$
                \boxed{ r(x)=\min\{\xi<\tau:
                                \sup_{n<\omega}e^n(\xi)=\tau\}. }       \tag{2}
$$

的确，若 $\xi<r(x)$，选 $v<x$ 使 $\xi<G(v)$。每个 $e^n(v)<x$，所以 $e^n(\xi)<G(e^n(v))<r(x)$。更强地，全部 $e^n(v)$ 在 $x$ 下有严格界。反过来 $e(r(x))=r(y)>G(x)$，由 (1) 即得 (2)。故序号恰有三种位置

$$
\begin{array}{ll}
 f(x)<r(x) &\Longrightarrow\quad \alpha<r(x),\\
 f(x)=r(x) &\Longrightarrow\quad \alpha=r(y),\\
 f(x)>r(x) &\Longrightarrow\quad \alpha>r(y).
\end{array}                                                     \tag{3}
$$

特别是 $\operatorname{ran}e$ 在 $[r(x),r(y))$ 没有值。

## 4　下降时保留任意高的序号

设 $f(x)>r(x)$，固定

$$
                          r(x)\le\beta<f(x).
$$

取 $D_x$ 的第 $\beta$ 项 $\rho$ 及任一见证 $(d',h,v)$。由 (1) 在高度 $\rho$ 的应用，$v<x$ 且

$$
                        c'=\operatorname{crit}(h)=m(v)<m(x)=c.
$$

对每个 $n<\omega$，在 $V_\tau$ 中沿 $e^n$ 搬运这一个见证。第 1 节保证得到的对象在外界也是局部见证，有

$$
 \begin{array}{c|cccc}
       &\text{上像}&\text{输入}&\text{临界点}&\text{局部序号}\\ \hline
  e^n(h)&e^n(x)& e^n(v)<x &c'&e^n(\beta)
 \end{array}                                                    \tag{4}
$$

它的域高为 $e^n(\rho)$。因为 $c'<c$，临界点没有变化。更重要的是局部序号共尾于 $\tau$，由 (2) 及 $\beta\ge r(x)$ 即得。这一点不能只由域高共尾推出。

现只考虑 $\tau>G(L)+\omega^2$ 且 $x<L$ 的局部见证。计算中的 $G(x),D_x,f(x),r(x),m(x)$ 都与外界相同。记

$$
  T=\{x<L:\text{输入为 }x\text{ 的上述局部见证有任意高的局部序号}\}.
$$

全局的 $D_L$ 真见证已经保证 $T\ne\varnothing$，见 [28 §1](28-all-parameters.md)。对任意 $x\in T$ 均有 $f(x)\ge r(x)$，否则 (3) 把局部序号限制在固定的 $r(x)$ 以下。

若 $x\in T$ 且 $f(x)>r(x)$，则存在 $v'\in T$，满足

$$
                           v'<x,\qquad m(v')<m(x).            \tag{5}
$$

固定 $\beta=r(x)$ 和一张 $D_x$ 中的相应见证。对任意外界界限，先取一个输入为 $x$ 的充分高局部见证，再用 (4) 取超过界限的一个 $n$。得到的输入 $e^n(v)$ 小于 $x$，临界点等于 $c'$。如果所有这样的小输入的局部序号都有界，取各自最小界的上确界就给出总界，矛盾。事实上 $v$ 可以固定，$\sup_n e^n(v)$ 则允许随所用的上图变化。

所以在 $T$ 中没有更小输入兼更小临界点的 $x$ 必须满足

$$
             \boxed{f(x)=r(x)=\sup_{v<x}G(v),\qquad
                               \operatorname{cf}f(x)=x.}       \tag{6}
$$

特别，达到最小临界点的输入也有这个共尾数。它与 [29 §3](29-two-cofinalities.md) 中只用真实上像 $L$ 的结果不同。出现 (6) 时，任意高局部序号的上像都必须超出 $L$，因为真实的 $r(L)$ 是集合。仅凭 (6) 还不能证明 $T$ 为空。

## 5　端点处的限制

若 (6) 成立，任取 $\beta<f(x)$，取 $D_x$ 中第 $\beta$ 项的见证，输入为 $v$。有

$$
                            \beta<r(v)<G(v).
                            \tag{7}
$$

因为 $h(f(v))=\beta<r(x)=h(r(v))$，故 $f(v)<r(v)$，再用 (3)。这排除了直接在 (4) 里改用一条共尾的 $\beta$ 列后得到同样的下降。逐点搬运这些项，所有序号都在 $r(x)$ 下。把整列作为集合搬运，虽可得到共尾于 $r(e^n(x))$ 的序号，但对超出 $r(x)$ 者，(7) 在搬运后反而要求其输入严格高于 $x$。
