# 25　同一高处的根，在极限内可保留任意长的低秩初段

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [23](23-real-high-trials.md)、[24](24-recursive-screen.md)。本篇在 $M$ 内工作。这里只需有界集合运算，可在预先充分高的 $V_Z$ 中验证后沿 $J$ 搬运。主要用到 $\theta=J(\kappa)$ 在 $M$ 内正则，且在 $M$ 内

$$
               \Theta(B_*)<\theta,\qquad
               B_*=J(B),\quad X_*=J(X).
$$

这由 [03](03-outer-reflection.md) 的 $\Theta(B)<\kappa$ 得出。这里 $\Theta$ 指没有以该集合为域的部分满射到达的最小序数。

## 1　已知尾列

写

$$
 A_j=J(a_j)\quad(j<\omega),\qquad
 y=J(x),\qquad
 v_j=J(q_j\restriction\kappa).
$$

$A_j$ 是图代码，$v_j$ 是 $\theta$ 上的序数作用，即 [13](13-internal-shifts.md) 的 $l_j\restriction\theta$。$v_j$ 整列在 $S$ 中。$A_j$ 整列属于 $\mathrm{OD}_x$，由

$$
                     A_j=J_m(a_{m+j})\qquad(m<\omega)
$$

和 [19](19-limit-codes.md) 低系统的传递塌缩即可计算。采用 $x$ 的任一代表，充分晚的 $m$ 给出同一 $A_j$。$y$ 是 $M$ 内 $\langle A_j:j<\omega\rangle$ 的尾等价类，允许两边分别删掉任意有限项。它也属于 $\mathrm{OD}_x$，因为有限项在 $X_*$ 内任意选取，所有这样的有限修改都属于 $M$。

令

$$
          L=J(q_1\restriction V_{\zeta+\omega\cdot 2}).
$$

$L$ 固定 $\theta,y,\zeta,X_*,B_*,J(\pi)$，并满足

$$
       L(A_j)=A_{j+1},\qquad L(v_j)=v_{j+1}\quad(j\ge1).
$$

前一组等式由 [06](06-cofinal-indiscernibles.md) 和 [07](07-wellfounded-limit.md)，后一组等式来自有界图上的移位。令 $d_j=J(c_j)$，则 $d_1$ 是 $L$ 的临界点，且 $\sup_jd_j=J(\delta)$，$\langle d_j:j\ge1\rangle$ 是其普通临界序列。

## 2　结论

在 $M$ 中取 $V_{\zeta+\omega}^M$ 的全部高图 $T$，要求如 23 并固定 $\theta,y$。还可要求逐点固定 $\delta$，以及保留预先加入的、被 $L$ 固定的有限批常元。称这个集合为 $\mathcal T$。$L$ 固定 $\mathcal T$，并且 $L$ 的相应限制属于 $\mathcal T$。令 $s=T\restriction B_*$，$t=T\restriction V_\zeta^M$，$t_j=T^j(t)$。于是低迹 $s^{[j]}=T^j(s)$，每个 $t_j$ 固定 $\theta$。

**存在 $\xi<\theta$ 和 $1\le k<\omega$，使得对任意 $\eta<b$ 和 $\rho<\theta$，都有一张 $T\in\mathcal T$ 同时满足**

$$
\begin{aligned}
 &T(\xi)>\rho,\qquad \operatorname{crit}(T)=d_1,\qquad
                       T(d_j)=d_{j+1}\quad(j\ge1),\\
 &s^{[j]}\restriction V_\eta^M=A_{1+j}\restriction V_\eta^M
                                      \quad(j<\omega),\\
 &s^{[k]}=A_{1+k},\qquad
             t_j\restriction\theta=v_{1+j}\quad(j\ge k).       \tag{1}
\end{aligned}
$$

同一个 $k$ 适用于全部 $\eta,\rho$，而 $T$ 可变。可要求 $k$ 是合流的首项。这样的 $\xi$ 与每个在 $M$ 中被 $L$ 固定的 club 相交，$k$ 可以依赖 $\xi$。

## 3　统一上界与合流次数

取一项用 $z\in B_*$ 作为参数的检验 $P(z,s)$，要求下列各项。

* 低图的平方序列属于 $y$。
* $z$ 中指定其完整普通临界序列。
* $z$ 中另给 $\eta<b$ 和可数列表，指定全部平方在 $V_\eta^M$ 的限制。

整个检验由 $L$ 固定的资料定义。对每个 $\eta<b$ 都有合格的 $z_\eta\in B_*$ 可把第 2 节中 $A_1$ 所需的两份资料装入。用到 $b$ 在 $M$ 中正则，故限制值所在的可数多个低秩有统一的 $b$ 以下界。对 $z\in B_*$ 和 $\xi<\theta$ 计算

$$
         b_z(\xi)=\sup\{T(\xi)+1:T\in\mathcal T,\
                                  P(z,T\restriction B_*)\}.
$$

取所有严格小于 $\theta$ 的 $b_z(\xi)$ 的上确界为 $f(\xi)$。由 $\Theta(B_*)<\theta$ 和正则性，$f(\xi)<\theta$。整个 $f$ 被 $L$ 固定。

对每个被 $L$ 固定的 club $C$，必有某个 $\xi\in C$ 满足 $f(\xi)\le L(\xi)$。否则 $f$ 在 $C$ 上严格支配 $L$ 的序数作用。把 $C$ 的首个更高点函数与 $f$ 复合，就有一张全域严格支配且被 $L$ 固定的函数。它的极限封闭点中共尾性为 $\omega$ 的点组成一份被 $L$ 固定、序型为 $\theta$ 的集合，且 $L$ 逐点固定之，矛盾。

固定这样的 $\xi$。由于 $L$ 的低限制本身通过每个 $P(z_\eta,\cdot)$，有 $b_{z_\eta}(\xi)=\theta$。这些切片中的任意 $s$ 满足某个 $s^{[k]}=A_\ell$。比较临界点 $d_{1+k}$ 和 $d_\ell$，得 $\ell=1+k$。取首个这样的 $k$。它以后各项的低图也分别重合，$t_j$ 又固定 $\theta$，故由 $J(\pi)(\theta)$ 恢复所有 $t_j\restriction\theta=v_{1+j}$，$j\ge k$。当 $k=0$ 时 $\xi$ 处只有 $v_1(\xi)$ 一个可能值。

$\theta$ 在 $M$ 中正则。对每个 $\eta<b$，按首个合流次数分类，有某个 $k\ge1$ 仍使该切片的像值无界。若不存在适用于所有 $\eta$ 的 $k$，对于每个 $k\ge1$ 取使像值有界的首个 $\eta_k$。这些 $\eta_k$ 可在 $b$ 内被共同界住。将限制初段加长至此界，所有次数均只给出有界像值，矛盾。这就得到 (1)。

## 4　真图在确定坐标以后完全受控

固定第 2 节的 $\xi,k$。对任意由固定的共同常元、$\theta,y,A_{1+k}$ 通过 $V_{\zeta+\omega}^M$ 内的唯一规定得到的 $\alpha<\theta$，式 (1) 中的全部 $T$ 都把 $\alpha$ 送到同一个值。因为它们都把 $A_{1+k}$ 送到 $A_{2+k}$。故

$$
              \alpha<\xi .
$$

特别地，虽然 $A_{1+k}$ 和 $v_{1+k}$ 均可用 $x$ 在外界恢复，仍不能在高图自己的域中从所允许的参数共同定义一份高于 $\xi$ 的上界。用 $\mathcal T$ 取最小成功坐标时需要能谈论所有同域图，不能当作这种域内定义。这和 [10 §3–4](10-root-neighbourhood.md) 的区别一致。

式 (1) 只在低图和 $\theta$ 上要求平方后重合。没有要求两张高图经过若干次自施用后在整个 $V_\zeta^M$ 上相等。
