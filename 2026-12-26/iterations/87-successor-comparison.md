# 把有界种子比较推进到后继基数及下一次极限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [57](57-i1-bounded-ultrapower.md)、[84](84-two-base-recovery.md) 的一般 I1 环境。令 $Y=V_\mu$、$X=V_{\mu+1}$、$B(u)=[u^+[X]]_Y$、$\nu=(\mu^+)^{L(X)}$。$u$ 指临界列共尾于 $\mu$ 的 I1 低图。$b_u:L(X)\to L(B(u))$ 是其有界种子映射。以下不要求高层真提升。

## 1. 序数比较

有

$$
                  b_u(\nu)=\nu,\qquad
                b_u(\alpha)=\operatorname{ot}(u^+(W))
                                    \quad(\alpha<\nu),
                                                                    \tag{1}
$$

其中 $W\in X$ 用 $\mu$ 的某个子集上的良序表示 $\alpha$。先把二元关系平坦编码，解码时使用相同定义。因为 $b_u(\mu)=\mu$ 且目标为源的内模型，$b_u(\nu)\le\nu$，另一向由序数不降低。其余是初等性和良序型绝对性。

有

$$
            B(p)\subseteq B(q)\quad\Longrightarrow\quad
                (\forall\alpha<\nu)\ b_p(\alpha)\ge b_q(\alpha).
                                                                    \tag{2}
$$

若失败，在 $L(X)$ 中取所有这类反例的最小输入 $\alpha$。如 84 §1，置 $u=p\cdot p,\ w=p\cdot q$。则 $u,w\in B(q)$，在 $L(B(q))$ 中仍是 I1 低图并有内部底集包含 $B(u)\subseteq B(w)$。

取 $W\in X$ 编码 $\alpha$。则 $p^+(W)\in B(q)$，编码 $\beta=b_p(\alpha)$。在 $L(B(q))$ 中以此码计算两图的序数作用，所得为

$$
 \begin{aligned}
        b_u^{L(B(q))}(\beta)
          &=\operatorname{ot}(u^+(p^+(W)))=b_p(b_p(\alpha)),\\
        b_w^{L(B(q))}(\beta)
          &=\operatorname{ot}(w^+(p^+(W)))=b_p(b_q(\alpha)).
 \end{aligned}
$$

使用的是 $u^+p^+=p^+p^+$、$w^+p^+=p^+q^+$ 及 (1)。右侧第一项严格小于第二项，而 $\beta<b_q(\alpha)$。沿 $b_q$ 反映，得小于 $\alpha$ 的违例，矛盾。

在此证明中，两边模型对 $\mu$ 上的全部良序并不相同。只需一张同时在较小底集内的具体良序 $p^+(W)$。

## 2. 用下一次极限读出值域

设 $k$ 为一张 I1 低图，$k_0=k$，$k_{i+1}=k_i\cdot k_i$。假设序数系统

$$
                \mu\xrightarrow{k_0}\mu\xrightarrow{k_1}\mu
                                \xrightarrow{k_2}\cdots
$$

的直极限良基。这个条件在外部 ZFC 的一般 I1 情形由 [62 §3](62-i1-intersection.md) 的 Martin 延伸子迭代给出，在首次极限 $P$ 中 $k=J_\omega|Y$ 时由真正的下一轮迭代给出。直接以 $\omega\times\mu$ 的商表示该极限，序型 $\bar\mu<\nu$。写 $s_i:\mu\to\bar\mu$ 为第 $i$ 阶段到极限的映射，$s=s_0$。它们均在 $L(X)$ 中。取任意 $u$ 满足

$$
                           u\cdot k=k_m.
$$

由 $b_u(k_i)=k_{m+i}$，其像直极限就是同一系统的第 $m$ 个尾部。各转移映射的序数部分没有改变。该尾系统在 $L(B(u))$ 中有同一个真实坍缩，故

$$
                   b_u(s)=s_m,\qquad
                  b_u(s(\xi))=s_m(u(\xi))\quad(\xi<\mu).
                                                                    \tag{3}
$$

另有 $s_m\circ k^m=s$，因为 $k_{m-1}\circ\cdots\circ k_0=k^m$ 为普通复合。

**定理。** 设 $m\ge1$，$p\cdot p=k^m$，$p\cdot k=k_m$，$q\cdot q=k^l$，$q\cdot k=k_l$，$l\ge1$。以下等价。

$$
 \begin{array}{rl}
  \mathrm{(a)} & B(p)\subseteq B(q),\\
  \mathrm{(b)} & (\forall\alpha<\nu)\ b_p(\alpha)\ge b_q(\alpha),\\
  \mathrm{(c)} & p[\mu]\subseteq q[\mu],\\
  \mathrm{(d)} & p[Y]\subseteq q[Y],\\
  \mathrm{(e)} & p^+[X]\subseteq q^+[X].
 \end{array}                                                        \tag{4}
$$

(a) 到 (b) 即 (2)。给 $\xi\in p[\mu]$，有 $p(\xi)=k^m(\xi)$。所以由 (3)，

$$
                   b_p(s(\xi))=s_m(k^m(\xi))=s(\xi).
$$

因此 (b) 迫使 $b_q(s(\xi))=s(\xi)$。由 $q\cdot k=k_l$ 及 (3)，$s_l(q(\xi))=s_l(k^l(\xi))$，消去 $s_l$ 得 $q(\xi)=k^l(\xi)$。

对一切 $z\in X$ 有低秩等化子公式

$$
               q^+(z)=(k^l)^+(z)\quad\Longleftrightarrow\quad
                              z\in q^+[X] .
                                                                    \tag{5}
$$

确实，由 $q^+$ 的初等性，$z\in\operatorname{ran}q^+$ 等价于 $q^+(z)\in\operatorname{ran}(k^l)^+$，因 $q^+(q)=k^l$ 且正延拓求值是 $X$ 上的一阶操作。若两边的像相等，用 $z$ 作为后一个断言的原像即可。反向用应用恒等式。故 $\xi\in q[\mu]$，证明 (c)。

从 (c) 有 $q\circ p=k^l\circ p$ 作用于 $\mu$ 以下序数。两复合对 $k$ 的应用均为 $k_{m+l}$，且临界列共尾，因为普通复合逐点不小于各因子，临界点是两因子的较小临界点。由 [26 §1](26-common-application.md) 两复合在 $Y$ 上相同。再由 (5) 得 (d)。两复合在 $Y$ 上相同也使其正延拓相同，故由 (5) 得 (e)。最后 (e) 直接给 (a)。

若只要求 (a) 推出 (c)，无需引用 26。在同一平方时 $m=l=1$，(4) 及 [26 §2](26-common-application.md) 的局部 Kunen 论证也给出 [82](82-square-root-rigidity.md) 的同方根刚性。82 本身无需本节的良基性假设。
