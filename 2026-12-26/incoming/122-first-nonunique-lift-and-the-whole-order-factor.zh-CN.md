# 122　首次不唯一的高度与所有额外临界点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

承接[121](121-exact-product-of-elementary-embedding-spaces.zh-CN.md)。令 $\Delta=\omega^\omega$，把下标写成

$$
                  \eta=\Delta\cdot p+r,\qquad
                  \zeta=\Delta\cdot q+s,\qquad r,s<\Delta .
$$

## 一　序映射的全部形式

若 $\eta,\zeta<\Delta$，则两者间有初等图当且仅当它们相等，且图为恒等。若只有一个低于 $\Delta$，则没有初等图。若两者均至少为 $\Delta$，则必须有 $r=s$。在此前提下，初等图恰好由下列各式给出。

$$
 \begin{aligned}
       &g:p\to q\text{ 严格递增},\qquad g(0)=0,\\
       &f(\Delta\cdot i+\rho)=\Delta\cdot g(i)+\rho
                       &&(i<p,\ \rho<\Delta),\\
       &f(\Delta\cdot p+\rho)=\Delta\cdot q+\rho
                       &&(\rho<r).
 \end{aligned}
\tag{1}
$$

若 $r=0$ 末行为空。

证明用[120](120-finite-tuples-in-ordinal-intervals.zh-CN.md) 的 $D_n$。对一个间隙同时知道所有 $D_n$，恰好能分辨以下情形。低于 $\Delta$ 时知道精确序型。至少为 $\Delta$ 时知道除以 $\Delta$ 的余数，且不能与较短的序型混淆。确实，取 $\omega^n$ 超过给定余数以后，所有短代表都等于 $\omega^n$ 加该余数。对整体作此比较就得两端的必要条件。

再对一个点以前的间隙作比较。每个整块起点 $\Delta\cdot i$ 必送至整块起点，零送至零。点在块内的偏移量由其前段的余数唯一决定。每个不到 $\Delta$ 的相对位置都可逐一用纯序公式从起点定义，故整块被送到整块，不能送到不完整的末块。末块中的点因其后方的间隙短于 $\Delta$，也只能送到末块。这样就得到 (1)。

反向，任意这样的 f 在同一块内保持精确间隙。跨块的间隙一定至少为 $\Delta$，且其余数只由右侧点在块内的偏移决定。首尾两段满足同样的检查。故 f 保持每张有限位置表的全部 $D_n$，由 120 第二节即初等。

## 二　首个额外自图

对 $\eta<\Delta\cdot\omega=\omega^{\omega+1}$，整块数 p 有限，严格递增自图只能是恒等。由 121，$A_\eta^d$ 上每一张初等自图都由 $V_d$ 上的限制唯一决定。

在

$$
                    \boxed{\quad\eta=\omega^{\omega+1}\quad}
$$

处，取 $g(0)=0$，对 $0<i<\omega$ 取 $g(i)=i+1$，低分量取恒等。所得初等自图在 $V_d$ 上逐点为恒等，且

$$
              \operatorname{crit}(j)=C_{\omega^\omega}^d,\qquad
              j(C_{\omega^\omega}^d)=C_{\omega^\omega\cdot2}^d .
$$

因为在首个移动的共同基数以下，每个对象只用更早的共同基数和低参数即可表示，所以它们都不动。该临界点在每个 $L(V_\beta)$ 中封闭，在外部却可数共尾。其外部共尾列不属于所讨论的低模型并。

更一般地，$\eta=\Delta\cdot p+r$ 处所有逐点固定 $V_d$ 的非平凡初等自图的临界点正是

$$
        \{C_{\Delta\cdot i}^d:0<i<p,\quad i+\omega\le p\}.
$$

必要性是首个移动的块及其后每个有限后继块都要有空间严格上移。充分性把 $[i,i+\omega)$ 中每个块向后推一块，其余块固定即可。对整个真类，也可用同样的有界改动，并得到同一临界点计算。

## 三　哪些普通包含初等

设 $0<\eta<\zeta$。按 121，$A_\eta^d\subseteq A_\zeta^d$ 这张普通包含初等，当且仅当序数间的初段包含初等。由 (1)，这等价于两端都是 $\Delta$ 的正倍数。若有非空末块，初段包含没有把它移到新的末块。由相同的间隙计算，$A_\eta^d\prec\mathfrak L_d$ 也恰在 $\eta$ 为 $\Delta$ 的正倍数时成立。

因此 $A_\Delta^d$ 是这条序列上首个初等于整个低模型并的层。它本身仍没有逐点固定 $V_d$ 的非平凡自图。首次出现这种自图是在上节给出的严格更高处。
