# 18　临界序列不变，合流所需的平方次数任意大

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [06](06-cofinal-indiscernibles.md) 和 [07](07-wellfounded-limit.md)，在选择图对之前令低界 $b>\delta$ 为外界不可数正则基数，或只要求极限 $b$ 满足 $\operatorname{cf}^V(b)>\omega$。前一种选取可用 [03](03-outer-reflection.md) 在更低基界处的结论。仍写 $B=V_b,X=V_{b+1}$，$a_n=q_n\restriction B=r_n\restriction B$，$x=[(a_n)]_{\rm tail}$。对图代码写

$$
 s^{[0]}=s,\qquad s^{[j+1]}=(s^{[j]})^+(s^{[j]}).
$$

$s^+$ 是 [01](01-od-coding.md) 在 $X$ 上的有界并延拓。

先固定一个足够高的极限高度 $Z_0>\theta+\omega$，以及需用的 OD 常元，包括 $b,\delta,\theta,\pi$，令全部常元在 $V_{Z_0}$ 中。可将任意事先给定的有限批 OD 集合纳入，增高 $Z_0$ 即可。选择 06 的图对时把 $Z_0$ 和全部常元点名，并令 06 的真值比较结构 $M$ 足够高，能正确计算下述图、序列、$x$ 和检验。按 07 §5 用 $x$ 作额外常元，因而对 $n<m$ 有

$$
      (M,\kappa_n,x)\equiv_{B_{\kappa_n}}(M,\kappa_m,x).
      \tag{1}
$$

这里 $B_\alpha$ 是 03 的 $\mathrm{HOD}(B)$ 秩段。只使用从第 0 层就已固定的常元，不混入后来才稳定的额外参数，故 (1) 对每个 $n<m$ 都成立。

## 1　结论

对任意 $n<m$，存在自然数 $k\ge m-n$，使每个 $\eta<b$ 都有一张初等自图

$$
            p:V_{Z_0}\to V_{Z_0},\qquad s=p\restriction B
$$

满足以下条件。

1. $p$ 固定 $\kappa_m$ 和全部预定常元。
2. $p$ 的普通临界序列恰为 $\langle c_{n+j}:j<\omega\rangle$。
3. 对每个 $j<\omega$，$s^{[j]}\restriction V_\eta=a_{n+j}\restriction V_\eta$。
4. $s^{[k]}=a_{n+k}$，且所有以后各项均相应重合。

同一 $k$ 适用于所有 $\eta$，$p$ 可以依赖 $\eta$。对 $i<m-n$，即使只要求第 1 条，也必有 $s^{[i]}\ne a_{n+i}$。因此任意有限多步内，所有平方后的真实低图都可以被任意长的较低秩初段同时逼近，而无一在整个 $B$ 上相等。这里没有得到同一张 $p$ 适用于无界多个 $\eta$。

## 2　反射

固定 $\eta<b$。临界序列和限制序列 $\langle a_{n+j}\restriction V_\eta:j<\omega\rangle$ 均属于 $B$。后者因为每个 $q_{n+j}(\eta)<b$，且可数多个秩由 $b$ 中一个序数严格界住。可一起作为 (1) 的参数。

在 $\kappa_n$ 处，用 $r_n\restriction V_{Z_0}$ 证实以下断言。存在如上初等自图固定所点名的高度变量和常元，其临界序列及低图的各阶平方限制为给定参数，且

$$
                  \langle s^{[j]}:j<\omega\rangle\in x .
$$

事实上 $r_n$ 固定 $\kappa_n$，且在 $B$ 上和 $q_n$ 一致，而 $a_n^{[j]}=a_{n+j}$。沿 (1) 送到 $\kappa_m$，得到要求的图 $p$。尾等价原先只给 $s^{[k]}=a_{n+\ell}$ 对某个 $k,\ell$。比较两边的临界点可知 $c_{n+k}=c_{n+\ell}$，故 $k=\ell$。这里平方的临界点沿普通临界序列移动，计算同 [10 §2](10-root-neighbourhood.md)。

若没有一个 $k$ 同时对所有 $\eta$ 可用，对每个 $k$ 取首个不可用的 $\eta_k$。在 $b$ 中将全部 $\eta_k$ 取界就得到一处所有 $k$ 都不可用，矛盾。此时没有用到为每个 $\eta$ 同时选择 $p$。

## 3　为什么合流次数至少为 $m-n$

对每个图代码 $t\in X$ 和 $\beta<\theta$ 定义

$$
          f_t(\beta)=\operatorname{otp}\bigl(\pi_\beta[t^+[X]]\bigr).
$$

只取部分函数有定义的输入。该函数由固定表和 $t$ 确定，且 $f_t(\beta)\le\beta$。若 $p$ 如第 1 条，$f_s(\kappa_m)=\kappa_m$。由于 $p$ 固定 $\kappa_m,\pi,b$，反复将这个等式沿 $p$ 搬运得到

$$
               f_{s^{[i]}}(\kappa_m)=\kappa_m \quad(i<\omega).
$$

这里只用 $p(s)=s^+(s)$ 和整个平方运算由固定参数定义，不必假设一列更高延拓。

另一方面，真实低迹满足

$$
       f_{a_j}(\kappa_m)=
       \begin{cases}
          \kappa_{m-1},&j<m,\\
          \kappa_m,&j\ge m .
       \end{cases}
       \tag{2}
$$

第一行用 $q_j(\kappa_{m-1})=\kappa_m$，因为 $\pi_{\kappa_m}[a_j^+[X]]=q_j[\kappa_{m-1}]$。第二行 $j=m$ 用 $r_m$，$j>m$ 用 $q_j$，均固定 $\kappa_m$。所以 $n+i<m$ 时 $s^{[i]}\ne a_{n+i}$，证毕。

## 4　一张显式的自然数值函数

$S^+=\mathrm{HOD}_{a_0}$ 中能计算

$$
     t_n(\beta)=\min\{i<\omega:f_{a_n}^{\,i+1}(\beta)=f_{a_n}^{\,i}(\beta)\},
$$

幂在这里是函数的普通复合。最小值存在，因为每次未稳定的步骤都严格降低序数。由 (2)，

$$
                  t_n(\kappa_m)=\max(m-n,0).
$$

所以 $F_K$ 的尾部判定不能在 $S^+$ 上保持相对于该模型序列的可数完备性，甚至在所有 $t_0^{-1}[\{j\}]$ 上的判定都为否，而这些集合在 $S^+$ 中组成可数覆盖。[17 §2](17-predicate-test.md) 的 $\delta$ 完备性同时说明 $t_n\notin D$。不能把 $t_n$ 的计算只归给尾等价类 $x$。
