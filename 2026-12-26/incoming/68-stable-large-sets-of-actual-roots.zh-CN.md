# 68　实际图上的大集可缩成稳定族，每个充分晚的位置都有正规大集的根

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 j、h、d、b、$\Lambda$ 如 [65](65-a-normal-measure-at-the-critical-limit.zh-CN.md)。本篇把 [66](66-a-deletion-invariant-sequence-measure.zh-CN.md) 的样本从临界列换成实际图。即使从任一预先指定的大集开始，仍能保留一个大集，使每个成员都有保持整族的高处图，并能反复在其中取根。

## 一　局部图和删位

令 $\mathcal T_d$ 为所有如下的 t。对某个 $\alpha<d$，

$$
          t:V_{\alpha+\omega}\prec V_{\alpha+\omega},\qquad
          c_0=\operatorname{crit}(t),\quad c_{i+1}=t(c_i),\quad
          \alpha=\sup_i c_i .
$$

写 $c_i^t$ 与 $\alpha_t$ 以区别不同的 t。每个 t 均属 $V_d$。以应用尾图 $t_n$ 定义

$$
           \partial_n t=t_n\cdot t,\qquad
       t_n|V_{\alpha+k}=t^n(t|V_{\alpha+k})\quad(k<\omega).
$$

右侧 $t^n$ 是对集合反复取像。应用也在各个固定高度 $\alpha+k$ 上计算再取并。各限制相容且全图初等。具体地，对每个公式及固定 $k$，把它在 $V_{\alpha+\omega}$ 上、个体参数限制在 $V_{\alpha+k}$ 时的真值关系作成一个有界秩集合。这一关系由 $\alpha+k$ 和该固定公式定义，故被 t 固定。将 $t|V_{\alpha+k}$ 保持这张关系的断言沿 $t^n$ 搬运，得到 $t_n$ 的相应保持，再沿 $t_n$ 搬运即得 $\partial_n t$ 的保持。这不依赖 $\alpha+k$ 切段之间的初等包含。

$t_n$ 的临界点为 $c_n^t$。它固定此前的 $c_i^t$，把此后含第 n 项的每项送到下一项。因而 $\partial_n t$ 的临界列正好删去原列第 n 项。若 $n>0$，还有

$$
                    (\partial_n t)|V_{c_{n-1}^t}
                                      =t|V_{c_{n-1}^t}.
\tag{1}
$$

这是因为该限制的各输入及其输出都在 $V_{c_n^t}$。若有 $q:V_{d+\omega}\prec V_{d+\omega}$ 固定 d，延长 t，令 $q_n$ 为同样的应用尾图，则

$$
                       q_n(t)=\partial_n t.
\tag{2}
$$

在每个 $\alpha_t+k$ 上直接比较即可。

以上定义中取 $t_*=j|V_{\delta+\omega}$，其临界列为 $(d_i)_i$。定义 d 完备超滤

$$
                   W^*=\{Y\subseteq\mathcal T_d:t_*\in h(Y)\}.
$$

沿临界列投影即得 66 的 W。对每个 n，$(\partial_n)_* W^*=W^*$，因为 $h(Y)$ 被 $j_n$ 固定，而 $j_n(t_*)=\partial_n t_*$。同理 [67 第一节](67-ordinal-colors-stabilize-under-late-deletions.zh-CN.md) 的单步序数不下降以及充分晚的单步删位保色对 $W^*$ 成立。这里只需单步，不用假设不同的有限应用组合若删去同样的位置就给出相同的图。

## 二　稳定族

**定理。** 给定 $Y\in W^*$ 与 $A\subseteq V_d$，有 $P\in W^*$、$P\subseteq Y$，满足对每个 $t\in P$ 如下。

1. 对所有 $n<\omega$，$\partial_n t\in P$。
2. 存在一张 $q:V_{d+\omega}\prec V_{d+\omega}$ 延长 t，固定 d、A、Y。对某个 $m<\omega$，

$$
                         (\forall n\ge m)\qquad q_n(P)=P .
\tag{3}
$$

3. 可在第二项同时要求，对于任意 $\Gamma$ 满足 $d+\omega<\Gamma<\Lambda$，所有充分晚的 $q_n$ 都有延伸到 $V_\Gamma$ 上的初等自图，仍固定 d、A、Y、P。这里的“充分晚”可依赖 $\Gamma$。也可要求对任意给定的有限多个此类 $\Gamma$，延伸在重叠段上一致。

证明采取逐次删除。$P^0=Y$，$P^{\beta+1}$ 由 $P^\beta$ 中满足以上各项者组成，其中检验所用的 P 全换成 $P^\beta$，极限处取交。由于每次只删除，过程在某个 $\Lambda$ 以下的序数处停止。若没有停止点就有从 $\Lambda$ 到 $\mathcal P(\mathcal T_d)$ 的单射，违反封闭性。此证明不需要断言第二项关于 P 是单调的，亦不声称最终所得是最大稳定族。

整个递归在 $V_\Lambda$ 中由 $d,Y,A$ 唯一确定。第三项只量化有界的集合图，允许在 $V_\Lambda$ 中用自身的序数作所有高度。沿 h 搬运递归，暂记高处序列为 $(R^\beta)_\beta$，由 $b,h(Y),h(A)$ 定义。这三项均被 j 及每个 $j_n$ 固定，故整条高处递归也被固定。

若 $t_*$ 首次由 $R^\beta$ 到 $R^{\beta+1}$ 被删，则对每个 n，

$$
           \partial_n t_*=j_n(t_*)\in R^{j_n(\beta)}\subseteq R^\beta .
$$

另一方面，序数 $\beta$ 最终被所有 $j_n$ 固定，所以 $R^\beta$ 也从某项开始被它们固定。取 $q=j|V_{b+\omega}$。其应用尾图是各 $j_n$ 在同段的限制，故满足第二项。任意给定的有限多个更高 $\Gamma<\Lambda$ 最终都被 $j_n$ 固定，用实际 $j_n$ 的限制即满足第三项。于是 $t_*$ 此时仍不能被删，矛盾。它始终存活，按 $W^*$ 定义得低处最终的 P 为大集。

## 三　在同一个 P 中插回真实的根

取 $t\in P$ 及第二节的一张见证 q。对每个 $n\ge\max(1,m)$，令 $U_n$ 是 $q_n$ 在临界点 $c_n^t$ 导出的正规测度。有

$$
 \boxed{\quad
 \left\{\xi<c_n^t:
  \begin{array}{l}
   \exists u\in P\quad \partial_n u=t,\quad c_n^u=\xi,\\
   u|V_{c_{n-1}^t}=t|V_{c_{n-1}^t}
  \end{array}
                  \right\}\in U_n .
 \quad}
\tag{4}
$$

把括号中的定义沿 $q_n$ 搬运。它固定 P，按 (2) 把 t 送到 $\partial_n t$，且固定 $c_{n-1}^t$。在目标取 $\xi=c_n^t$、$u=t$，正好由 (1) 通过检验。注意这些根都属于同一 P，故每一张又有第二节给出的全部后续性质。其临界列正好是在 t 的列中第 n 项之前插入 $\xi$，上确界仍为 $\alpha_t$。

允许同时要求 u 保留任意已给定的有限多个低秩条件，只要这些条件在 t 处成立且其参数和检验在所用 $q_n$ 下不变。例如对任意 $B\in V_{c_n^t}$ 和任意在 $V_{d+\omega}$ 中以 $B,P,A,Y,d$ 为参数检验的固定公式，可要求 u 和 t 满足同样的这个公式。用 $q_n$ 搬运 t 处的真值，再用它反射存在见证的断言即可。此处不把 $V_{d+\omega}$ 自己的整张满足关系当作该秩段中的参数。

## 四　起始位置不能统一

不存在非空的这种 P，能在 (3) 中对所有 t 统一取同一个 m。否则固定 $n\ge\max(1,m)$，在 P 中选 $c_n^t$ 最小者。式 (4) 给出同一 P 中第 n 项更小的 u，矛盾。

即使对每个 t 只要求某张图从同一个 n 开始在这**一个位置**固定 P，同一证明也已排除。对给定 P，最小可用起始位置是自然数值函数，在 $W^*$ 大集上确有共同值，但把 P 换成这个大集之后，保持原来 P 的图未必保持它。因此不能把大集上的统一值当作对新族的统一值。

这也说明第二节的反复删除为何保留的是最终的固定性。搬运后的候选 t 可能在 $\beta$ 所在的早期位置移动 $\beta$，而使稳定性恢复的尾段随被检验的阶段变化。
