# 53　首漏点本身能被移动，来自该点的平稳反射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [51](51-stationary-complete-levels.md)、[52](52-stationary-ultraproduct-reflection.md) 的记号。这里无需预先产生 [31](31-two-external-actions.md) 的同低迹分歧对。

## 一　固定指定的低处资料，同时移动 $\sigma$

回到较大模型的论证。任给有限组 $a_i\in T_p$，以及 $\zeta<d$。取 $f_i:d\to V_d$ 满足 $p(f_i)(d)=a_i$。有初等图 $v:V_L\prec V_L$ 满足

$$
    \zeta<\operatorname{crit}(v)<d,\quad v(d)=d,\quad v(a_i)=a_i,\quad
       v[T_p]\subseteq T_p,\quad v[\sigma]\subseteq\sigma,\qquad \sigma<v(\sigma).
                                                        \tag{1}
$$

这里最后的 $\sigma<v(\sigma)$ 与前一包含式是两个条件。整张 $v$ 在外部使用。

在 $V_L$ 内令 $\mathcal J$ 为满足下列条件的 $V_d$ 上的非平凡初等自图 $t$ 的集合，

$$
           \operatorname{crit}(t)>\zeta,\qquad
           F_t\in D,\qquad t^+(f_i)=f_i\quad\text{对所有 }i.
$$

用 $P(d,D)$ 对所有这些图表和 $\zeta$ 的合码取响应。跳点集无界迫使临界点高于 $\zeta$，第一条方程保证每个成员的固定点集在 $D$ 中。故 $\mathcal J\ne\varnothing$。

取其中临界点最小的 $t$，令 $v=p(t)$。它固定 $d$，对任意 $f:d\to V_d$ 有

$$
                         v(p(f)(d))=p(t^+(f))(d).
$$

这是把截段取像的定义搬到目标后在固定的 $d$ 处求值，见[旧稿 24 第四节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md)。特别地 $v$ 保持各 $a_i$，并把 $T_p$ 映入自身。因 $K$ 由 $d$ 在 $V_L$ 中定义，有 $v[\sigma]\subseteq T_p\cap K=\sigma$。

若 $v(\sigma)=\sigma$，由 $\sigma=\rho_d(D)$ 和[旧稿 63 第三节](../../2026-12-25/main/63-countable-test.zh-CN.md) 的移动引理可知 $v(D)=D$。$v$ 还固定 $\zeta$ 及每个 $f_i$ 本身，故固定 $\mathcal J$ 和它的最小临界点，矛盾。由此得到 (1)。

## 二　真实的平稳反射

若 $S\in T_p$、$S\subseteq K$ 且 $\sigma\in S$，则 $S\cap\sigma$ 在 $V_L$ 中平稳。事实上取 (1) 固定 $S$。对 $V_L$ 中任意 $\sigma$ 上的闭无界集 $A$，$v(A)$ 在 $v(\sigma)$ 中闭，且 $v[A]\subseteq\sigma$ 在 $\sigma$ 中无界。故

$$
                     \sigma\in v(A)\cap v(S\cap\sigma).
$$

由初等性 $A\cap S\ne\varnothing$。即使只要求 $W'$ 中的平稳性，此处也没有把检验限制在 [52](52-stationary-ultraproduct-reflection.md) 的 $\mathcal B_D$ 里。

有限个这样的 $S$ 还可以同时落在 $W'$ 中一张包含所有闭无界集的弱正规超滤之中。取 (1) 同时固定它们，令

$$
                 U=\{A\in\mathcal P(\sigma)^{W'}:\sigma\in v(A)\}.
$$

利用 [32](32-uniform-coding.md) 的 $\pi_\sigma$ 得 $\mathcal P(\sigma)^{W'}\in H$，再用 [30 第三节](30-hereditary-small-model.md) 把 $v$ 在该集合上的限制取入 $H$，故 $U\in H$。它对长度不超过 $\zeta$ 的交封闭，也可要求 $\zeta\ge\omega$。对任意退缩函数，其像在 $\sigma$ 处的值小于 $\sigma$，故被某个 $v(\beta)$、$\beta<\sigma$ 严格超过。这给出弱正规性。

## 三　也可在 $\sigma$ 取到通过所有低图固定点检验的测度

预先指定 $P\in T_p\cap\mathcal C$，将 $E,\Pi,X,d$ 都作为标记，记相应结构为 $\mathfrak H$，并写 $\mathfrak H_b$ 表示限制到 $H_b$ 的结构。按 52 第三节，$\mathfrak H_\sigma\prec\mathfrak H$。在 $W'$ 内记

$$
          J_\sigma=\{t:\mathfrak H_\sigma\prec\mathfrak H_\sigma,\
                                   \operatorname{crit}(t)<d\}.
$$

则 $H$ 中有一张可数完备、弱正规、包含 $\sigma$ 上所有闭无界集的超滤 $B$，使

$$
                               \forall t\in J_\sigma\quad F_t\in B .
                                                               \tag{2}
$$

这里 $F_t=\{\beta<\sigma:t(\beta)=\beta\}$。以下不要求 $B$ 是第二节由给定 $v$ 直接得到的那一张。

在外部考虑所有 $\sigma<\theta\le K$，允许 $\theta=K$ 时 $H_\theta=H$，要求较小的 $H_\theta$ 传递、序数高度 $\theta$、$\mathfrak H_\theta\prec\mathfrak H$。在这些域上取图

$$
        s:\mathfrak H_\theta\prec\mathfrak H_\theta,\qquad
            \operatorname{crit}(s)<d,\quad
            s[\sigma]\subseteq\sigma,\quad s(\sigma)>\sigma ,
$$

并加上一项局部要求

$$
                         s\restriction\mathcal P(\sigma)^{W'}\in H .
$$

第一节的 $v$ 保持所给标记时，其在 $H$ 上的限制就是一个候选，最后一项由 30 第三节给出。取上像 $h=s(\sigma)$ 最小的一张图。

现在对 $t\in J_\sigma$，有 $t\in H_\theta$。这是 [41](41-universal-local-support.md) 第二节的同一计算。小于 $\theta$ 的 $\sigma$ 的幂集在 $H_\theta$ 内完整，因此 $t$ 的序数图可由 $\sigma$ 的一个子集编码取得。$t\restriction V_d\in X$ 给出 $X$ 上作用，再用 $E$ 读出其余取值。直接沿 $s$ 搬运有

$$
       s(t):\mathfrak H_h\prec\mathfrak H_h,\qquad
       s(t)(s(\beta))=s(t(\beta))<\sigma\quad(\beta<\sigma).
$$

因 $s[\sigma]$ 共尾，$s(t)[\sigma]\subseteq\sigma$。$H_h$ 仍传递、序数高度为 $h$，且 $\mathfrak H_h\prec\mathfrak H$，可在 $H_\theta$ 内逐个公式搬运原来的初等性。若 $s(t)(\sigma)>\sigma$，则 $s(t)$ 是更小上像的候选。它本身在 $H_\theta$ 中，当然满足局部要求。矛盾。故 $s(t)(\sigma)=\sigma$ 对每个 $t$ 成立。以 $s,\sigma$ 为图和种子，即得 $B\in H$ 及 (2)。

## 四　将这些附加性质放回 52

52 第一节的平稳多 $\gamma$ 可要求第三节的结论，同时可要求如下反射。对每个两类量词公式 $\varphi$ 和每组来自 $H_\gamma$ 的有限集合参数 $\vec a$，令

$$
                S=\{\beta<K:(H,\mathcal C,\in,P)
                               \models\varphi(\beta,\vec a)\}.
$$

若 $\gamma\in S$，则 $S\cap\gamma$ 真正在 $W'$ 中平稳。有限个这样的要求可同时由第二节所述的一张弱正规超滤见证，完备长度可预先给定为任意 $\zeta<d$。

证明仍按 52 第四节反证。最小参数论证把一对反例 $P,A$ 取入 $T_p$，此时 $\gamma=\sigma$ 在所给闭无界集内。对每一组 $\vec a\in H_\sigma^{<\omega}$，相应的 $S$ 都在 $T_p$，所以第二、三节可逐项使用。没有要求一张测度同时处理全部公式和全部集合参数。

特别地，52 的合格点集本身可作一项由 $P$ 及固定表定义的检验。在首漏点处它属于 $T_p$ 且含 $\sigma$，故它在 $\sigma$ 也平稳。再用最小参数论证可知，任意 $P$ 的合格点集中，平稳多个点又是这个集合的平稳反射点。
