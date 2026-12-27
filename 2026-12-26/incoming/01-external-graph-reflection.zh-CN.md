# 01　高处的一张测度可以同时反射所有入射图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

背景为 ZF。这里给出一个一般反射引理及其对 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md) 和 [旧稿 08](../principles/08-indiscernible-cuts.md) 的应用。后者为假设下的定理，并非相容性证明。全程不取外部见证的选择函数，不要求目标的共尾度大于 ω。

## 1　外部谓词见证

设 γ 是无限极限，$U$ 是 $\mathcal P(V_\gamma)$ 上的超滤。对样本 $M\subseteq V_\gamma$ 假设以下条件。

* 每个固定 $y\in V_\gamma$ 几乎处处属于 $M$。
* 任意关系 $R(M,y)$ 若几乎处处有 $y\in M$ 满足，就有单个常数 $y$ 几乎处处属于 $M$ 且满足。
* 几乎处处 $V_\omega\subseteq M$，且 $(M,\in)$ 的传递坍缩是完整的 $V_{\sigma_M}$，坍缩图记为 $c_M$。

这正是 [04 的样本](../principles/04-arbitrary-ranks.md) 已给出的性质。第二条是对多值关系的正规性。

给定有限个外部谓词 $\vec B$ 在 $V_\gamma$ 上，令 $\bar B^M$ 为其在 $M$ 上的迹再经坍缩搬运所得的谓词。任取一阶公式 $\varphi$，允许另有有限个谓词变量 $\vec X$。对固定的参数元组 $\vec a$ 若有

$$
 \forall x\in V_\gamma\quad\exists\vec X\subseteq V_\gamma\qquad
 (V_\gamma,\in,\vec B,\vec X)\models\varphi(x,\vec a),
 \tag{1}
$$

则几乎处处

$$
 \forall x'\in V_{\sigma_M}\quad\exists\vec X'\subseteq V_{\sigma_M}\qquad
 (V_{\sigma_M},\in,\bar{\vec B}^{\,M},\vec X')
       \models\varphi(x',c_M(\vec a)).
 \tag{2}
$$

关系可用元组编码，参数逐坐标搬运。公式也允许输入限于一个一阶可定义的子域。

**证明。** 对任意固定的有限个外部谓词，几乎处处 $M$ 是展开结构的初等子结构。对任一存在公式，若有坏参数组，则逐坐标用第二条将该组固定，再用第一条放入一个真实见证，矛盾。全部公式可同时处理。给定可数个大事件若交不大，取最早失效下标，利用 $V_\omega\subseteq M$ 和第二条固定该下标即矛盾。

若 (2) 在大事件上失败，利用第二条固定一个 $x\in M$，使 $c_M(x)$ 在大事件上为失败输入。此时只对这个 $x$ 用 (1) 取一组见证 $\vec X$。对这一固定展开，应用上一段初等子结构结论。$\vec X$ 的迹经坍缩即给出 (2) 对 $c_M(x)$ 的见证，矛盾。证毕。

这里没有假设 $X$ 本身属于 $V_\gamma$ 或 $M$。尤其不需固定高处图的整个定义域包含于 $M$。也未证明带否定的任意二阶断言的反射。

## 2　Q 在所有共尾度都向较低的底和目标同时反射

假定 $Q(\theta,\gamma)$，且有如上的 $U$，几乎处处 $\sigma_M<\theta$。令 $\rho_M=c_M(\theta)$。则

$$
                      Q(\rho_M,\sigma_M)\quad\text{几乎处处成立。}
 \tag{3}
$$

确实，对 $x=(A,H)$，$A\subseteq V_\theta$，$H$ 是 θ 上的 club，Q 的一次见证图

$$
 f:V_\tau\longrightarrow V_\gamma,\quad
 f(\delta)=\theta,\quad
 f[\delta]\subseteq\delta,\quad
 f(A\cap V_\delta)=A,\quad \operatorname{crit}(f)\in H
$$

可直接作为 $V_\gamma$ 上的外部图谓词。还要求 $\delta<\tau<\theta$、相应的极限和间隔条件以及 $f[D_f]$ 在 γ 共尾，其中
$D_f$ 是所有满足 $\delta+\omega<\eta<\tau$、$\eta$ 为极限且对每个 club $C\subseteq\delta$ 有 $\eta\in f(C)$ 的切点。

**初等性的一点注意。** 不能在 $V_\gamma$ 内直接使用自身的一阶真值谓词。可以给 (1) 增添一个外部谓词 $T$，要求 $T$ 满足整个语言的一阶塔斯基真值递归，参数为任意有限元组，借此表达 $f$ 的初等性。在坍缩后的完整秩段上同一递归唯一地给出真实的满足关系。也可对每个标准公式分别用上一节的可数完备性处理一张固定 $f$。由于 $f[D_f]$ 的共尾性写成对所有序数的要求，目标上端无需作元素。其余条件全为一阶，且相关低处幂集在两端的完整秩段中都存在，闭性亦绝对。应用 (1)–(2) 即得 (3)。

特别地，若再有样本的低端 club 测试，即对每个固定 club $C\subseteq\theta$ 几乎处处 $\rho_M\in C$，则

$$
 \{\rho<\theta:\exists \sigma<\theta\ Q(\rho,\sigma)\}
 \text{ 在 }\theta\text{ 平稳。}
$$

这组 Q 见证在 $V_\theta$ 中仍然真实，因为 $\sigma<\theta$，全部局部对象和检验的秩只需在 $\sigma$ 以上增加有限量。故 $V_\theta$ 是 ZF 加无界多个 Q 底高度的传递集合模型。这里依照 Q 的定义，θ 不可数且从任一低秩集合到 θ 的映射有界。

## 3　应用与界限

[旧 08](../principles/08-indiscernible-cuts.md) 推出 $Q(\theta,\Gamma)$，其中 $\Gamma=\sup_n\theta_n$，见 [交叉核查  02 第四节](../cross-checks/incoming/02-club-cuts.zh-CN.md)。取旧 08 的任一测度即可应用第二节。低端 club 测试见 [01](../principles/01-sampling.md)，故得平稳多更低的 Q，目标共尾度可为 ω。还可把整个给定高度列用一个外部谓词编码，得到切点必须命中该列各项的版本在低处成立。

反过来，若 θ 是最小的 Q 底高度，则在任何见证目标 γ 上，均无同时满足第一节三项和 $\sigma_M<\theta$ 的超滤。此结论甚至无须低端 club 测试。Q 本身沿单张入射图给出的测度只在共尾多个有界目标上，不能自行追加到整个 γ。

若 $T$ 为一阶 ZF 加无界多个 Q 底高度，则 ZF 加旧 08 证明 $T$ 的一致性以及它的算术可靠性。若 $T$ 一致，第二不完全性给出相应的不可反推结论。这里的传递模型比较没有声称旧 08 相容，也未否定最小 Q 之上的测度。
