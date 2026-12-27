# 115　任意长时的精确高度，原来的外层假设可全部删除

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仅假定 d 封闭，存在一批 $q:V_d\prec V_d$，临界点在 d 中无界。令 $\lambda\ge d$ 为任意序数，$\theta_\beta(\lambda)$ 表示在 $L(V_\beta)$ 中严格大于 $\lambda$ 的最小基数。定义

$$
 \Omega_{\lambda,d}=\sup_{\beta<d}\theta_\beta(\lambda),\qquad
 H_{\lambda,d}=V_{\Omega_{\lambda,d}}\cap\bigcup_{\beta<d}L(V_\beta).
$$

在 $\lambda=d$ 处，这就是[110](110-parameter-free-bi-interpretability.zh-CN.md) 的 $\Omega_d,\mathcal H_d$。令 $c_\xi(q),N_\xi(q),h_d(\xi)$ 取[114](114-the-finite-support-construction-at-all-external-lengths.zh-CN.md) 的含义。

**定理。** 对任意给定的上述无界族，有

$$
 \boxed{\qquad
     h_d(\lambda)=\Omega_{\lambda,d}
                 =\sup_q c_{\lambda+1}(q),\qquad
     H_{\lambda,d}=\bigcup_q N_\lambda(q).
       \qquad}
\tag{1}
$$

每一张起始图给出的模型已具有同一全部高度。并且

$$
     \lambda<\Omega_{\lambda,d}<(\lambda^+)^V,\qquad
                     \operatorname{cf}^V\Omega_{\lambda,d}=d ,
\tag{2}
$$

其中 $(\lambda^+)^V$ 也表示严格大于 $\lambda$ 的最小基数。这是关于外部序数的等式，没有预设在 d 以上有任何真实秩段自图。

## 一　从任意高处取回可构造层

固定 $\beta<\operatorname{crit}(q)$，令 $C=c_{\lambda+1}(q)$。由 114 式 (1)，每个 $N_\eta(q)$ 都含实际的 $V_\beta$。其高度至少为 $\eta+1$。对任一 $x\in L(V_\beta)$，只须取充分高的 $\eta>\lambda+1$，便有 $x\in N_\eta(q)$，因为从相同传递集合出发的构造层在共同序数范围内绝对。若 $\operatorname{rank}(x)<C$，再用 114 式 (1) 退回到 $\lambda+1$ 处，得

$$
            L(V_\beta)\cap V_C
                         \subseteq N_{\lambda+1}(q)=N_\lambda(q).
\tag{3}
$$

这一步避免了假定某个较矮模型能自动算对外部 $L(V_\beta)$ 的全部低秩对象。

在 $N_\lambda(q)$ 中，C 封闭且严格大于 $\lambda$。严格大于 $\lambda$ 的最小内部基数也严格小于 C，否则可用 $\lambda$ 上良序码的序型从一个低秩集合满射到 C。对每个 $\alpha<\theta_\beta(\lambda)$，在 $L(V_\beta)$ 中有 $\lambda$ 的一个子集上的良序码表示 $\alpha$。其秩低于 C，由 (3) 也在 $N_\lambda(q)$ 内，序型绝对。故

$$
        \theta_\beta(\lambda)
          \ \le\ (\lambda^+)^{N_\lambda(q)}
                     < c_{\lambda+1}(q) < h_d(\lambda).
\tag{4}
$$

对任意 $\beta<d$ 都可取一张适用的 q。

## 二　反向包含

若 $x=[S,y]\in N_\lambda(q)$，按[104 第一节](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md) 对各个包含 S 的有限下标类型，取 $Q_f(\operatorname{rank}(y)+1)$ 以下的标签和有限转移限制。只用可数多个低秩表，它们可装入某个 $V_\gamma$，$\gamma<d$。本篇的 S 可含高于 d 的序数，但只是一个有限序数集，已在每个 $L(V_\gamma)$ 中。在 $L(V_\gamma)$ 内用 S、$\lambda$ 和那些低表取坍缩，仍得 x。若 x 是序数，其前驱可用 $\lambda$ 的有限子集和 d 以下序数编号，故

$$
                 x<\theta_\gamma(\lambda).
$$

因此 $h_d(\lambda)\le\Omega_{\lambda,d}$。结合 (4) 得 (1) 的高度等式，并有 $N_\lambda(q)\subseteq H_{\lambda,d}$。

若 $x\in H_{\lambda,d}$，取同一 $\beta<d$ 使 $x\in L(V_\beta)$ 且 $\operatorname{rank}(x)<\theta_\beta(\lambda)$。任一临界点高于 $\beta$ 的 q 都由 (3)、(4) 给出 $x\in N_\lambda(q)$，这就得到并的等式。实际上每个给定对象从某个临界点界起就出现在全部模型中。

## 三　外部大小和共尾度

只取一张 q。它的 $N_\lambda(q)$ 内所有序数都由 $\lambda$ 的有限子集与低于 d 的序数作为标签给出，故高度的外部基数至多为 $|\lambda|$。又由 114 第三节，$i_{0\lambda}[d]$ 是该高度内一条严格递增的共尾列，故真实共尾度为 d。严格下界由 (4) 给出。这证明 (2)。

## 四　回到 d 处

现在[105](105-the-canonical-union-and-its-ordinal-height.zh-CN.md) 到[113](113-a-definable-wellorder-attaining-the-height.zh-CN.md) 中关于 $\mathcal H_d$ 的相应结论可在本篇的较弱假设下使用。核对其中依赖较高秩段的步骤如下。

* 105 的并改为 (1) 的整模型并。低秩下标族的共同容纳仍用 105 第三节，长度为 d，所有有限下标和低表都属于 $V_d$。用一张临界点高于整批低码的 q，在 $N_d(q)$ 中求值并替换即得。每个 $N_d(q)$ 仍缺某些实际 $V_d$ 元素，因 $c_\omega$ 在其中正则但在外部可数共尾，这里用 114 式 (1) 在 $\omega+1$ 后保持其上的低秩计算。
* 对任意 $X\subseteq d$ 属于 $N_d(q)$，取表示 $[S,x]$。所有 $\xi>\max S$ 的 $c_\xi=[\{\xi\},c_0]$ 与它作成员比较时，有限下标型相同。所以 X 含或避开一条外部 club。这里用 $c_d=d$，证明同 110 第二节，空 S 时无下界限制。这已足以推出[107 第三节](107-coherent-local-self-embeddings-and-a-sharp-separation-obstruction.zh-CN.md) 的分离障碍。
* 107 第一节可在 $N_d(q)$ 内取 $B=V_{i_{0d}(\delta)+\omega}^{N_d(q)}$ 和 $q_d\restriction B$，其中 $\delta=c_\omega$。所需的较低 $L(V_\nu)$ 的完整固定秩段由[116 式 (2)](116-tail-iterations-and-the-next-common-closed-ordinal.zh-CN.md) 对齐。仅用本篇 (3) 不能直接超过 $c_{d+1}$。
* 110 的合法低码恰好覆盖 $\mathcal H_d$，一个方向由第二节，一个方向仍由低表秩估计。检验码时改用 $i_{b,d}:N_b(q)\prec N_d(q)$，取 $q$ 的临界点大于所有低码的秩。对所有充分大基数 $b<d$ 仍有 $c_b=b,c_d=d$，完全不需 $V_D$。因此双解释、所有初等图的唯一提升、[111](111-the-application-operation-also-lifts.zh-CN.md) 的应用公式、[112](112-the-same-underlying-set-and-the-same-elementary-maps.zh-CN.md) 的同一底集结论以及 113 的最大良序均成立。
