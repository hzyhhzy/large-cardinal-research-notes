# 38　一列切点共用整张测度，入射图还可分解为内部自图与外图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇回到 [交叉核查  Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)。由 [16 的首个幂集方程](16-pair-incidence.zh-CN.md) 与 [36](36-normalizing-the-family.zh-CN.md)，在 Q 所要的同一目标上得到较强的带测度分解。采用 [29](29-true-cofinal-forks.zh-CN.md) 的封闭上端 $\lambda$。不使用第二条方程。

## 一　固定的切点及整列测度

选取

$$
       a_0=\beta,\quad a_1<a_2<\cdots\quad(a_n\in S,\ n\ge1),
       \qquad \gamma=\sup_{n<\omega}a_n .
$$

取 $i\in K$，$b=i(\beta)>\gamma+\omega\cdot3$。在 $\beta^\omega$ 上取

$$
          L=\{R\subseteq\beta^\omega:
                            \langle a_n:n<\omega\rangle\in i(R)\}.
\tag{1}
$$

这是 $\beta$ 完备超滤，且不依赖较晚的 i。因为每个 R 是 $V_\beta$ 的子集，整个切点列属于 $V_b$，可按首个幂集方程在后续任一较大首跳处截断回来。各坐标投影均是 U。

更确切地，任一递增 m 元下标的投影是先对末坐标积分的 $U^m$。末坐标为 $d=k(\beta)>\beta$ 时，用 $k\cdot i$ 把 $P_d(R)$ 搬到 $P_b(R)$，它固定前面所有坐标，且在 d 导出 $k(U)$。所以对末坐标 d 的归属，等价于相应的低处截面属于 $k(U)$，再将末坐标积分沿 k 抽回。反复执行，最后一个单坐标用 U 即得。单坐标 $d>\beta$ 的情形也可用同一计算。这里没有由有限投影逆推 L 的唯一性。

## 二　结论

给定 $A\subseteq V_\beta$。对 U 几乎所有 $\rho<\beta$，存在 $\sigma<\beta$、一列 $\langle \tau_n:n<\omega\rangle$ 和一张真正的外图 p，满足

$$
\begin{gathered}
       \rho=\tau_0,\qquad \tau_1<\tau_2<\cdots,\qquad
       \sigma=\sup_n\tau_n,\qquad \rho+\omega<\tau_1,\\
       p:V_{\sigma+\omega\cdot2}\prec V_{\gamma+\omega\cdot2},
       \quad\operatorname{crit}(p)=\rho,\qquad p(\tau_n)=a_n,\qquad
       p(\sigma)=\gamma,\qquad p(A\cap V_\rho)=A .
\end{gathered}
\tag{2}
$$

令

$$
      B=\{X\subseteq\rho:\rho\in p(X)\},\quad
      L'=\{R\subseteq\rho^\omega:\langle\tau_n:n<\omega\rangle\in p(R)\}.
$$

则 $p(B)=U$，$p(L')=L$。B 是 $\rho$ 上非主正规 $\rho$ 完备测度。

对 B 几乎所有 $\kappa<\rho$，有临界点同为 $\kappa$、首跳共尾于 $\rho$ 的一族初等自图

$$
                     q:V_{\sigma+\omega\cdot2}\prec V_{\sigma+\omega\cdot2}
$$

固定 $\rho,\sigma$、每个 $\tau_n$、$A\cap V_\rho$、B 及 $L'$。令 $e=p\circ q$，取到 $V_\sigma$ 的限制即为 Q 的入射图，且在整个扩展上有

$$
\begin{aligned}
      &e(B)=U,\qquad e(L')=L,\qquad e(\tau_n)=a_n,\\
      &\{X\subseteq\rho:\tau_n\in e(X)\}=B
                                            &&(n<\omega),\\
      &\{R\subseteq\rho^\omega:\langle\tau_n:n<\omega\rangle\in e(R)\}
                                  =L'.
\end{aligned}                                                    \tag{3}
$$

尤其每张 e 在 $\tau_n$ 处都通过 B 内的全部集合检验，包括 $\rho$ 上的所有 club。整列等式还对低处的任意 $\omega$ 元关系作一次共同检验。

## 三　证明

先在 $\beta$ 处取 [36 第三节](36-normalizing-the-family.zh-CN.md) 的低图 t，同时支撑 $U=D_0^\beta$、$D_1^\beta$。可以要求任给的低处谓词 X 被 t 固定，并令临界点在 U 大集内各有共尾首跳。定义

$$
                          q=i(t|V_\beta).
$$

这张 $V_b$ 上的图固定 $\beta$、$s_1^\beta$，因为 $F_t\cap\beta$ 同时属于 $D_0^\beta,D_1^\beta$。各项种子测度用 i 或更晚首跳的 c 计算相同，由 $i(Y)=c(Y)\cap V_b$ 得到。旧稿 63 的严格移动遂给 $q(U)=U$。且 q 在 $V_{\beta+1}$ 上与 t 相同，所以固定 X。

q 在 b 以下的固定点集正是 $i(F_t\cap\beta)$，第一节的单坐标计算表明它包含整个 $\langle a_n\rangle$。因此 q 固定 $\gamma$。还有

$$
                              q(L)=L .                            \tag{4}
$$

因为 $F_t\cap\beta\in U$，L 与 $q(L)$ 均可数完备且各坐标投影都是 U，故二者几乎所有序列的值都在 $F_t\cap\beta$ 内。q 逐点固定这些序列。对任意 $R\subseteq\beta^\omega$，R 与 $q(R)$ 在这个大集上一致，因此 $R\in L$ 等价于 $q(R)\in q(L)$，等价于 $R\in q(L)$。相同证明还表明 q 逐一固定 $\beta^\omega$ 上所有可数完备且各坐标投影均为 U 的超滤。

在 $V_\lambda$ 中令 J 为第二节合格 $\rho$ 所成的集合。沿 i 搬运，在 $\beta$ 处取

$$
             \sigma=\gamma,\quad \tau_n=a_n,\quad
             p=i|V_{\gamma+\omega\cdot2}.
$$

此时 $B=U$，低处整列测度恰为 L，$p(U)=i(U)$，$p(L)=i(L)$。上面所给 q 限制到 $V_{\gamma+\omega\cdot2}$ 后，固定 $\beta,\gamma$ 及所有 $a_n$。取 $X=A$，因 $i(A)\cap V_\beta=A$，得到所需低处共尾族。由 (4)，复合图的整列种子测度与 p 相同，从而各坐标也相同。因此 $\beta\in i(J)$，即 $J\in U$。

## 四　临界点的外部平稳性

给定任何 $Y\in U$，先把 $A,Y$ 同时编码，要求 $p(Y\cap\rho)=Y$。由 $p(B)=U$，知 $Y\cap\rho\in B$。故可取 $\kappa\in Y\cap\rho$ 及相应的 q。这说明可行的入射临界点集合本身属于 U。因 $\tau_n>\rho+\omega$ 对 $n>0$ 成立，且 $\{e(\tau_n):n>0\}$ 在 $\gamma$ 共尾，确为交叉核查  Q 的加强。

## 五　任意多的共同目标

可把同一个全局 K 在 $V_\gamma$ 上、首跳恰为 $a_n$（$n>0$）的限制族作为目标参数，要求 p 将低处相应的族作为对象送到这批图。限制到 $V_\gamma$ 合法，因为每张较早图固定足够靠后的全部切点，从而固定它们的上确界。该附加要求沿 i 搬运后，用同一个实际限制族作低处原像即成。所需量词只高出 $\gamma$ 有限秩。

让给定类型的切点列在 $\lambda$ 内取得任意高。对每个目标记录所有 $A\subseteq V_\beta$ 和所有 $\rho<\beta$ 是否通过第二节的表。可能的表属于 $\lambda$ 以下一个固定秩段，由 $\lambda$ 封闭性必有某一张表在无界多个目标上重复。故在无界多个共同目标上，对每个给定 A 可使用同一个 U 大的 $\rho$ 集合。这里只同时给出存在性，没有选择目标之间的相容见证。
