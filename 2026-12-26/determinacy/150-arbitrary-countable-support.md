# 任意序数长的可数支撑商，及从两个商读回 $\operatorname{cf}\Theta$

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿只用 ZF、AD、$\mathrm{DC}_{\mathbb R}$。沿用 [149](149-simultaneous-projections.md) 的 $\kappa=\omega_1$、闭无界测度 $D$ 及按可数位置集 $a$ 作的积 $U_a$。对任意序数 $\theta$，记 $\gamma(\theta)$ 为 [138 第 1 节](138-veblen.md) 的有限位置商序型，$d(\theta)$ 为 [59 第 1 节](59-countable-support.md) 的可数位置商序型。两者都只用 $\kappa$ 值函数，前者只许有限支撑，后者许至多可数支撑。

这里只用 138 和 59 的商的**定义**。所需良基性及公式将在本稿给出，不需要在那里使用的全 DC 或有限基数迭代假设。

## 1. 任意位置序型的精确换算

唯一地写 $\theta=\lambda+n$，其中 $n<\omega$，$\lambda=0$ 或为非零极限序数。令

$$
 \ell(\theta)=
       \begin{cases}
           \theta+1,&\operatorname{cf}\lambda=\omega,\\
           \theta,&\text{其余情形}.
       \end{cases}
$$

**定理。** 两个商都是良序，且

$$
                             d(\theta)=\gamma(\ell(\theta)).        \tag{1}
$$

特别地，$\ell(\omega_1+n)=\omega_1+n$，而 $\ell(\omega_1+\omega+n)=\omega_1+\omega+n+1$。不可数位置集上的可数支撑不等于仅在有界初段里做完可数积再取并，末端的共尾性会产生区别。

先证有限位置商良基。对每个固定有限元数 $m$，全部函数 $\kappa^m\to\kappa$ 都可用实数编号，取 [Moschovakis 编码引理](https://paulblarson.github.io/Tutorial_AD_plus.pdf#page=11) 的一份到 $\mathcal P(\kappa)$ 的满射及固定的有限元组配对即可。故该有限积上的商为良序，否则用 $\mathrm{DC}_{\mathbb R}$ 取下降的真实函数列，再用可数完备性取共同见证。

对任意 $\theta$，每个有限支撑商点可用给出它的首个有限位置集，以及它在这份有限积中的序号编码。位置集按某个固定良序排列。这样的编码总是唯一，所以全商的底集可良序。若其比较关系不良基，就会有一条下降列。对这条列的各项，上述实数编号及 $\mathrm{DC}_{\mathbb R}$ 足以同时取实际有限元代表。用到的有限位置集的并是至多可数的，将全部比较提到这个并上的 $U_a$，可数完备性排除下降。于是 $\gamma(\theta)$ 存在。这一论证不为所有有限支撑商点同时指定代表函数。

对可数支撑商，用

$$
       E_\theta=\{t:0<t\le\theta,\
                        t\text{ 为后继或 }\operatorname{cf}t=\omega\}
$$

作新的位置集。每个后继 $t=i+1$ 对应读取位置 $i$。每个可数共尾极限 $t$ 对应取 $t$ 中任意一列共尾位置上输入值的上确界。这个类与所选的共尾列无关，把两列提到共同的至多可数支撑上，输入几乎处处严格递增，两个上确界相等。只须逐个定义此类，不选取一张对全部 $t$ 的共尾列表。

有限多个按自然次序列出的这些读数，联合分布恰为相应有限次 $D$ 有序积。将各列的支撑放到一次积中，依 [149 式 (1)](149-simultaneous-projections.md)，在任一固定闭无界限制下，全部读数仍在该闭无界集里。若 $t<u$，用于 $u$ 的位置中有一项大于或等于 $t$，其输入值严格跳过 $t$ 的全部所用项的上确界，故读数也严格增大。由有限次幂的齐次基，得到所说的联合分布。

因此有限位置集 $E_\theta$ 上的项把每个变元改读相应读数后，给出从 $\gamma(\operatorname{otp}(E_\theta))$ 到可数支撑商的保序嵌入。它还是满的。给任一可数支撑 $a=\{i_j:j<\alpha\}$ 上的项，按 [Chan、Jackson、Trang，Theorem 3.9](https://doi.org/10.1017/fms.2023.130) 的有限闭包点表示，见 [139 第 1 节](139-first-high-fixed.md)，几乎处处只依赖有限多个

$$
                          \sup_{j<\varepsilon} x_{i_j},
                          \qquad 0<\varepsilon\le\alpha .
$$

每个均对应于 $E_\theta$ 中的

$$
                          t=\sup_{j<\varepsilon}(i_j+1).
$$

读数为空的项是常值。实数上的依赖选择足以在给定可数输入上补齐正确型分拆所需的共尾列。由此可数支撑商也良基。

最后，对任一非零极限 $\lambda$，$E_\theta\cap\lambda$ 含全部低于 $\lambda$ 的非零后继，序型正好为 $\lambda$。在 $\lambda$ 处加一项当且仅当其共尾性为 $\omega$，之后还有 $n$ 个后继。$\lambda=0$ 时只有 $n$ 个后继。故 $\operatorname{otp}(E_\theta)=\ell(\theta)$，证明 (1)。

## 2. 第一种端点检验

有限位置商的初段包含在序型上就是初段。验证如 [143 第 2 节](143-fixed-hulls.md)，固定旧位置时，一份低于旧项的新项在其余有限个位置上的值有可数界，故有唯一的几乎处处常值。由此 $\gamma$ 在极限处连续，并且严格递增，因为新添的最后坐标超过一切旧项。对每个 $\theta<\Theta$，全部有限支撑与有限元函数的代码可由实数满射到，故 $\gamma(\theta)<\Theta$。于是

$$
       \gamma(\Theta)=\Theta,\qquad
       d(\Theta)=
       \begin{cases}
          \Theta,&\operatorname{cf}\Theta>\omega,\\
          \gamma(\Theta+1)>\Theta,&\operatorname{cf}\Theta=\omega .
       \end{cases}                                                 \tag{2}
$$

在第二种情况下，$|d(\Theta)|=\Theta$。用第 1 节的有限支撑及相应有限商中的序号编码，两个分量的基数都不超过 $\Theta$。它的共尾性是 $\operatorname{cf}(\gamma(1))$，因为只用最后一个位置的项共尾。证明是 [139 第 3 节](139-first-high-fixed.md) 的点态取界，只须 $\omega_1$ 正则，未依赖全 DC。

## 3. 第二种端点检验

对任何非零序数 $\lambda<\Theta$ 及其上可数完备超滤 $U$，考察

$$
                    T_U(\Theta)=({}^\lambda\Theta/U,<).
$$

先称它为线序，避免无全 DC 时预设全部高商都良基。它的有界代表所成的初段总是序型恰好为 $\Theta$ 的良序。事实上，对每个 $\eta<\Theta$，所有 $\eta$ 值函数的图都可以编码成某个 $\Theta$ 以下序数的子集，由编码引理可用实数编号。故 $T_U(\eta)$ 在 $\mathrm{DC}_{\mathbb R}$ 下为良序，且序型小于 $\Theta$。取这些初段的并，常值给出下界 $\Theta$，上界刚好也是 $\Theta$。

设 $\operatorname{cf}\Theta>\omega$。当 $\lambda<\operatorname{cf}\Theta$ 时，一切代表都有界，故 $T_U(\Theta)$ 就是该初段。若 $\rho=\operatorname{cf}\Theta<\Theta$，则在 $\rho$ 上有可数完备的尾段超滤。由 [149 第 4 节](149-simultaneous-projections.md) 的 Martin 测度，取实数满射 $p:\mathbb R\to\rho$，将图灵度 $d$ 送到

$$
                        \sup p[\{x:x\le_T d\}]<\rho .
$$

所得像测度包含全部尾段。取任一严格递增共尾 $q:\rho\to\Theta$，其商点在所有有界代表之上。因此 $T_U(\Theta)$ 真正超过那个初段。

综上，只用两个类型的商就得到

$$
\operatorname{cf}\Theta=
 \begin{cases}
   \omega,&d(\Theta)>\Theta,\\
   \min\bigl(\{\Theta\}\cup
       \{\lambda<\Theta:\exists U\text{ 为 $\lambda$ 上可数完备超滤，}
                            T_U(\Theta)\not\simeq\Theta\}\bigr),
                                  &d(\Theta)=\Theta .
 \end{cases}                                                       \tag{3}
$$

若 $\operatorname{cf}\Theta=\omega$，每个可数完备 $U$ 都把一份 $\Theta$ 值函数限制到某一可数共尾列的某项以下，因而第 3 节的检验本身无法分开此种情形和正则性。第 2 节的可数支撑积恰好补足这一点。

所以 $\Theta$ 正则等价于 $d(\Theta)=\Theta$，并且每个 $\lambda<\Theta$ 上的可数完备超滤都有 $T_U(\Theta)\simeq\Theta$。若另有全 DC，只需第二项。在 [148](148-long-table-criterion.md) 的实数确定性版本下，这也等价于 148 第 4 节中的代表选取要求，即所有以实数编号的首个商点列均有联合代表表。
