# 07　入射图的回归关系与一个幂集的差别

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇给出三个无需测度的等价刻画和两个传递模型下界。工作于 ZF，未证明这些原则相容。为避免混淆，所有回归关系都允许多值，结论只要求按次找到一张图。

## 1　共同背景

沿用 [Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)。固定闭高度 $\theta$ 和极限高度 $\gamma>\theta+\omega$，令 $\mu=\operatorname{cf}\gamma<\theta$。如有 Q，后一不等式自动。给定 $A\subseteq V_\theta$ 及 $\theta$ 上的 club $H$，令 $E(A,H)$ 为所有 Q 的单次见证

$$
 e:V_\sigma\longrightarrow V_\gamma,\qquad
 \mu<\beta=\operatorname{crit}(e)<\rho<\sigma<\theta,\qquad
 \beta\in H,\qquad e(\rho)=\theta,\qquad
 e[\rho]\subseteq\rho,\qquad e(A\cap V_\rho)=A.
$$

仍要求 $e$ 初等、$\sigma$ 为极限，且 $e[D_e]$ 在 $\gamma$ 共尾，其中 $D_e$ 是 Q 定义中的切点集。要求 $\beta>\mu$ 可由 H 排除一段初始序数。写

$$
 X_0=V_\gamma,\quad X_1=V_{\gamma+1},\quad
 M_e^0=e[V_\sigma],\qquad M_e^1=e^+[V_{\sigma+1}],
 \qquad e^+(Y)=\bigcup_{\xi<\sigma}e(Y\cap V_\xi).
$$

因 $e$ 共尾，$\operatorname{cf}\sigma=\mu<\beta$。固定一条 $\gamma$ 中递增共尾的 $(\gamma_i:i<\mu)$，若各 $\gamma_i\in M_e^0$，就有

$$
 Y\in M_e^1\quad\Longleftrightarrow\quad
     (\forall i<\mu)\ Y\cap V_{\gamma_i}\in M_e^0.
 \tag{1}
$$

右向用截段，左向取各截段的唯一原像再合并。总有 $M_e^1\cap V_\gamma=M_e^0$。对任意 $Y\subseteq V_\sigma$，$e$ 在谓词 $Y$、$e^+(Y)$ 下初等。对有限多个谓词同时成立。这些是 [02 第 1、2 节](02-countable-normality.zh-CN.md) 的证明，那里长度 $\omega$ 可以直接换为 $\mu<\beta$。并不预设 $e^+$ 作为后继秩之间的映射初等。

有限元组在 $X_0$ 中按通常方法编码。在 $X_1$ 中把每个分量视为 $V_\gamma$ 的子集，给各个成员加上有限标签，另加长度标记。参数中有属于 $V_\gamma$ 的元素时也可作为单点分量编码。对有限项有

$$
  (z_0,\ldots,z_{n-1})^{\rm code}\in M_e^a
       \quad\Longleftrightarrow\quad
                z_i\in M_e^a\quad(i<n),
 \qquad a=0,1.
$$

在第二种情形中，按有界截段就能验证编码和取分量与 $e^+$ 相容。低处单点分量的取值另用 $M_e^1\cap V_\gamma=M_e^0$。

## 2　三个形式完全等价

分别取 $(a,b)=(0,0),(0,1),(1,1)$。下列每一条都对任意 $A,H$ 作要求。

**关系形式 $D_{ab}$。** 对任何 $B\subseteq X_a\times X_b$，若每个 $u\in X_a$ 都有相关 $y\in X_b$，则存在 $e\in E(A,H)$，使每个 $u\in M_e^a$ 都有相关 $y\in M_e^b$。

**回归形式 $C_{ab}$。** 对每个给各 $e\in E(A,H)$ 指派一个非空子集 $W(e)\subseteq M_e^a$ 的函数，存在一个共同的 $u\in X_a$，使

$$
        \forall y\in X_b\quad\exists e\in E(A,H)\qquad
                   u\in W(e),\qquad y\in M_e^b.
 \tag{2}
$$

即使候选图集为空，空函数仍然是一个合法的 W，此时 (2) 失败。

**带首跳、间隙和平稳性的回归形式。** 对每个这样的 W，存在同一个 $\kappa\in(\mu,\theta)$，对每个 $\alpha<\theta$ 有一个 $u\in X_a$，使对每个 $y\in X_b$ 与 $\kappa$ 上的 club $C$，(2) 的图还能满足

$$
                     e(\beta)=\kappa,\qquad
                 \beta\in C,\qquad e(\kappa)>\alpha .
 \tag{3}
$$

这里 $\kappa$ 可以依赖 W，$u$ 可以依赖 $\alpha$。不能未经证明把这两个量词提到前面。

**证明。** 先由回归形式推出关系形式。若某个 B 在每张图上失败，令 $W(e)$ 是 $M_e^a$ 中没有相关 $M_e^b$ 元素的所有输入。由 (2) 取得 u，再在外部取一个与 u 相关的 y，就矛盾。带附加条件的形式显然推出 (2)。

现在设关系形式成立，但对某个 $A,H,W$ 带附加条件的结论失败。对每个 $\mu<\kappa<\theta$，取导致失败的最小 $\alpha$，记为 $F(\kappa)$，其余下标补零。于是对每个 $\kappa,u$，都有某组坏对 $(C,y)$，意思是没有 $e\in E(A,H)$ 同时满足

$$
 u\in W(e),\quad y\in M_e^b,\quad e(\beta)=\kappa,\quad
                  \beta\in C,\quad e(\kappa)>F(\kappa).
$$

把所有这些坏对按输入 $(\kappa,u)$ 编成 B，其他输入填任意默认值。无须选取坏对。令 $K$ 为 F 的极限闭点所成的 club。把原来的 $A,F,K$ 一起编码进新着色，并把 H 换成 $H\cap K$。由关系形式取到的图仍在原 $E(A,H)$ 中，且对这张图的 $\kappa=e(\beta)$，有 $\kappa\in K$，于是 $F(\beta)<\kappa$。因图搬运 F 的迹，

$$
                     F(\kappa)=e(F(\beta))<e(\kappa).
$$

在 $W(e)$ 中任取一个 u。输入 $(\kappa,u)$ 已在 $M_e^a$ 内，故有坏对 $(C,y)$ 在 $M_e^b$ 内。特别 $C\in M_e^0$，且 $M_e^0\cap\kappa=\beta$。由 $M_e^0\prec V_\gamma$ 及 C 在 $\kappa$ 无界，$C\cap\beta$ 在 $\beta$ 无界，故 $\beta\in C$。这张 e 自己违反坏对的定义，得证。

即使不用间隙，原来的反证也只需给每个 $\kappa,u$ 输入一个关系，而非一张选择好的坏对表。

## 3　各层含义

* $D_{00}$ 正好是 [02 中的 R](02-countable-normality.zh-CN.md)。R 要求对每个外部谓词，$M_e^0$ 可取为对应展开结构的初等子结构。由初等性立即有关系形式。反之给定任一展开，把所有存在公式和参数组编码为输入，把真实见证作为输出，无见证时填默认值，得到单个左全关系。$D_{00}$ 和 Tarski–Vaught 判据给出 R。
* $D_{11}$ 正好是类似的后继秩版本。对 $V_{\gamma+1}$ 上任意一个外部谓词，都可使 $M_e^1$ 为其展开结构的初等子结构。此时 $e^+$ 本身是 $V_{\sigma+1}\to V_{\gamma+1}$ 的初等图，因为它保持并反映成员关系且满射到 $M_e^1$，见 [02](02-countable-normality.zh-CN.md)。等价证明与上一条相同，有限元组采用第 1 节编码。
* 中间的 $D_{01}$ 保留 $V_\gamma$ 上的输入，容许用 $V_\gamma$ 的一个子集作输出。它推出 $D_{00}$，因为原来限于 $V_\gamma$ 的输出仍须落在 $M_e^1\cap V_\gamma=M_e^0$ 中。类似地 $D_{11}$ 推出 $D_{01}$。

这几条中所有外部关系都是变量，不限定为可定义关系。若把 W 的值看作 $\mu$ 长的像内序列，或把 (2) 的 y 要求逐项放入像中，也可得到同一层级。确切地说，$s:\mu\to M_e^0$ 的图属于 $M_e^1$，因为 $\mu<\beta$，逐点取原像即可。反方向需用 (1) 的截段，因此要把全部 $\gamma_i$ 同时放进 $M_e^0$。对给定的回归测试，可先缩小候选图集，要求这一固定列逐项入像。关系形式总能实现该附加要求，方法是在输入端用 $i<\mu$ 单独要求相关输出为 $\gamma_i$，其余测试另加标签。对回归形式的等价也可在这一缩小后的候选集上使用第二节证明。若只允许 y 为 $\mu$ 列，它还可同时打包 $\gamma_i$ 和所需的各个截段。这里没有把任意 $\mu$ 列误认为 $V_\gamma$ 的元素。

## 4　只增加输出一侧就反射 Q

**定理。** $D_{01}$ 推出平稳多 $\rho<\theta$ 各有 $\sigma<\theta$ 满足 $Q(\rho,\sigma)$。$D_{11}$ 推出平稳多这样的 $\rho$ 满足 $R(\rho,\sigma)$。

先证第一句。由上节已有 Q。对输入 $(A',H')$，其中 $A'\subseteq V_\theta$、$H'$ 是 $\theta$ 上的 club，让输出为编码相应 Q 见证图 $f:V_\tau\to V_\gamma$ 的子集。可同时编码 $V_\gamma$ 的真值关系，或直接对每个固定公式逐个论证。无效输入补默认值。给定所欲命中的 club，把它也加入选图着色。$D_{01}$ 给出 e，且 $\rho\in H_{\rm given}$，后者由搬运无界迹及闭性推出。

任取 $V_\rho$ 上的着色和 $\rho$ 上的 club，通过 e 得到 $M_e^0$ 中的一个有效输入。相应 $f\in M_e^1$，故 $f=e^+(\bar f)$。由第 1 节在谓词下的初等性，$\bar f$ 是 $Q(\rho,\sigma)$ 中对应的见证。和 [01](01-external-graph-reflection.zh-CN.md) 一样，图的共尾性、切点条件及低处幂集的检验都是外部谓词语言的一阶条件，图的初等性可用同时给出的真值表检验。所有低处输入在同一张 e 上都得到所需见证。

对于第二句，先由 $D_{11}$ 得到 R。把低处待测试的任意外部谓词 $\bar B\subseteq V_\sigma$ 沿 $e^+$ 搬到 $B\in M_e^1$。现在用 $(B,A',H')$ 的后继秩编码为输入，给出 R 的见证图为输出。证法同上，或直接利用后继秩展开中的初等性。于是得到 $R(\rho,\sigma)$。

因为 $\sigma<\theta$，各个低处原则的全部检验均在 $V_\theta$ 内绝对。故两句分别给出 ZF 加无界多 Q 底高度、ZF 加无界多 R 底高度的传递集合模型。特别地，在最小 Q 底高度上不能有 $D_{01}$，在最小 R 底高度上不能有 $D_{11}$。这里没有声称在其他底高度也不能成立。

## 5　已知来源

[旧 08](../principles/08-indiscernible-cuts.md) 推出 $D_{01}$。取满足指定着色、club 和 $\beta>\mu$ 的一次超滤见证。旧 08 取 $\mu=\omega$。若使用允许其他共尾度的长列版，可把 $\mu$ 作为单点标记，保证 $\kappa>\mu$ 后再用细性。给定回归对应 $W(e)$，在大事件上按 [Q 的样本证明](../cross-checks/incoming/02-club-cuts.zh-CN.md) 使用逆坍缩 e。多值正规性把 $W(e)\subseteq M_e^0$ 中的一个见证固定为 u。对任意固定 $Y\subseteq V_\gamma$，所有 $\gamma_i$ 与 $Y\cap V_{\gamma_i}$ 同时入像是大事件，于是 $Y\in M_e^1$ 也是大事件。这就是 (2)。

若另外有 [02 第 2 节](02-countable-normality.zh-CN.md) 的序列多值正规性，则同理得到 $D_{11}$。例如 [固定方程分支的第 13 稿](../stronger-ranks/13-unbounded-jumps-to-samples.md) 中由一张高处图给出的样本具备这项性质。两个方向都没有把一般回归对应自动变为一个可数完备超滤，也没有证明 $D_{01}$ 能恢复旧 08 的联合分布相等要求。
