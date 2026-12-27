# 39　种子超滤的序数幂与 $\lambda$ 上的初段

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延续 [37](37-local-wellfoundedness-test.md)、[38](38-fixed-set-relations.md) 和根目录 [42](../main/42-tag-capacity.md)。这里的

$$
       c=m(x),\qquad
       \lambda=\Theta_{\mathrm{OD}}(\mathcal C)<\delta
$$

都在前述固定参数下计算。再使用 [35 §3](35-simultaneous-promotion.md) 所述的临界列假设。由 42 的可读性有 $\Theta(V_c)<\lambda$。事实上，每个 $\alpha<\Theta(V_c)$ 都有 $V_c$ 上的部分预良序作长度见证。把关系编码在 $V_c$ 的一个子集中，同一个公式即可取长度，给出 $\mathcal P(V_c)$ 到 $\Theta(V_c)$ 的 OD 部分满射。

## 1　超滤的序数幂

对 $W\in\mathcal W$ 定义

$$
     o(W)=\operatorname{otp}({}^xc/W),\qquad
     R_W(f)=\operatorname{rank}_{<_W}(f),\quad f:x\longrightarrow c .
$$

这里按模 $W$ 的相等取商。因为 $W$ 良基且为超滤，所得线序是良序。若 $W=W_e$，有保序嵌入

$$
                 k_e:o(W)\longrightarrow e(c),\qquad
                 k_e(R_W(f))=e(f)(x).
$$

映射良定义和严格递增都是种子超滤的直接检验。没有声称 $k_e$ 的像是初段。

例如对单个 OD 的 $W\in\mathcal W$，有 $o(W)<\lambda$。整个矩阵 $f\mapsto (R_U(f):U\in\mathcal W)$ 的值域是可读集。对 $f:x\to c$，在 $v$ 处取图 $f\cap(v\times m(v))$ 和局部的超滤表作同样计算。目标在 $x$ 处得到 $e(f)\cap(x\times c)$。这个关系在每个 $W\in\mathcal W$ 几乎处处与 $f$ 一致，因为配对的下图 $d$ 的不动点集属于 $W$，且 $e$ 固定 $c$ 以下各值。这里可以在局部非全域处补零。由 37，足够高的目标正确计算 $\mathcal W$。故任一 OD 坐标的投影给出可读集到 $o(W)$ 的 OD 满射。对非 OD 坐标不能直接这样取投影。

## 2　统一标记

按最小序数码取一张 OD 的表

$$
        \vec\pi=(\pi_\eta:\eta<\lambda),\qquad
                     \pi_\eta:\mathcal C\rightharpoonup\eta
$$

其中每项都是部分满射。用 [34](34-uniform-seed-prediction.md) 预测一个元组

$$
                    Q=(\lambda,\vec\pi,\mathcal W,\mathcal C,Z).
$$

这里 $Z$ 可为任意 OD 对象，对元组中各位置固定一种读法。每个这样的 $Q$ 都有任意高的实现 $e(F)(x)=Q$。

仅用充分高的实现，则

$$
                         \lambda<e(c)<\delta .
$$

因为配对下图 $d$ 固定 $F$，且 $e(d)$ 固定 $x$，从而固定 $Q$ 及 $\lambda$。而 $e(d)$ 的临界点是 $e(c)$，其临界列共尾于 $\delta$，在 $[e(c),\delta)$ 上没有不动点。

定义**同一张** $g:x\to c$，在 $v$ 处取 $F(v)$ 的首分量，若不是低于 $c$ 的序数则取零。于是

$$
                 e(g)(x)=\lambda,\qquad
         \gamma(W):=R_W(g)<o(W),\qquad k_e(\gamma(W))=\lambda
                   \quad(W=W_e).
$$

特别 $\gamma(W)$ 与额外目标 $Z$ 的选择无关。没有假定 $g$ 被全部 $d$ 固定，定义时用到了 $c$。

## 3　目标中的序数切点

对一张满足第 2 节要求的上图，令 $H_e$ 为所有 $e(f)(x)$ 组成的集，$f$ 取该图域内定义在 $x$ 上的一切函数。它包含 $x$、$Q$ 和每个 $C_A\in\mathcal C$。后一项用 42 的可读性。在目标段中由有限多个已知元素经下述有界操作唯一指定的对象仍属于 $H_e$。把定义转为各源函数逐点取唯一值的指令，在失败处填默认对象即可。若逐点值的秩可能在上图域高处无界，需另作处理。本篇只用有给定高界的情形，例如序数值低于 $e(c)$ 时源端可先要求低于 $c$。集合值的操作则只涉及已给集合和它们的有限打包。

于是

$$
               \boxed{H_e\cap\lambda=\gamma(W_e)\le\lambda.}    \tag{1}
$$

的确，若 $\eta\in H_e\cap\lambda$，则 $\pi_\eta$ 可取。任一 $\alpha<\eta$ 有某个 $C_A$ 使 $\pi_\eta(C_A)=\alpha$，这个 $C_A$ 本来就在 $H_e$。故交是初段。对 $H_e$ 中每个低于 $\lambda$ 的值，可把相应源函数截为 $c$ 以下的值，越界时补零。由 $k_e$ 的读法，该初段的序型即 $R_{W_e}(g)$。

### 后果

1. 对每个 $\beta<\lambda$，有任意高的见证满足 $\gamma(W_e)>\beta$。只须把 $\beta$ 放在 $Z$ 中。特别 $o(W_e)$ 在 $\lambda$ 中共尾，或者有个 $o(W_e)>\lambda$。这里并未得到所有这些超滤中的某个为 OD。
2. 若给定 $\mathcal C$ 上的任意可读标签 $z$ 和一个指定的 OD 函数 $L:\lambda^n\times\mathcal C\to\lambda$，可将 $L$ 放入 $Z$。那么对该目标的每个充分高实现，$\gamma(W_e)$ 在各 $\vec\alpha<\gamma(W_e)$ 及任意 $z\in\mathcal C$ 上对 $L$ 闭合。也可让 $z$ 取另一预定可读集的任意成员，并在 $Z$ 中附上定义域。
3. 给 $\lambda$ 任意 OD 的可数语言结构，将其按公式号排列的最小序数见证函数表置入 $Z$。因为 $\omega< c$ 且有限元组可打包，(1) 和 Tarski–Vaught 判据给出相应的初等初段。若进一步给一个 OD 的 club $K\subseteq\lambda$，可同时加入下一点函数，并保证 $\gamma(W_e)$ 是非零极限序数。一旦 $\gamma(W_e)<\lambda$，便属于 $K$。所以除非有 $\gamma(W_e)=\lambda$，所实现的切点遇到每个 OD 的 club。不由此推出每个切点在 HOD 正则，$\gamma(W_e)$ 自身未必可在 $H_e$ 中使用。

## 4　大高度纤维的交会稳定

仍令 $g$ 为上文固定的函数。对 $\beta<\lambda$，取

$$
        S_\beta=\{W\in\mathcal W:\gamma(W)>\beta\},\qquad
        D_\beta=\bigcap S_\beta.
$$

这些 $S_\beta$ 都非空。递增的 $D_\beta$ 在某个 $\beta_*<\lambda$ 后不再改变。否则以最小的严格增长处递归，可取 OD 的 $\lambda$ 长严格递增子序列，在极限阶段利用 $\lambda$ 在 HOD 中正则。相邻差别均由某个 $C_A$ 指出，并且各层不复用同一个标签，给出 $\mathcal C$ 到 $\lambda$ 的 OD 部分满射，矛盾。

所以若 $W\in S_{\beta_*}$，则对任意 $A\in W$、任意 $\beta<\lambda$，有一个 $W'\in S_\beta$ 也含 $A$。若没有，则 $x\setminus A$ 落在稳定交中，矛盾。有限个 $A$ 可先取交。

更一般地，若 $\mathcal Z$ 可读且 $B\subseteq\mathcal W\times\mathcal Z$ 为 OD，则所有

$$
            \{\gamma(W):W\in\mathcal W,\ (W,z)\in B\}
                \qquad(z\in\mathcal Z)
$$

之中有界于 $\lambda$ 的那些有共同的严格上界小于 $\lambda$。否则由这些上确界的值域在 HOD 中共尾，取递增枚举的反函数，得到 $\mathcal Z$ 到 $\lambda$ 的 OD 部分满射。

这仍允许不同的高纤维在标签上互相逼近。尤其，若要以 (1) 推出 $o(W)\ge\lambda$，必须保证固定一个 $W$，或另外证明上节所需的切点等于 $\lambda$。单靠 $D_\beta$ 的稳定尚不能把全部 $S_\beta$ 的交当作非空。
