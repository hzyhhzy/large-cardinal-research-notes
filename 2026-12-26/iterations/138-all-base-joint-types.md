# 三列连同稀疏像在共同二阶域上的全部有限型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取 [136](136-all-base-common-trace.md) 或 [137](137-bounded-parameters.md) 的任一模型 $K$，记 $\gamma$ 上的共同正规迹为

$$
                   D=D_a\cap K=D_\beta\cap K=D_\eta\cap K .
$$

下面所有同色性都是对单个指定关系取得同色集，没有把整个外部超滤子当作 $K$ 的元素。

## 1. 每个有限元关系有同色大集

对每个 $n\ge1$ 及 $R\in K$，$R\subseteq[\gamma]^n$，存在 $A\in D$ 使 $[A]^n\subseteq R$ 或 $[A]^n\cap R=\varnothing$。把有限子集看成递增元组。

对 $n=1$ 直接成立。由 $n$ 到 $n+1$，对 $s\in[\gamma]^n$ 取大于 $\max s$ 的最后一个坐标截面。它是否属于 $D$ 的判定集在 $K$，由 [135 式 (1)](135-common-normal-trace.md) 或 [136 式 (4)](136-all-base-common-trace.md)。归纳取 $A_0\in D$，使判定在 $[A_0]^n$ 上相同。对每个这样的 $s$ 记 $C_s$ 为截面或其补集，统一取属于 $D$ 的一侧。对其余 $s$ 置 $C_s=\gamma$。这整族在 $K$。

由正规性

$$
         A_1=\{\delta<\gamma:(\forall s\in[\delta]^n)\
                                    \delta\in C_s\}\in D.
$$

否则在大集上按固定良序取最小反例元组，其逐坐标都回落，依次对正规性只用有限次便得一个固定反例 $s$，违背 $C_s\in D$。取 $A=A_0\cap A_1$。如此得到的颜色也就是有限 Fubini 幂 $D^n$ 的判定，因为该幂集中于 $[A]^n$。

## 2. 联合种子

记

$$
      \mathcal I_K=\{u<\mu:(\forall A\in D)\ u\in I_0(A)\}.
$$

不需要 $\mathcal I_K$ 在首次极限模型内。对每个 $R\in K$ 如第 1 节，有

$$
         R\in D^n
            \iff [\mathcal I_K]^n\subseteq I_0(R)
            \iff [\mathcal I_K]^n\cap I_0(R)\ne\varnothing .      \tag{1}
$$

事实上 $I_0(A)$ 含 $\mathcal I_K$，故只须说明它有足够多的点。由 [134 式 (2)](134-pulled-normal-pair.md)，

$$
             \{\beta_m,\zeta_m,\eta_m:m<\omega\}\subseteq\mathcal I_K .
$$

而且 $I_0(A)=B(d(A))$，因为 $d:K\to K$。故 $U_f$ 固定 $I_0(A)$，对任意严格递增的 $f:\omega\to\omega$，见 [96](96-sparse-bounded-maps.md)。每个 $J_j$ 也固定 $I_0(A)$，从而每个 $E_j$ 同样固定。于是

$$
    u\in\mathcal I_K\iff U_f(u)\in\mathcal I_K
       \iff J_j(u)\in\mathcal I_K\iff E_j(u)\in\mathcal I_K
                                  \qquad(u<\mu).                   \tag{2}
$$

各映射固定 $\mu$，因为分别固定整列、移位或最终移位 $\eta_m$ 列。由 [97](97-finite-coordinate-maps.md)，特别得到

$$
              \ell_F(\gamma_m)\in\mathcal I_K\qquad
                     (|F|=m,\ F\subseteq\omega\text{ 有限}).
$$

这里只将 $U_f$ 用于 $\zeta_m=l_m(\gamma_m)$，注意 $U_f(\gamma_m)$ 未必等于 $\gamma_m$，所用的是整张映射的**复合式** $U_f l_m=\ell_{f[m]}$。

## 3. 与共尾度谓词的区别

(1) 没有“充分晚”限制。若 $R\in K$，任意混合取自 $\beta_m,\zeta_m,\eta_m$ 及 (2) 闭包的递增有限元组，对 $I_0(R)$ 都给出同一判定。在较小的原段内还有

$$
               R\in D^n\iff J(R)(b_1,\dots,b_n)
$$

只要 $b_1<\cdots<b_n$ 从 $\{\beta,a,\eta\}$ 选取。这个版本直接由 $J(A)$ 包含三点取得。

若在原底集加上 $S\cap\gamma$ 则连一元判据也失效，由 136 第 3 节。若把关系改成首次极限模型中任意不一定是逐点像的参数，还不能单凭本节消除“充分晚”的限制。
