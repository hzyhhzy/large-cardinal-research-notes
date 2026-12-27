# 任意 Veblen 层都是一次迭代，以及迭代长度的递归

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [118](118-veblen-iteration.md)。以下在 $N=M[J]$ 中使用以标准种子测度 $\mu$ 作的内部迭代 $q_{\rho,\tau}$，在序数上的起点图记为 $D_\tau=q_{0,\tau}|\mathrm{Ord}$。从 $F_0=D_1$ 出发，令 $F_\nu$ 枚举全部较早 $F_\delta$ 的共同不动点，仍从零编号。现在允许**任意序数** $\nu$。

**定理。** 记

$$
 \rho\star\tau=\rho+D_\rho(\tau),\qquad
 a_0=1,\qquad
 a_\nu=\min\{\tau:\forall\delta<\nu\ \ a_\delta\star\tau=\tau\}
                         \quad(\nu>0).
$$

则 $a_\nu$ 总有定义，且

$$
 \boxed{\qquad
       D_\rho\circ D_\tau=D_{\rho\star\tau},\qquad
                 F_\nu=D_{a_\nu}.\qquad}                         \tag{1}
$$

若 $c(\tau)=D_\tau(\kappa)$ 为迭代临界点序列，则更有

$$
 a_\nu=
  \begin{cases}
    \omega^\nu,&\nu<\kappa,\\
    F_\nu(\kappa)=c(a_\nu),&\nu\ge\kappa.
  \end{cases}                                                     \tag{2}
$$

在第二种情形，$a_\nu$ 是 $F_\nu$ 的第一个运动点的像。特别地，$\nu$ 到了 $\kappa$ 时须改变长度的算法。

## 1　前置一段迭代

对任意 $x\in N$ 有

$$
        q_{0,\rho}(q_{0,\tau}(x))
                    =q_{0,\rho+D_\rho(\tau)}(x).                   \tag{3}
$$

这是在第一步外层图下搬运内部迭代的定义。起始测度成为第 $\rho$ 步的测度，长度成为 $D_\rho(\tau)$，输入变为 $q_{0,\rho}(x)$。在第 $\rho$ 个模型中从这里继续，按后继超幂及极限直极限归纳，得到同一迭代的尾段 $q_{\rho,\rho+D_\rho(\tau)}$。所用的都是内部超幂及内部代表。每个集合的像可在充分大秩界上取传递坍缩来计算，所以搬运不涉及对一个外在真类图作求值。由 (3) 得到 (1) 的第一式。$\star$ 结合也可直接从该式及 $D_\rho$ 保持序数加法推出。

更精确地，设 $[s,f]$ 是 [118 §1](118-veblen-iteration.md) 长度 $\tau$ 下的一项，值 $\xi<D_\tau(\alpha)$。则

$$
          D_\rho(\xi)=
               [\,(\rho\star{\cdot})[s], f\,]
                  \quad\text{在长度 }\rho\star\tau\text{ 下}.     \tag{4}
$$

因为对 $q_{0,\tau}(f)$ 可用 (3)，而第 $i$ 步的标准种子在终点的像，被送到第 $\rho+D_\rho(i)$ 步的标准种子在新终点的像。后者直接把种子的定义与随后的尾段迁移一同取像即可。这也说明 (4) 对最小支撑同样成立。这里保留函数 $f$，位置变换通常大于普通的左加 $\rho$。

## 2　共同不动点

每个函数 $g_\rho(i)=\rho\star i$ 严格递增，不降低序数，在严格递增的 $\omega$ 列的上确界处连续。连续性对 $D_\rho$ 由初等性和固定 $\omega$ 得到。
任意一个非空的集合长函数族都有任意大的共同不动点。从任一序数起，逐步取全部函数在当前点的值的上确界，取 $\omega$ 步的极限。每个函数在该极限的值既不低于它，也不超过它。这一构造在 $N$ 中作集合递归即可。因此 $a_\nu$ 均可取到。

对 $\nu$ 归纳验证第二个公式，零步即定义。若 $\nu>0$，置 $\tau=a_\nu$。由归纳假设和 (1) 第一式，对每个 $\delta<\nu$ 和任意 $\alpha$ 有

$$
                       F_\delta(D_\tau(\alpha))=D_\tau(\alpha).
$$

在 $D_\tau(\alpha)$ 以下，(4) 将 $F_\delta$ 的作用识别为位置变换 $g_{a_\delta}:\tau\to\tau$。由最小支撑，一点被所有 $F_\delta$ 固定，当且仅当它用到的位置逐点被所有 $g_{a_\delta}$ 固定。按 $\tau$ 的最小性，没有这样的非空支撑。空支撑项恰按 $\alpha$ 排列，故 $D_\tau(\alpha)$ 本身正是第 $\alpha$ 个共同不动点。这样给出了整列 $F_\nu$ 的一致定义及无界性。

同一论证还给出任意一组非零迭代长度 $R$ 的结论。令 $\sigma$ 是全部 $g_\rho\ (\rho\in R)$ 的首个共同不动点，则 $D_\sigma$ 正好枚举全部 $D_\rho\ (\rho\in R)$ 的共同不动点。对空集取 $\sigma=0$ 也成立。

## 3　长度等式

对 $\nu<\kappa$ 可用 118 及 $\tau\mapsto D_\tau(\kappa)$ 的严格递增性判断长度。
确实 $c(\tau)$ 是第 $\tau$ 个模型中一步映射的临界点，下一步严格增加，之后不降低。还有 $c(\tau)\ge\tau$。它在各个非零极限 $\tau$ 处连续，因为任一 $\xi<c(\tau)$ 都可写成 $q_{\eta,\tau}(\zeta)$ 且 $\eta<\tau,\ \zeta<c(\eta)$，这时 $\xi=\zeta$。作为各自阶段中的无限基数，每个 $c(\tau)$ 都是加法不可分序数，这一性质在各传递模型中绝对。

现在 $\nu\ge\kappa$。每个 $a_\nu$ 严格大于所有较早的 $a_\delta$，这是因为正的 $\rho$ 满足 $g_\rho(i)>i$ 对所有 $i\le\rho$ 成立。由前段结果，$a_\nu\ge\sup_{\delta<\kappa}\omega^\delta=\kappa$。对 $\delta<\nu$，从 $a_\delta+F_\delta(a_\nu)=a_\nu$ 得 $F_\delta(a_\nu)=a_\nu$。所以 $a_\nu$ 是全部较早 $F_\delta$ 在 $\kappa$ 以上的一个共同不动点。它们全部逐点固定 $\kappa$ 以下的序数，因此

$$
                  c(a_\nu)=F_\nu(\kappa)\le a_\nu\le c(a_\nu).
$$

这就是 (2)。因 $a_\nu$ 是正长度，$c(a_\nu)>\kappa$，且 $F_\nu$ 逐点固定 $\kappa$ 以下，故它也是该函数在首个运动点的值。

综上，$\tau$ 任意时的一次迭代的序数作用仍由有限支撑项表达。若要认出它是整个共同不动点集的枚举，关键是置换的是哪些位置以及是否留下非空的共同固定支撑。
