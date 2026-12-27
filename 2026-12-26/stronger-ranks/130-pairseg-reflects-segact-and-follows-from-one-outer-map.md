# 130　用一张正规测度把分歧、交换与真正的秩段反射合成一条原则

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

下面给出比 [70](70-iterated-model-lower-bound.md) 的 $\mathsf{SegAct}$ 更高一层的传递模型下界。它仍可从 [10](10-outer-measure.md) 得到。模型偏序的加强才使用 $\mathsf{Span}$。核心机制是对同一个低迹有两种高处延长。两种延长都与同一正规测度支持的一整族图交换，而且它们的相等部分恰好反推出另一张向外初等图。

## 一　原则的精确表述

在 ZF 中取封闭 $d$，令 $X=V_{d+1},\ K=\Theta(X)>d$ 正则，$H$ 为遗传 $X$ 小结构。下文暂记原则为 $\mathsf{PairSeg}(d)$。沿用 69 的 $\operatorname{Act}(d,N,B,\rho)$，特别 $\rho$ 是对**每一张**满足 $F_t\in B$ 的低图给出的复合作用。

对每个 $z\in H$，要求有以下一组资料。

1. 有小的传递 ZF 模型 $M$，包含 $X$，令 $\lambda=\Theta^M(X)$。$M$ 认为 $\lambda$ 正则，而 $\operatorname{cf}(\lambda)=\omega$ 在环境中成立。$z\in H^M$。有真实初等图

$$
          (V_{\lambda+\omega\cdot3}^{M},\in,d,\lambda,z)
                         \prec (V_{K+\omega\cdot3},\in,d,K,z),                \tag{1}
$$

   临界点为 $\lambda$，在 $H^M$ 逐点恒等。此处 $\prec$ 表示有指定的初等图，不要求按包含初等。

2. 有一批 $M$ 上的自图对组成的小表 $\mathcal P$。对每个 $y\in M,\ \xi<d,\ \zeta<\lambda$，表中某一对 $u,v:M\prec M$ 固定 $y,z,d,\lambda$，临界点同在 $(\xi,d)$ 内且相等，在 $X$ 上相同，并满足

$$
 \begin{aligned}
           &\zeta<k=u(k)<v(k)<\lambda,\qquad
             \{\beta<\lambda:u(\beta)=v(\beta)\}=k,\\
           &\{x\in M:u(x)=v(x)\}
                         =\operatorname{ran}(l),\quad
                l:M_0\prec M,\quad \operatorname{crit}(l)=k,\quad
                           l(k)=\lambda .                              \tag{2}
 \end{aligned}
$$

   $k,v(k)$ 在环境中正则，$M_0$ 传递。两图都在 $\lambda$ 的某个尾段上逐点移动。

3. 有 $\operatorname{Act}(d,N,B,\rho)$ 使

$$
 \begin{gathered}
       (M,\mathcal P,z)\in H^N,\qquad
       \lambda<\kappa=\Theta^N(X)<K,\qquad \kappa\text{ 在环境中正则},\\
       (V_{\kappa+\omega}^N,\in,d,\kappa,z)
                           \equiv(V_{K+\omega},\in,d,K,z).             \tag{3}
 \end{gathered}
$$

这里 (3) 的 $\equiv$ 只要求相同理论。$N$ 见到整张图对表，不只是看见每一对图的有限片段。

由 (3) 和 $\operatorname{Act}$ 立即有一项贯穿这三处的要求。任取 (2) 的一对图及 $y$，在 $N$ 中把 $M,y,u,v,l$ 中已有的参数作标记。实际上 $l$ 由 $M,u,v$ 唯一恢复，方法是对相等部分取传递坍缩再反向，故 $l\in N$。有首跳集属于 $B$ 的 07 族，使其每一成员 $t$ 在 $M$ 上作用为 $Q=\rho(t)\restriction M$，且

$$
                   Q u=u Q,\qquad Q v=v Q,\qquad
                   Ql=l(\rho(t)\restriction M_0).
$$

最后一式在 $N$ 内固定 $l$ 后直接得到。这样的 $B$ 在选择 $y$ 和该对图前已经确定。

## 二　传递模型下界

**定理。** 若 $\mathsf{PairSeg}(d)$，则 $\mathsf{SegAct}(d)$，并且对任意 $z\in H$，有传递 ZF 模型 $M\in H$ 包含 $z$ 且自身满足 $\mathsf{SegAct}(d)$，还可用第一节的同一个 $M$。

第一项正是 (3)。第二项使用 (1) 中的 $\omega\cdot3$ 余量。理由是 $\mathsf{SegAct}(d)$ 本身要说到 $V_{K+\omega}$ 的整个集合真值，不能仅用该秩段中的同理论假定它也反射自己的真值。

在 $V_{K+\omega\cdot3}$ 中能判定 $\mathsf{SegAct}(d)$。$K$ 的部分满射、正则性、$H$ 内对象及其小性检验所需资料都在此范围。小传递模型及其全部作用在 $K$ 以下，较小秩段和最高比较用的 $V_{K+\omega}$ 都是集合，有限元组、递归满足关系以及量化公式码的比较均有充分余量。该判定在 $M$ 内以 $\lambda$ 为上端也正确。因此由 (1) 的初等性，把已由 (3) 得到的 $\mathsf{SegAct}(d)$ 搬到 $M$ 内。这里没有沿着两个低图把各自的满足关系当成模型内的真值谓词。

同理，(1) 还能把任何在该余量内正确表述的共同低处结论传入同一座 $M$。此论证所用的额外余量是为了清楚核对集合真值。没有声称 (1) 的初等图自身也能由相同的有限余量向下反射。

## 三　从 10 直接得到上界

设 $10(d)$ 的真图为 $p:V_{d+\omega\cdot2}\prec V_{L+\omega\cdot2}$，$p(d)=L,\ D=U_p$。在 $V_L$ 中取空表模型

$$
                    W_0=L(V_{d+1},\mathscr U_d,R_d).
$$

**定理。** $W_0\models\mathsf{PairSeg}(d)$，且 $W_0$ 无临界点 $d$ 的内部短外图。

这里说明不使用 $\mathsf{Span}$ 的各步。

* 114 中的外图目标底高度现在就是 $L$。低临界点作用取 $p(t)$，其中 $t$ 由 $P(d,D)$ 对给定 $x\in X$ 的响应取得。因 $F_t\in D$，该图固定 $d$，在 $X$ 上是 $t^+$，故固定 $x$。由 113 的应用尾项，可再固定有限个给定序数。下界也先作为低标记，首跳无界使临界点超过它。除了任意外图定义域所需的余量，114 的小收集只涉及 $d$ 以上有限层。旧稿 24、25 的比较、层隔离和任意有限标记的应用尾项都可在此使用。故 114 及 122 的空表版本给出 $K=\Theta^{W_0}(X)$ 正则、无短图和固定 $W_0$ 中任给有限参数的高图。具体是由 114 第二节打包其定义，初始秩表 $R_d$ 由 $d$ 定义。
* 123 第一节现在使用空外加参数。第一种子为 $p$ 的 $d$，无需另有内嵌于 $V_L$ 的目标。该节禁止可定义共尾函数只用上一项的固定及小收集，所以 (1) 至 (2) 的同迹分歧照常成立。
* 对任意给定的有界资料，都可取足够高的 $\eta<L$ 使 $V_\eta\prec V_L$。确实，在外面用集合 $V_L$ 的满足关系，对每个较低秩段上的全部公式与参数求最小见证秩的上界。$L$ 的封闭性保证有界，迭代可数次仍有界。因而 $R=V_\eta^{W_0}\prec W_0$，可取到含 $V_{K+\omega\cdot3}^{W_0}$ 及所需表。把 124 至 128 的 $W$ 改为 $W_0$，去掉模型下标和表 $F$ 的额外参数，只保留 $R$ 本身和所给 $z$。链、相邻超幂、同迹分歧和存活树证明逐项保留。尤其 125 的关键只需 $R_d$ 的各层可隔离，128 只需对 $W_0$ 中任意一个附加闭无界集作 123 的固定。
* 取 128 给出的 $\lambda$ 足够高，使 $z\in H_\lambda$。例如在该闭无界集中递归取严格递增的可数列后取极限。令 $M=\bar R_\lambda$。$r_\lambda:M\prec R$ 把 $\lambda$ 送到 $K$，在 $H_\lambda$ 恒等。因此它在 (1) 的两个秩段间给出真正的初等图。128 给出 (2)，各条合格路径的输出合成的小表见 129 第四节。
* [129 第一节](129-one-normal-support-commuting-with-all-designated-pairs.md) 证明 (1) 至 (3) 的载体时直接用当前 $p,D$，在 $V_L$ 内取反例，不再需要该节的中间首跳 $b$。对 $z'=(M,\mathcal P,z)\in H$ 取得 (3)。由 $\lambda\in M$ 和 $M\in H^N$ 得 $\lambda<\kappa$。

这给出的 $W_0$ 在最外部是高度 $L$ 的传递集合模型。还可取足够高的 $\eta<L$ 如第三项，得到 $V_\eta^{W_0}\prec W_0$ 的传递集合模型。故 $10$ 给出 $\mathsf{PairSeg}$ 的传递模型，而 $\mathsf{PairSeg}$ 给出同一处 $\mathsf{SegAct}$ 的传递模型。

## 四　带模型偏序时保留什么

在 $\mathsf{Span}$ 的上界下，还可按 124 至 129 使 (2) 的同一对图和第一节末尾的交换式覆盖每个下标 $J$，并在所有模型间同时保留 126 的转移方块。此时小模型中的秩段初等地通向**最大模型**的相应秩段，正规支撑载体则由空表模型给出。这里没有把最大模型和空表模型在 $K+\omega$ 以上的真值混同。第三节仅用空表，故 (1) 和 (3) 的右端是同一座模型里的秩段。

这些结论提供了相对的传递模型下界。没有从中推出 $10$ 或 $\mathsf{Span}$ 的独立一致性，也没有把 $\mathsf{PairSeg}$ 宣称为强于 $10$ 的理论。
