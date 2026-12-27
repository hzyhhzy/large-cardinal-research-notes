# 把任意高处的挑战反射到较低的图

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

下面是对[图规则](arrow.zh-CN.md)的实质加强。第一项只用两个公认概念。第二项有一个单独的反射式子，会给出一整个模型。背景均为 ZF。相容性未知，尤其这里不预设单个 Berkeley 基数一定相容。

## 1　第一项

取一个同时为 **club Berkeley** 和 **shrewd** 的基数 $\delta$，并要求有一个高于它的宇宙 $V_\lambda$。

这里 club Berkeley 要求 $\delta$ 正则不可数，并且对每个传递集 $M\ni\delta$ 及每个闭无界 $C\subseteq\delta$，有初等 $j:M\to M$，$\operatorname{crit}(j)\in C$。若要另行固定参数，在足够高的秩段里把它们用传递集标记，再按满足关系限制即可。

shrewd 取 Rathjen 的原定义，见 [Lücke，Definition 1.2](https://arxiv.org/pdf/2107.12722#page=2)。对任意公式 $\varphi$、$\eta>\delta$、$A\subseteq V_\delta$，有

$$
V_\eta\models\varphi(A,\delta)
\quad\Longrightarrow\quad
\exists \kappa<\theta<\delta\quad
V_\theta\models\varphi(A\cap V_\kappa,\kappa).
$$

我们直接在 ZF 使用这个公式。没有用选择公理下与其他大基数的等价定理。公式量词可以在 ZF 内对集合结构的满足关系作单一陈述。[宇宙](worlds.zh-CN.md)指 Grothendieck 宇宙，具体包含 $\omega$，对幂集、无序对、并以及从任一内部集合到宇宙的任意函数取值域都封闭。

第一项上的 shrewd 不是单纯用来排一个更长的迭代下标。它把任意一个外部判定转变为较低模型内的判定，且所有低参数都能同时保留。

## 2　一个较弱的独立候选

沿用 [图规则](arrow.zh-CN.md)。$\kappa\Rightarrow\nu$ 意味着 $\kappa$ 正则不可数、$V_\nu$ 为宇宙、$\kappa\le\nu$，对于顶点集 $V_\nu$ 上的任意有向图和任意闭无界 $C\subseteq\kappa$，有一个保边单射使其最先移动的序数在 $C$ 里。

以 $R(\delta)$ 表示 $\delta$ 为正则不可数基数且以下式子成立。对每个公式 $\varphi$、$\eta>\delta$、$A\subseteq V_\delta$，

$$
V_\eta\models\varphi(A,\delta)
\quad\Longrightarrow\quad
\exists\kappa<\theta<\nu<\delta\quad
\left(
\kappa\Rightarrow\nu\
\land\
V_\theta\models\varphi(A\cap V_\kappa,\kappa)
\right).
$$

增加的要求只有反射下来的两层之上还要有一次图规则。这里对 $\delta$ 本身没有要求任何图或嵌入。

**定理一。** $R(\delta)$ 蕴涵 $\delta$ 是 shrewd 且 club Berkeley。

shrewd 直接成立。若 $\delta$ 不是 club Berkeley，取真实的反例 $M,C$。在充分高的极限秩段中加入 $\delta$ 后，以下一个公式为真。它说每个序数之后还有更大的序数，并且有传递集包含指定基数，有该基数上的闭无界集，二者一起见证 club Berkeley 失败。可用通常的公式码和有限赋值表示初等性。

反射后有 $\kappa<\theta<\nu<\delta$，$\theta$ 为极限，$V_\theta$ 有同类反例。但由 $\kappa\Rightarrow\nu$，$V_\nu$ 里 $\kappa$ 是 club Berkeley。在 $V_\nu$ 对这对反例取得的自嵌入已经在 $V_\theta$，因为它是低秩集合上一个二元关系。集合结构的初等性在这里绝对。需要小心的是满足关系的秩界。可对每个公式分别用包含其有限个子公式的真值表，全部有限赋值均由指定集合的有限元组编码。用扁平的有限函数图作元组时，这些真值表在指定集合的秩以上留固定有限余量即可。因此 $V_\theta$ 自己就看见这张自图，矛盾。

**定理二。** 第一项的 $\delta,\lambda$ 给出

$$
V_\lambda\models\mathrm{ZF}+R(\delta).
$$

从全局 club Berkeley 可得 $\delta\Rightarrow\lambda$。任给 $\eta<\lambda$、$\varphi,A$ 满足前件，在足够高的 $V_\gamma$ 里考虑以下一个句子，唯二参数为 $A,\delta$。

> 有 $\theta,\nu$，$\delta<\theta<\nu$，满足 $\delta\Rightarrow\nu$ 且 $V_\theta\models\varphi(A,\delta)$。

用 $\eta,\lambda$ 见证。为确保反射后检查图规则绝对，可在句子中要求在 $\nu$ 以上还存在 $\nu+\omega$，并要求存在所用的从零到 $\nu+\omega$ 的累积层级。真实的初始层级由传递性和各层全幂集绝对确定。图、保边单射以及宇宙封闭需要检查的函数全在这段有限余量之内。沿 $\delta$ 的 shrewd 性反射，得到 $\kappa<\theta<\nu<\delta$ 的真实见证，故全在 $V_\lambda$ 中。这里允许 $\varphi$ 是输入的公式码。只需反射一个固定的检验公式，把码与 $A$ 合成一个参数即可。反射式子同时要求新的基数不可数，码不会被截断。

两个定理说明第一项给出一个含有全局 shrewd club Berkeley 且有额外反射限制的传递模型。没有宣称仅凭 $R(\delta)$ 一定能在 $\delta$ 上面找到宇宙。

## 3　反射一次可以携带整张真值表

$R(\delta)$ 还等价于下面这个形式。对任意 $\eta>\delta$ 和 $a\in V_\eta$，存在 $\kappa<\theta<\nu<\delta$ 和 $b\in V_\theta$，使 $\kappa\Rightarrow\nu$ 且

$$
(V_\theta,\in,\kappa,b)\equiv_{V_\kappa}(V_\eta,\in,\delta,a).
$$

右下标表示对所有有限公式及所有 $V_\kappa$ 中的有限参数元组，左右真值相同。这里 $\kappa$ 和 $\delta$ 是两边相应的标记。

正向令 $A\subseteq V_\delta$ 记录全部 $(m,\bar x)$ 的真值，其中 $m$ 是公式码，$\bar x$ 来自 $V_\delta$，两个给定常元自动补入。在 $\eta$ 以上充分高处反射“存在某个秩段和其中的一个参数，给定的表恰是它的整张低参数真值表”。仍保留第 2 节的技术余量，且要求该秩段的高度严格大于标记。反射到的 $\kappa$ 不可数且为极限，故 $A\cap V_\kappa$ 保留的恰是全部低参数真值。所得即所求。

反向不必在 $V_{\delta+1}$ 中定义任意高的层级。将 $V_\eta,A,\eta$ 合成一个参数，以充分高的秩段为右侧结构，并要求其中有从零到 $\eta+\omega$ 的累积层级。由图式，较低结构里的三个对应对象是某个 $V_{\eta'}$、$b'$ 和 $\eta'$，$\kappa<\eta'<\nu$。它检验 $b'\subseteq V_\kappa$，并且对每个 $x\in V_\kappa$ 都有 $x\in b'\iff x\in A$。故 $b'=A\cap V_\kappa$，相对化到两边给出的秩段便得到 $R(\delta)$ 的原式。

还可在选点时让 $\kappa$ 落在任意指定闭无界 $C\subseteq\delta$。将 $C$ 一起记录，低端必须看到 $C\cap\kappa$ 在 $\kappa$ 中无界，所以 $\kappa\in C$。

## 4　一个真正的间隔

若有第一项，那么有平稳多个 $\kappa<\delta$，存在 $\kappa<\nu<\delta$ 使得

$$
\kappa\Rightarrow\nu,\qquad V_\nu\models\mathrm{ZF}+R(\kappa).
$$

证明是在高处同时记录 $\delta\Rightarrow\lambda$、$V_\lambda\models R(\delta)$ 及任意指定的闭无界参数，沿 shrewd 一次反射。真实的 $\nu$ 是宇宙，因此 $V_\nu$ 确实满足 ZF。这个论证可在第一项里直接给出相应的算术一致性结论。

这些 $\kappa$ 在各自的小模型里都有完整的 club Berkeley 性。到了外界，它们全部失去全局的 Berkeley 性，因为外界已有 $\delta$，而 [ZF 排斥两个 Berkeley](../proof-drafts/Proof.md)。这一点也划出了非常明确的边界。第 3 节不能加强成存在一张

$$
e:V_{\kappa+1}\to V_{\delta+1},\qquad \operatorname{crit}(e)=\kappa
$$

的初等嵌入。否则 $\kappa\Rightarrow\nu$ 给出的局部自图已足以在 $V_{\kappa+\omega}$ 通过可数检测，矛盾。仅有相同低参数的所有真值，只能把两边从低参数和两个标记唯一可定义的部分一一对应。把整个 $V_{\kappa+1}$ 的元素一起当作低参数也不行。

## 5　下一步的实际问题

第一项的相容性问题已缩成一个交集问题。一个 club Berkeley 基数能不能同时是 shrewd，并且其上还有一个宇宙？若这个交集能直接被排除，则还可检查较弱的 $R(\delta)$ 是否必然同样失败。不能由“shrewd 在选择公理背景下比 Berkeley 弱”推断这个交集自动成立。
