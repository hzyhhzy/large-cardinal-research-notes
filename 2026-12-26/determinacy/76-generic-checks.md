# 第 74、75 稿的文献范围和证明自检

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> 本文涉及单参数泛型嵌入猜想。论证仍待独立核对，参见 [核查要点](76-generic-checks.md)。

## 1. 原文问题与已见结论

[Larson–Sargsyan–Wilson 的正式发表版，Remark 9.7](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/model-of-the-axiom-of-determinacy-in-which-every-set-of-reals-is-universally-baire/B951C0235229156BE16D5F746C408AE8) 和 [预印本第 35 页](https://arxiv.org/pdf/2502.20510#page=35) 连续提出两个问题。第一个是对所有实数集均为普遍 Baire 的 $\mathrm{AD}^+$ 模型，投影能否与强迫解释交换。第二个把同样假设用于固定的一项实数集 $A$，要求两次扩张中有携带该谓词的 $L(A,\mathbb R)$ 初等嵌入。第 74、75 稿分别处理这两步，第二步需要额外证明大范围项上的外部良基性。

另有三项容易混淆的结果。

* [同文引言第 3 页](https://arxiv.org/pdf/2502.20510#page=3) 已记载在 ZF、DC、$\mathrm{AD}^+$ 及 $\omega_1$ 超紧下，每个实数集均普遍 Baire。[73](73-universal-baireness.md) 的直接树证明给出一条不同的推导，不能仅据此把其强假设下的推论列成新结论。
* [Müller 的一致性强度结果](https://www.sciencedirect.com/science/article/pii/S0001870825004463) 处理的是 AD 加所有实数集普遍 Baire 与一个同时为 Woodin 极限和强基数极限的基数之间的强度关系。此处的双重强迫结论是模型内的传递命题。
* 从真类大基数导出单个 $A$ 的相应嵌入已有结果，见 [Gödel’s program in set theory，Theorem 3.6](https://link.springer.com/article/10.1007/s00605-025-02086-x)。[Sargsyan–Trang 关于 Sealing 的工作](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/exact-consistency-strength-of-the-generic-absoluteness-for-the-universally-baire-sets/73F3D4EB8E179062E423BD48672F03D5) 则涉及各个扩张中全部普遍 Baire 集组成的集合。第 75 稿没有将任一新内模型的第二阶参数认作外层的全部普遍 Baire 集。

已查正式版及其所列引用、arXiv 文本检索、[Larson 的论文](https://paulblarson.github.io/papers.html)与[预印本目录](https://paulblarson.github.io/preprints.html)、[Sargsyan 的论文目录](https://grigorsarg.github.io/publications/)、[Wilson 的论文目录](https://webapps.math.uci.edu/~twilson/)。在可检索范围内尚未定位到直接证明该条原假设猜想的后续论文。部分目录明显滞后，正式版所列引用也不穷尽预印本。此项不证明优先权，也不构成独立同行核验。

## 2. 五个自检点

1. **对树的可数选择。** 每个具有序数辅助字母的非空截面可沿仍有分支的最小字母逐次求出分支。对地面可数列的关系先合为一个谓词，再取一对树即可。对任意下标的原子关系，不可在没有全 DC 时直接把任意大的一族不同树视为良序字母。第 74 稿用 Wadge 规约使它们只引用同一正树。
2. **存在量词。** 最小序数码 $e(\vec r)$ 在 $L(A,R)$ 中算。见证的实数部分不要求由 $L(A,R)$ 一致选出。它在新模型中由实数投影得到，并作为项的额外实数输入。若把整份外部统一化函数当作地面函数项，可能并不属于这个构造模型。
3. **良基性。** 只排除下降 $\omega$ 列不足以检验无 DC 模型中的良基性。第 74 稿用任一无极小元的非空子集，构造地面良基树在扩张中的非空无终点子树。每次延长只固定一组有限见证。地面构造秩时只需 $\mathrm{DC}_{\mathbb R}$，因为各段的下标由某个序数乘实数满射。
4. **传递坍缩。** 把前驱项的函数在过高的值处改为空集，证明每个非零极限秩段的商在完整项关系下向下封闭。这样小段之间才可用坍缩唯一性衔接。直接取任意小段，若不含某个真正前驱，即使内部坍缩存在也不能按同一元素拼合。
5. **地面可定义性。** 只需旧实数集 $R$、旧 $A$ 和两份解释表，就能在最后一次扩张重建两边的项关系。也可用单个不可从 $A$ 及实数作相对序数定义的 $B$，加它在各扩张中的解释，统一计算所有原子谓词。每个有界商的集合结构来自固定 $L(A,R)$ 及这些集合参数，坍缩在进一步扩张中绝对。初等性对各个固定公式证明，不需要一个真类规模的真理谓词。

## 3. 一条可用的加强

[Ikegami–Trang，Theorem 2 与 Remark 1](https://sites.math.unt.edu/~ntrang/omega1spct.pdf#page=3) 说明在 $\omega_1$ 超紧时所有 Suslin 实数集的补仍为 Suslin。故在 ZF、DC、普遍弱准确定性下，[73 式 (1)](73-universal-baireness.md) 可简化为

$$
                   \mathrm{uB}=\{\text{全部 Suslin 实数集}\}.
$$

这里只用普遍弱准确定性给出 $\omega_1$ 对任意集合的正规细可数完备测度及 AD。要使这仍等于**所有**实数集，还需进一步论证或另加假设。
