# 下降列各层相对于原外层的覆盖和逼近

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [08](08-all-games.md) 的设定。在外部 ZFC 宇宙中，$\theta$ 是 Vopěnka 基数，$P$ 编码完整的下降列 $M_s$。工作高度为 $V_\theta$，$E$ 及 $\delta_r$ 如 08 第 1 节。以下单用该稿的嵌入限制 (1)，不需要证明长迭代的逼近性质在极限下自动保持。

## 1. 结论

取任一 $t<\theta$，令 $W=M_t$。对任一

$$
                      \delta=\delta_r,\qquad 2\cdot t+1\le r<\theta,
$$

$W$ 相对于 $V_\theta$ 有 $\delta$-覆盖与 $\delta$-逼近。约定 $W_\alpha=W\cap V_\alpha$。称 $Y$ 在 $W$ 中小，是指 $Y\in W$ 且在 $W$ 中存在 $\xi<\delta$ 及满射 $W_\xi\to Y$。空集也算小。外层使用通常的基数小于 $\delta$。具体有

* 若 $\sigma\in V_\theta$，$\sigma\subseteq W$ 且 $|\sigma|<\delta$，则有在 $W$ 中小的 $Y$ 满足 $\sigma\subseteq Y$。
* 若 $A\in V_\theta$，$A\subseteq W$，且对每个在 $W$ 中小的 $Y$ 都有 $A\cap Y\in W$，则 $A\in W$。

若 $\delta<\mu<\theta$ 在外层不可达，则 $W_\mu$ 相对于 $V_\mu$ 同样满足两条性质。因而 [08](08-all-games.md) 中满足普遍弱准确定性的那一层也满足上述结论，合用的 $\delta$ 在 $\theta$ 中平稳。

## 2. 一个公共的小覆盖

取 $\alpha>\delta$ 足够大，再取 $\nu>\alpha+\omega$ 且 $\nu<\theta$。取保 $P$ 的初等嵌入

$$
    j:(V_\nu,\in,P\cap V_\nu)\longrightarrow
       (V_{\nu'},\in,P\cap V_{\nu'}),\qquad
           \operatorname{crit}(j)=\delta,\qquad j(\delta)>\nu.
$$

有 $\delta>t$，所以 $j(t)=t$。记

$$
                   i=j\upharpoonright W_\alpha,\qquad
                   Y=i[W_\alpha].
$$

由 08 的 (1)，$i\in W$。于是 $Y\in W$，$Y\subseteq W_{j(\alpha)}$，且由 $i$ 本身见证 $Y$ 在目标结构的 $W$ 中对 $j(\delta)$ 而言小，因 $\alpha<j(\delta)$。这里 $j(W_\alpha)=W_{j(\alpha)}$，两边通过参数 $t$ 读第 $t$ 行，计算完全在所给域和目标的秩内。$Y,i$ 的秩小于 $j(\alpha)+\omega<\nu'$。

给第一条中的 $\sigma$，取上面的 $\alpha$ 使 $\sigma\subseteq W_\alpha$。因外层选择公理和 $|\sigma|<\delta$，可在 $V_\nu$ 中用一个小于 $\delta$ 的序数枚举 $\sigma$，故 $j(\sigma)=j[\sigma]\subseteq Y$。现在在目标结构里成立的句子是「$j(\sigma)$ 有一个包含于 $W_{j(\alpha)}$、在第 $t$ 行中对 $j(\delta)$ 小的覆盖」。它可直接用谓词 $P$ 和所列参数写出。反射回原域便得到所求覆盖。实际所得覆盖可取为 $W_\alpha$ 的子集。

## 3. 先取像集交，再反演

给第二条的 $A$，取 $\alpha$ 使 $A\subseteq W_\alpha$。在原结构中有

$$
   \forall Z\subseteq W_\alpha\
   \bigl(Z\text{ 在第 }t\text{ 行中对 }\delta\text{ 小}
                       \ \Longrightarrow\ A\cap Z\in W\bigr).
$$

该句的相关满射以及交的秩都小于 $\alpha+\omega$。向目标结构传递，取 $Z=Y$，得到

$$
                         j(A)\cap Y\in W.
$$

对每个 $x\in W_\alpha$，$x\in A$ 当且仅当 $j(x)\in j(A)$。所以 $j(A)\cap Y=i[A]$。$W$ 包含 $i$，可在其内部取逆像得到 $A$。此处并未预设 $j(A)\in W$。

## 4. 到较小的外层不可达高度

若输入 $\sigma$ 或 $A$ 属于 $V_\mu$，可取 $\delta<\alpha<\mu$ 令其包含于 $W_\alpha$。第 2 节反射出的覆盖包含于 $W_\alpha$，其小满射秩低于 $\mu$。若 $A$ 只对 $W_\mu$ 的小测试集逼近，给任意在 $W$ 中小的 $Z$，取 $Z'=Z\cap W_\alpha$。$Z'$ 在 $W_\mu$ 中仍小。非空时以原满射在落到 $Z'$ 上的部分给出满射，余项取一个固定的 $Z'$ 元素即可。新函数的域和像均有低秩，故属于 $W_\mu$。于是 $A\cap Z=A\cap Z'\in W_\mu$，应用第 3 节即得。$W_\mu$ 自身是 ZF 模型，可由 $\mu$ 外层不可达和 $W$ 的 ZF 直接验证。

特别地，使用手稿 Theorem 3.8 的局部唯一性时，可将

$$
                           p=W\cap H(\delta^+)
$$

固定为参数。这里 $H(\delta^+)$ 在外层计算，任一外层不可达 $\mu>\delta$ 都包含这个参数且正确计算该 $H(\delta^+)$。若在两个相应秩里都满足该定理的唯一性条件，较低秩上的 $W_\mu$ 就可通过同一参数和当地的 $V_\mu$ 指定。所需的是同高度的唯一性，不需模型在其所有序数上自己定义自己的真值。

## 5. 更强的外层见证

同一嵌入还给出手稿 Definition 3.5 的弱 extender 模型结论。取 $\alpha$ 如上并将原域高度再提高到足以使用 $W_{\alpha+\omega}$ 的限制图。令 $D=\mathcal P_\delta^{V_\theta}(W_\alpha)$，由种子 $Y$ 定义

$$
                     \mathcal U=\{A\subseteq D:Y\in j(A)\}.
$$

它是外层的正规、细、$\delta$-完备超滤子。细性用 $j(x)\in Y$，正规性用每个 $y\in Y$ 均有形式 $j(x)$，完备性用 $j$ 固定每个小于 $\delta$ 的下标。由第 2 节，$\mathcal P_\delta^W(W_\alpha)\in\mathcal U$。由 08 的 (1)，$j\upharpoonright W_{\alpha+\omega}\in W$，可以在 $W$ 中对小样本空间的全部内部子集作上述种子测试，故 $\mathcal U\cap W\in W$。这里 $D\cap W=\mathcal P_\delta^W(W_\alpha)$，因为外部小的内部集可由第 2 节取得内部小覆盖，再经分离即内部小，反方向由 $\delta$ 外层不可达。$Y$ 的传递坍缩为 $W_\alpha$，在目标中仍为同一行的一个秩截段，故几乎所有样本的坍缩都是 $W$ 的秩截段。任意较小的 $\alpha$ 可直接把种子截到相应高度使用。

此外，对任何外部谓词 $R\subseteq V_\theta$，把 $P,R$ 一同编码应用 Vopěnka 性，所得平稳多个临界点仍属于 $E$，故除去初段后都可使用 08 的 (1)。特别地，对 $W$ 中某固定语言的一族结构，若它们的秩在 $\theta$ 内无界，即使这族由外部谓词给出，也能找到其中两个不同结构及一个属于 $W$ 的初等嵌入。取上述临界点高于语言的秩，取族中一个秩更高的结构，再令临界点的像超过该结构的秩。保谓词保证像结构在同一族中，限制图在 $W$ 中。这给出 $W$ 满足 Vopěnka 原理的公式模式，且没有在 $W$ 内假定选择公理。
