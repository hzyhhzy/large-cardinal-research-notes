# 85　同一外图在无界低处目标上同时分解所有真初段

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇只需 10 的外图形状，不使用任何低处自图族。所有分解都保留原先的支撑测度。全长图在最后一段有限余量上出现一个明确的相容性障碍。

## 一　分解引理

设

$$
              p:V_{d+\omega\cdot2}\prec V_{L+\omega\cdot2},
                \qquad \operatorname{crit}(p)=d,\quad p(d)=L,
              \qquad D=\{Y\subseteq d:d\in p(Y)\}.
$$

对每个 $1\le\nu<\omega\cdot2$，记 $p_\nu=p\restriction V_{d+\nu}$。则存在同一个 $p(D)$ 大集 $B$，其成员均为 $d<b<L$ 的封闭高度，使对每个 $b\in B$ 和每个上述 $\nu$，有

$$
 \begin{split}
         &q:V_{d+\nu}\prec V_{b+\nu},\qquad \operatorname{crit}(q)=d,
                   \qquad q(d)=b,\\
         &t:V_{b+\nu}\prec V_{L+\nu},\qquad \operatorname{crit}(t)=b,
                   \qquad t(b)=L,\\
         &tq=p_\nu,\qquad
                   U_q=D,\qquad q(Y)=p(Y)\cap V_b\quad(Y\subseteq V_d).
 \end{split}                                                     \tag{1}
$$

每个 $\nu$ 可用不同因子。下文不选整列因子。

对 $I\in V_d$ 和函数 $u:I\to V_{d+\nu}$，令

$$
 Z_u=\left\{a<d:\exists r:V_{a+\nu}\prec V_{d+\nu},\
             \operatorname{crit}(r)=a,\ r(a)=d,\
                        u[I]\subseteq\operatorname{ran}r\right\}.
$$

则 $Z_u\in D$，因为在 $p(Z_u)$ 的 $d$ 处，$p_\nu$ 本身作证。确实 $p_\nu$ 初等，且 $p(u)$ 的定义域仍为 $I$，值全是原值的逐点 $p$ 像。这些断言都在外图的两端正确，因固定 $\nu<\omega\cdot2$ 后还有任意有限层的秩余量，可放入函数图及满足关系。

把对所有 $I,u$ 的结论沿 $p$ 搬到目标。在那里取 $I=V_{d+\nu}\in V_L$、$u=p_\nu$。所得 $p(D)$ 大集的每个 $b$ 都给出一张 $t$ 使

$$
                              p_\nu[V_{d+\nu}]\subseteq\operatorname{ran}t .
$$

只取 $b>d+\omega\cdot2$ 且封闭，这仍是大集。于是 $q=t^{-1}p_\nu$ 是第一行的初等图。两张图的临界点及端点由 $t$ 在 $V_b$ 上逐点恒等和 $t(b)=L$ 得出。对 $Y\subseteq V_d$，$q(Y)\subseteq V_b$，所以 $q(Y)=p(Y)\cap V_b$。特别 $d\in q(Y)\iff d\in p(Y)$ 对 $Y\subseteq d$ 成立，给出同一测度。最后对所有 $\nu$ 把按公式确定的好点集取交即可。

## 二　不同余量的相容性是否足够

这里只处理真实的累积层次。设 $q_n:V_{d+\omega+n}\prec V_{b+\omega+n}$ 对所有充分大的 $n<\omega$ 给出，$q_n(d)=b$，且取限制相容。则

$$
                         q=\bigcup_n q_n:
             V_{d+\omega\cdot2}\prec V_{b+\omega\cdot2}
                                                               \tag{2}
$$

初等。不能直接用初等链的定理，因为同一侧的各个秩段的包含未必初等。

写两侧的并为 $M,N$，对应的秩段为 $M_n,N_n$。对每个固定公式 $\varphi(\vec x)$ 及每个 $r$，定义有界参数的真值集

$$
                  T^M_r(\varphi)=
           \{\vec x\in M_r^k:M\models\varphi(\vec x)\},
$$

对 $N$ 类似。证明 $q(T^M_r(\varphi))=T^N_r(\varphi)$。这些集合属于各自的并，因为参数秩有界，两侧都含相应的全部子集。原子公式和布尔运算直接取足够高的 $q_n$ 检验。

到存在量词时，令

$$
        B_n^M=\{\vec x\in M_r^k:
                         \exists y\in M_n\ M\models\psi(\vec x,y)\}
$$

并定义相应的 $B_n^N$。每个固定的 $n$ 用归纳假设对 $T^M_{\max(r,n)}(\psi)$ 取投影，得 $q(B_n^M)=B_n^N$。注意所有 $B_n^M$ 现在都是**同一个**有界域的子集，故 $(B_n^M:n<\omega)$ 整列在某个 $M_s$ 中。取足够大的 $q_s$，它把该列逐项送到 $N$ 侧的对应列，再对列取并即得所需真值集等式。这一归纳同时处理任意有限元参数，故 (2) 成立。

若 $L$ 是 10 在 $d$ 处的最小目标，则对第一节任一 $b$，都不能相容地选出 $q_n$ 满足 (1)。甚至只保留临界点、端点和 $U_{q_n}=D$ 也不行，否则 (2) 就在更低目标实现原测度与原来全部低处响应。这里不相容的是一整列选取，不排除任意给定有限长的相容组，后者只需取一个足够长的因子再逐段限制。

## 三　下界

把 10 的两段 $\omega$ 余量换成单个指定的 $1\le\nu<\omega\cdot2$，其余低处要求不变，称为 $10_\nu$。则

$$
       10(d)\Longrightarrow V_L\models
          \text{“同一 }D\text{ 和无界多个共同目标 }b
                    \text{ 对全部 }\nu\text{ 都有 }10_\nu(d)\text{ 的见证”}.
$$

$q$ 的图都在 $V_L$ 中，且该处的全部低输入、响应和支撑都完整。用 $V_d\prec V_L$，在 $V_d$ 内也有无界多个更低的高度具有这个性质。在最小 $L$ 时，$V_L$ 本身仍满足 $\neg10(d)$。

同理可把 10 的低处要求换成 [82](82-positive-return-and-well-founded-expressions.md) 的 $\mathsf{Trace}$ 或 $\mathsf{Test}$，因为这些检验只用低处数据和 $D$。这里只对各个来源分别取外图，若要使用负结论，最小目标也按相应规则取。

## 四　第一幂集的额外准确性

记 $J_D$ 如 [83](83-one-measure-with-two-equal-projections.md)。在第一幂集上，甚至每个 $b\in J_D\setminus\{d\}$ 都能取到第一节的 $q$，不要求同时有因子 $t$。

对任意固定公式 $\varphi$ 和有限参数 $\vec X\in V_{d+1}$，记

$$
         Z=\{\alpha<d:
            V_{\alpha+1}\models\varphi(\vec X\cap V_\alpha)
                   \Longleftrightarrow
            V_{d+1}\models\varphi(\vec X)\},
$$

截段逐项作。因 $p(X)\cap V_d=X$，有 $d\in p(Z)$，所以 $Z\in D$。于是每个上述 $b$ 都在 $p(Z)$ 中，故

$$
                    q_b(X)=p(X)\cap V_b\quad(X\in V_{d+1})
$$

就是所求初等图。此处只需要对单个公式相对化，即使起点 $p$ 只覆盖第一幂集，结论仍对已有的重复种子成立。
