# 由一个实数谓词同时编码两种交错的确定性模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [80](80-solovay-reflection.md) 的假设。先在

$$
             W=L(\mathcal P(\mathbb R),\mathbb R)
                         \models\mathrm{ZF}+\mathrm{DC}
                                      +\mathrm{AD}_{\mathbb R}
                                      +\text{“$\Theta$ 正则”}
$$

中工作。以后将把所取得的一份实数谓词同时用于 [75](75-generic-embedding.md) 和 [78](78-bounded-comparison.md) 两类嵌入。参数 $B\subseteq\mathbb R$ 任给。

## 1. 编码的模型

有单个实数集 $A$，使 $L(A,\mathbb R)$ 含有 $B$ 及下列整列传递集合

$$
                      \langle P_{i,0},P_{i,1}:i<\omega_1\rangle .
$$

按下标 $(i,e)$ 的字典次序，较早模型是较晚模型的元素。所有模型均含全部实数和 $B$，都满足

$$
                 \mathrm{ZF}+\mathrm{AD}_{\mathbb R}
                                 +\text{“所有实数集普遍 Baire”}.
$$

记 $\Gamma_{i,e}=\mathcal P(\mathbb R)^{P_{i,e}}$。

* 在 $P_{i,0}$ 中，$\operatorname{cf}(\Theta)=\omega$，因而没有 DC。
* 在 $P_{i,1}$ 中，有 DC、$\omega_1$ 对 $\mathcal P(\mathbb R)$ 的超紧性和 $\operatorname{cf}(\Theta)=\omega_1$。特别地，这类模型满足 [89](89-long-uniform-games.md) 中有关任意序数段的联合策略原则。

此外，$A$ 中有两份实数关系，用以检验各层的实数集恰好是哪些连续原像。这个编码可以把进一步强迫的影响区分成两类。假定取一个从含有上述数据和全部实数的传递源模型出发的初等映射 $j$，送每个旧实数谓词到它的通常树解释，送旧实数全集到扩张的全部实数，且目标传递。源模型可取 $L(A,\mathbb R)$，或含所列数据并正确计算实数和 $\omega_1$ 的适当构造秩段。则所有旧的 $(i,e)$ 逐点不动。记

$$
       \Delta_{i,e}=
       \{(E^*)_x:E\subseteq\mathbb R^2
                  \text{ 的配对码在 }\Gamma_{i,e},
                  \ x\text{ 是扩张中任意实数}\}.
$$

有

$$
 \begin{array}{ll}
            j(\Gamma_{i,0})=\Delta_{i,0} & \text{总是成立},\\
            j(\Gamma_{i,1})=\Delta_{i,1} &
                \Longleftrightarrow\ \omega_1\text{ 没有变大}.
 \end{array}                                                       \tag{1}
$$

若 $\omega_1$ 变大，$j(\Gamma_{i,1})$ 中已有一个实数集，在 Wadge 预序上严格高于全部 $\Delta_{i,1}$ 成员。这里比较只用连续规约，不要求外层扩张本身有 AD。

## 2. 两种 Solovay 极限和高度

选 $\zeta$ 使 $\theta_\zeta$ 严格高于 $B$ 的 Wadge 秩。令

$$
 \begin{split}
          \zeta_i&=\zeta+\omega_1\cdot i,\\
          \delta_{i,0}&=\theta_{\zeta_i+\omega},\\
          \delta_{i,1}&=\theta_{\zeta_i+\omega_1}.
 \end{split}
$$

因为 $\Theta$ 正则、Solovay 序列共尾于 $\Theta$，这些项及其上确界均严格小于 $\Theta$。它们组成严格递增的极限项列。令 $X_{i,e}=\mathcal P_{\delta_{i,e}}(\mathbb R)$，取

$$
                 P_{i,e}=V_{\lambda_{i,e}}^{
                                  \mathrm{HOD}^{W}_{X_{i,e}}}.
$$

在 $W$ 中只用序数定义各 $\lambda_{i,e}$，依次取高于以前诸高度的上确界、$\delta_{i,e}$ 及 [82 第 1 节](82-hod-enumerations.md) 相应界 $\eta_{i,e}$ 的第一个 Solovay 后继项。由正则性，每一步均可取到，整列高度也有小于 $\Theta$ 的界。

由 [83](83-singular-cut.md)，每个 $P_{i,e}$ 均有第 1 节所列的共同性质，其实数幂集恰为 $X_{i,e}$，内部 $\Theta$ 恰为 $\delta_{i,e}$。两种内部共尾性由相应 Solovay 子列得到。它们在 $W$ 中序数可定义，因此在相应的相对 HOD 内，且秩够低。$e=1$ 时外部共尾性也为 $\omega_1$，排除了内部有更短序列。其余关于 $e=1$ 的性质由 [82 第 4 节](82-hod-enumerations.md) 和 [81](81-determinacy-rank.md)。较早模型是较晚模型的元素，因为前者序数可定义，元素已遗传地使用较低的实数集参数，且整个前者的秩严格低于后者的高度。

## 3. 用一个实数集编码这些模型

取一个高于整列 $\delta_{i,e}$ 的 Solovay 极限 $\delta_*<\Theta$，令 $H_*=\mathrm{HOD}^W_{\mathcal P_{\delta_*}(\mathbb R)}$。整列 $\vec P$ 在 $W$ 中序数可定义且属于 $H_*$，其秩严格低于 $\Theta$。由 [81 第 1 节](81-determinacy-rank.md)，

$$
                       \operatorname{tc}(\{\vec P\})
$$

在 $W$ 是实数满射像。取一份这样的满射，用两个二元实数关系编码其核等价关系和原像上的成员关系，另标出 $\vec P$ 的一个原像。这个实数谓词连同全部实数便可恢复 $\vec P$。先取等价类之商，再对良基外延关系作 Mostowski 坍缩。良基性从 $W$ 向含有该资料及全部实数的传递内模型下降。两边的等价类相同，坍缩的唯一性保证所恢复的是同一列实际模型。

这里的实数满射并非来自 $\vec P$ 的各个内部模型。它是在较高的 $W$ 中对所有内容作一次统一编码。以上也可以直接把包含 $\vec P$ 的传递封闭编码为一个带标记的良基外延商。

## 4. 不用不可数选择取得两份生成关系

以实数 $s$ 编码一个可数良序，记其序型为 $|s|$。对 $\xi<\omega_1$，不能在 $W$ 中事先为每个 $\xi$ 指定唯一的 $s$。这里从一开始就使用任意实数码作输入。

取一个 $D$，Wadge 秩高于所有 $\delta_{i,e}$。在 $W$ 中给定良序码 $s$，令 $i=|s|$。再给定 $n<\omega$ 或良序码 $t$。我们可用实数统一化同时选取连续函数码，使

$$
 \begin{array}{ll}
         B^0_{s,n}=h_{s,n}^{-1}(D),&
                       |B^0_{s,n}|_W=\theta_{\zeta_i+n},\\
         B^1_{s,t}=h_{s,t}^{-1}(D),&
                       |B^1_{s,t}|_W=\theta_{\zeta_i+|t|}.
 \end{array}
$$

这里实数关系要求某个码表示总连续函数，且逆像有指定的秩。每个截面非空，由 Wadge 序的长度及严格比较得到。参数全是实数或自然数，只对实数码取统一化即可，未对每个可数序数作单值选择。

把第 3 节模型码、这两个实数关系及 $B$ 合成 $A$。记 $R=\mathbb R^W$。在 $L(A,R)$ 中，对于给定的每个 $s$，有

$$
 \begin{split}
     \Gamma_{i,0}&=\bigcup_{n<\omega}\{E:E\le_W B^0_{s,n}\},\\
     \Gamma_{i,1}&=\bigcup_{t\text{ 良序码}}\{E:E\le_W B^1_{s,t}\}.
 \end{split}                                                        \tag{2}
$$

事实上这些等式在 $W$ 中由所取秩共尾直接成立。两边只使用给定的模型幂集、实数关系及其连续原像。对每个具体连续规约，其码已经是 $L(A,R)$ 的实数，逆像也在该模型，故两边计算一致。并且 $|t|<|t'|$ 时 $B^1_{s,t}<_W B^1_{s,t'}$，即前者规约到后者而反向没有连续规约。这些事实都用同一数据和全部实数即可验证。此后不必在 $L(A,R)$ 中重建任何 Solovay 序列。

## 5. 对照解释后的截面

在第 1 节所说的 $j$ 下，实数逐点固定，所有旧可数序数由其实数良序码也逐点固定，$j(\omega_1)$ 则为目标的实际 $\omega_1$。以 $s$ 固定 $i$。在目标模型中用 $j$ 搬运 (2)，得到

$$
 \begin{split}
       j(\Gamma_{i,0})&=\bigcup_n\{E:E\le_W (jB^0)_{s,n}\},\\
       j(\Gamma_{i,1})&=\bigcup_{t\text{ 为目标中的良序码}}
                                  \{E:E\le_W (jB^1)_{s,t}\}.
 \end{split}                                                        \tag{3}
$$

右端的连续原像在目标及整个外层扩张中相同。所有实数规约码均在目标内。

对于原模型中的任一 $F\in\Gamma_{i,e}$，关系

$$
                K_F(c,z)\quad\Longleftrightarrow\quad
                  c\text{ 是总连续函数码且 }h_c(z)\in F
$$

在 $P_{i,e}$ 内可定义，故其配对码属于 $\Gamma_{i,e}$。因此 $j(F)$ 在扩张中的每一个连续原像都在 $\Delta_{i,e}$ 中。反过来，若配对码在 $\Gamma_{i,e}$ 中，解释后的任意新截面均连续规约到该码的解释。于是

$$
             \Delta_{i,e}=\bigcup_{F\in\Gamma_{i,e}}
                                           \{E:E\le_W j(F)\}.
$$

对旧 $F$ 用 (2) 的一份旧规约和旧上界表项。由此式，$\Delta_{i,0}$ 恰为 (3) 第一行。$\Delta_{i,1}$ 恰为 (3) 第二行只取**旧良序码**所得的并。

若 $\omega_1$ 没变大，对任一新码 $t$ 都可取旧码 $t'$ 的序型严格大于它。由第 4 节的严格比较经过 $j$ 搬运可知，该新表项仍规约到一个旧表项的解释。反之，若 $\omega_1$ 变大，取 $t$ 的序型为原来的 $\omega_1$。此时 $(jB^1)_{s,t}$ 严格高于所有旧表项的解释，因而严格高于每个 $\Delta_{i,1}$ 成员。证明了 (1)。在后一情形，$j(\vec P)$ 还给出对每个新可数下标的一对新模型，依旧交错、逐次隶属。

## 6. 适用的两种场合

* 在 $W$ 及其扩张中，若所用从 $W$ 出发的总强迫有实数满射像的稠密子序，可用 [85](85-one-theta-pair.md) 的共同树。于是 [74](74-ground-real-transfer.md)、[75](75-generic-embedding.md) 的单参数论证直接给相应的 $L(A,R)$ 和 $L(A^*,R^*)$ 间的嵌入。同一规则可在沿途每个总强迫都符合该条件时使用，不从各步分别符合就推断总强迫符合。若 $W$ 中已知所有实数集普遍 Baire，这个强迫大小限制就可以删去。
* 在有选择的外模型中，若 $L_\kappa(A,R)$ 含全部这些编码及原模型，且满足 [78](78-bounded-comparison.md) 的两项条件，则对每个集合强迫使用那里的集合形式嵌入即可。下一稿给出有这一性质的可数传递模型。

把 $j$ 限制到任意一个 $P_{i,e}$ 就得到进入 $j(P_{i,e})$ 的初等映射，因为集合结构的满足关系可在源和目标中检验。对于进一步扩张，同项嵌入限制到各层保持复合。此处讲的是外层可见的嵌入图。没有要求图属于被比较的其中一层。
