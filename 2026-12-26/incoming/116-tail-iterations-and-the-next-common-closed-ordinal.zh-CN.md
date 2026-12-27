# 116　从中途重算所有尾段，所得高度是共同封闭点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇前两节只用[114](114-the-finite-support-construction-at-all-external-lengths.zh-CN.md) 的一张 $q:V_d\prec V_d$。记 $h(\lambda)=h_d(\lambda)$。

## 一　尾段与包含

对任意序数 $\lambda,\xi$，从 $(N_\lambda,q_\lambda)$ 重新作长度 $\xi$ 的有限下标系统，所得结构正是 $(N_{\lambda+\xi},q_{\lambda+\xi})$。给定 $\xi$ 中 m 个位置以及标签 $x\in N_\lambda$，先把 x 看作 $N_{\lambda+m}=N_\lambda$ 的元素，再用严格增映射把 $\lambda$ 逐点不动，最后 m 个位置送到给定的尾部位置。其诱导图给出所需的表示。

核对转移时只需看新添一个位置。在 $\lambda+m$ 的尾部跳过第 i 个位置，诱导图正是 $q_{\lambda+i}$。具体地，在 $\lambda$ 中用有限支持 S 表示对象，再添上全部 m 个尾部位置。添上末项时若保持原来的标签，代表仍是同一底模型里的原对象，这与[96 第二节](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的后继识别相同。跳过 i 而把表示补到所有新位置时，标签由 $q_{|S|+i}$ 作用，正给出 $q_{\lambda+i}$ 的值。一般包含分解为有限次添位。任一有限支持都可分成 $\lambda$ 内的部分和尾部部分，故如此得到的表示既满且保持反映所有比较。

若 $\lambda\le\eta<h(\lambda)$，取 $\lambda+\xi=\eta$，则 $\xi\in N_\lambda$。尾段系统的每个对象都在 $N_\lambda$ 内。这里是说**坍缩后的每个值**都属于该模型。证明时给定表示及其在 $N_\lambda$ 中的标签，用[104 第一节](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md) 的办法在 $N_\lambda$ 中组成相应的秩界表、全部有限类型转移限制及有界比较关系。表存在是因为 $(N_\lambda,\in,q_\lambda)$ 满足带谓词分离和替换，这两条沿 96 式 (1) 的初等图传来。该集合关系在外部良基，内部坍缩也就是真实的坍缩。故

$$
       \boxed{\quad \lambda\le\eta<h(\lambda)
                   \ \Longrightarrow\
               N_\eta\subseteq N_\lambda,\qquad
                            h(\eta)=h(\lambda).\quad}
\tag{1}
$$

高度的反向不等式来自 $i_{\lambda\eta}$ 在序数上不减。这里并未要求模型的高度在外部正则。

## 二　外部构造层计算到全部高度

给定 $\beta<\operatorname{crit}(q)$。在任意长度 $\lambda$，

$$
        \boxed{\qquad
        L(V_\beta)^{N_\lambda}=L(V_\beta)\cap V_{h(\lambda)} .
                    \qquad}
\tag{2}
$$

先证右边每个 x 属于 $N_\lambda$。取 $\lambda<\eta<h(\lambda)$，使 $\operatorname{rank}(x)<\eta$。由[115 式 (3)](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md) 的相同证明，x 属于 $N_\eta$，再用 (1)。这一步实际只用一张 q，对 $\lambda<d$ 也适用。

为证明 x 在该模型中也被认作可构造，令 $H=h(\lambda)$。由 (1) 与 $c_\eta\ge\eta$，

$$
                              c_H=H .
\tag{3}
$$

于是 H 在 $N_H$ 中封闭。对任意 $\beta<\operatorname{crit}(q)$，H 在外部的 $L(V_\beta)$ 中也封闭。若有来自某个 $V_\alpha^{L(V_\beta)}$ 子集到 H 的无界函数，$\alpha<H$，该函数的秩至多为 H 加有限层，低于 $c_{H+1}$。同 115 式 (3)，它会在 $N_H$ 中给出反例。

现在把[104 第三节](104-a-low-diagram-and-absoluteness-for-relative-constructibility.zh-CN.md) 的凝聚证明放到 $L(V_\beta)$ 内，以 H 作封闭高度。该模型的 $V_\beta$ 与实际相同。故 $L(V_\beta)$ 的每个秩低于 H 的对象都已在 H 以下的构造层中。各层在 $N_\lambda$ 与外部一致，就得 (2)。因此 115 中对[107 第一节](107-coherent-local-self-embeddings-and-a-sharp-separation-obstruction.zh-CN.md) 所需的整个固定秩段都可以使用，无须限制在首个移动区间。

## 三　共同封闭点的精确识别

再假定临界点在 d 中无界。由[115](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md)，对每个 $\lambda\ge d$，

$$
                 H=h(\lambda)=\sup_{\beta<d}
                           (\lambda^+)^{L(V_\beta)} .
$$

由第二节，H 在每个 $L(V_\beta)$ 中都封闭。另一方面，任意严格大于 $\lambda$ 且在每个 $L(V_\beta)$ 都是基数的序数，必至少为 H。于是

$$
 \boxed{\quad
   H\text{ 是 }\lambda\text{ 之后所有 }L(V_\beta),\ \beta<d,\
     \text{ 的第一个共同基数，也是第一个共同封闭点。}
   \quad}
\tag{4}
$$

它在外部与 $\lambda$ 等势，真实共尾度为 d。每个大于 d 的共同基数即使不直接形如某个 $h(\lambda)$，也必对所有较小的 $h(\lambda)$ 封闭。下一篇再刻画极限处的情形。
