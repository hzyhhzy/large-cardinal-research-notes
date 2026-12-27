# I1 的有界种子迭代、交模型及外在自嵌入

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在外部 ZFC 中取 I1 见证 $u^+:X\to X$，$X=V_{\lambda+1}$，$u=u^+|V_\lambda$，$\kappa_n=u^{\circ n}(\kappa_0)$ 递增共尾于 $\lambda$，其中 $\kappa_0=\operatorname{crit}u$。令

$$
  u_0=u,\quad u_{n+1}=u_n\cdot u_n,\quad
  T_n=R(u^{\circ n}),\quad M_n=L(T_n),\quad
  T_\infty=\bigcap_nT_n,\quad M_\cap=\bigcap_nM_n .
$$

这里 $R$ 是 [57](57-i1-bounded-ultrapower.md) 的有界种子生成，$M_n$ 不是前面 I0 的稀疏模型。仅在本稿中如此记。令 $b_{n,n+1}:M_n\to M_{n+1}$ 为 57 的内部有界种子超幂，作用在 $V_\lambda$ 上为 $u_n$，有限复合记为 $b_{n,m}$。

## 1. 可在每一层定义的交

有

$$
 \begin{gathered}
     M_\cap\models\mathrm{ZF},\qquad L(T_\infty)\subseteq M_\cap,
      \qquad V_{\lambda+1}^{M_\cap}=V_{\lambda+1}^{L(T_\infty)}
                        =T_\infty,\\
     b_{n,n+1}(T_\infty)=T_\infty .
 \end{gathered}                                                     \tag{1}
$$

$M_\cap$ 在每一层 $M_n$ 由参数 $u_n$ 一致定义。因为 57 的反复收缩可在 $M_n$ 里重做，低图从 $u_n$ 开始，恢复的模型正是各 $M_j$，$j\ge n$。各层递减，故尾交都是同一交。特别 $T_\infty$ 是每层内的集合，且 $b_{n,n+1}(u_n)=u_{n+1}$，得到 (1) 最后一式。

任一给定公式在 $M_\cap$ 的相对化可在每层作。分离和替代由各层获得同一集合，内部幂集也由各层的幂集取 $M_\cap$ 中的元素得到。其余 ZF 公理由传递性、含全部序数及基本运算直接验证。因 $T_\infty$ 整体在交内，而每个 $M_n$ 自己的 $V_{\lambda+1}$ 正是 $T_n$，(1) 的秩段结论随即成立。

定义 $c_n=b_{n,n+1}|M_\cap$。则

$$
     c_n:M_\cap\to M_\cap,\qquad
     c_n|L(T_\infty):L(T_\infty)\to L(T_\infty),\qquad
     c_n|T_\infty:T_\infty\to T_\infty
                                                                    \tag{2}
$$

均初等，各自在 $V_\lambda$ 上的作用是 $u_n$。直接对相对化的公式用 $b_{n,n+1}$ 初等性即可。但是

$$
                         u_n\notin T_\infty
$$

由 57 已有 $u_n\in T_n\setminus T_{n+1}$。因此 (2) 的低图就不属于交模型，不能将此陈述当作交模型内部的 I1 或 I0。各个有界的限制图在 $M_n$ 中存在。

临界列 $\vec\kappa$ 的平坦码属于 $T_\infty$，因为在 $M_n$ 中可用 $u_n$ 取到尾列，前面只差有限个序数。这里 $u_n$ 的临界列是从 $\kappa_n$ 开始的原列，仍由自应用恒等式。又 $(V_\lambda,\in)$ 的一个 $\lambda$ 枚举在 $L(T_\infty)$ 内可得，例如按下一节的对角截段作出。

## 2. 对角截段与可数选择的界限

取任意 $x\in X$，任一 $d:\omega\to\lambda$ 属于 $M_\cap$，则

$$
           \big\langle b_{0,m}(x)\cap V_{d(m)}:m<\omega\big\rangle
                                \in M_\cap .
                                                                   \tag{3}
$$

逐个固定 $n$，在 $M_n$ 中从 $b_{0,n}(x)$ 及 $u_n$ 统一计算 $m\ge n$ 的尾部，前面只差有限个 $V_\lambda$ 元素。将整列平坦编码即在 $T_\infty$ 中。用同样方式也可取 $b_{0,m}(x)$ 编码的映射的任意低秩限制，只需被保留的每一项都在 $V_\lambda$。

例如取一个双射 $e:\kappa_0\to V_{\kappa_0}$。则 $\langle b_{0,m}(e):m<\omega\rangle$ 的平坦码在 $T_\infty$，每一项给出 $\kappa_m\to V_{\kappa_m}$ 的双射。因此在 $L(T_\infty)$ 由这列得到 $V_\lambda$ 的 $\lambda$ 枚举。又对每个 $f:\omega\to\omega$，有

$$
          \big\langle u_m|V_{\kappa_{f(m)}}:m<\omega\big\rangle
                                  \in L(T_\infty).
$$

并不表示可把这样的行对任意 $f$ 的可数列表统一选成表格。否则对全部常值函数作表，就能并回每个 $u_m$。

尽管 (1) 无条件，本文不由它断言 $M_\cap$ 或 $L(T_\infty)$ 满足选择公理或其任何非平凡的依赖选择版本。也未由 $T_n\prec X$ 推出 $T_\infty\prec X$。

## 3. 与通常的 I2 迭代比较

记 $i_{n,m}:\mathcal V_n\to\mathcal V_m$ 为在外部 ZFC 中由 $u$ 导出的 Martin 延伸子的迭代，$\mathcal V_0=V$。其良基性和有限阶段在 $V_\lambda$ 上的作用见 [Andretta–Dimonte，引理 3.7 与命题 3.8](https://arxiv.org/pdf/1712.03877#page=11)。取标准有界种子表示，即下一层由前一层的像及 $V_\lambda$ 生成。令 $\lambda'=i_{0,\omega}(\lambda)$。则

$$
    V_{\lambda+1}^{\mathcal V_n}=T_n,\qquad
       \lim_{\longrightarrow}(M_n,b_{n,m})
                       =L(V_{\lambda'+1}^{\mathcal V_\omega}).
                                                                   \tag{4}
$$

有限阶段的第一式逐步证明。若 $V_{\lambda+1}^{\mathcal V_n}=T_n$，则 $M_n=L(T_n)\subseteq\mathcal V_n$，且 $i_{n,n+1}$ 与 $b_{n,n+1}$ 在 $T_n$ 的各成员上一致，由 $u_n$ 的自然延拓给出。对 $i_{n,n+1}(T_n)$ 中任何一项，可写成 $i_{n,n+1}(f)(c)$，把 $f:V_\lambda\to T_n$ 在坏输入处改到默认值。这样的函数在 $\mathcal V_n$ 中用一个 $T_n$ 成员平坦编码，所以也在 $M_n$。它的求值在两种超幂内一致。于是恰得 $b_{n,n+1}(T_n)=T_{n+1}$，即第一式。

对任意序数 $\alpha$ 有

$$
                  b_{n,n+1}(\alpha)\le i_{n,n+1}(\alpha).
$$

因为在 $M_n$ 中的所有有界种子表示，可按同一表示送进 $\mathcal V_{n+1}$ 的值，等号和隶属测试完全相同。在序数表示上得到严格递增映射，且把左侧的序数送到右侧。此处不声称两种映射在全部序数上相同。

若 $b$ 的直极限不良基，则可在递增的阶段上找到序数代表 $\alpha_{n_j}$，满足 $\alpha_{n_{j+1}}< b_{n_j,n_{j+1}}(\alpha_{n_j})$。上述不等式对有限复合仍成立，所以这也给 $\mathcal V_\omega$ 的下降列，矛盾。每个成员的前驱均有集合界，因只需各后继阶段中该代表的像的全部成员。故可以作传递坍缩。两个直极限在相应低秩段上的系统相同，坍缩后也相同，得到 (4) 的第二式。特别 $b_{0,\omega}(\lambda)=\lambda'$。若记 $Y'=V_{\lambda'}^{\mathcal V_\omega}$，还有

$$
 V_{\lambda'+1}^{\mathcal V_\omega}
     =\{b_{0,\omega}(f)(c):f:V_\lambda\to X \text{ 属于 } M_0,\
                                                c\in Y'\}.
$$

右向包含平凡。反向，每个低部元素来自有限阶段的 $T_n$，在该处用 57 的 $b_{0,n}$ 有界种子表示，再送到极限即可。

最后对每个序数 $\alpha$，$b_{n,\omega}(\alpha)$ 关于 $n$ 非增，故从某步起常值。因此

$$
                 (\forall^\infty n)\quad c_n(\alpha)=\alpha .
$$

这是逐个序数的稳定性，不是说 $b_{n,\omega}(\alpha)$ 最终必等于 $\alpha$。
