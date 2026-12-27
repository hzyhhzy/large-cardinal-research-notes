# 03　长列切点消掉了参数的像限制

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇的长列取法受到 [07 的两条等式](../stronger-ranks/07-stationary-equations.md) 和同事关于它们产生长列样本的观察启发。以下从 [旧 08](../principles/08-indiscernible-cuts.md) 的长列变体直接推导，不以等式为前提。结果均是 ZF 条件定理。

## 1　具体假设

以 θ 为原闭高度，令 $(\theta_i:i<\Delta)$ 严格递增，$\theta_0=\theta$，$\Gamma=\sup_{i<\Delta}\theta_i$。沿用旧 08 的高度间隔。取 $\Delta$ 为极限，长度至少为 $V_{\theta+1}$ 的 Hartogs 数，即不存在单射 $\Delta\to V_{\theta+1}$。可以额外要求 $\operatorname{cf}\Delta=\omega$，例如取上述数加 ω。公理只要求一张 [04](../principles/04-arbitrary-ranks.md) 在 $V_\Gamma$ 上的样本超滤 $U$ 满足

* 各个同长有限递增下标元组对应的 $\rho_i=\operatorname{otp}(M\cap\theta_i)$ 联合分布相等。
* 对每个 club $C\subseteq\theta$，$\sigma_M=\operatorname{otp}(M\cap\Gamma)$ 几乎处处属于 $C$。当 $\operatorname{cf}\Delta=\omega$ 时此项自动，因为可取一列给定的共尾指标，使用一元分布和可数完备性。

闭性与细性推出原来的 $j:V_\theta\to V_\theta$ 及作用

$$
 B\longmapsto\widehat B=\{y\in V_\Gamma:
       \text{几乎处处 }y\in M\ \text{且}\ c_M(y)\in B\},
 \qquad \widehat B\cap V_\theta=j^+B
$$

对每个 $B\subseteq V_\theta$ 都有定义。关于这一步见 [05](../principles/05-field-lifts.md)。对指定的原着色 $A$，$j^+A=A$。以下说到所有谓词均指每条公式用其中有限多个，并不把全体名字作为可量化的一个对象。

## 2　从 $j[V_\theta]$ 到全部 $V_\theta$

**定理。** $(\theta_i:i<\Delta)$ 在 $(V_\Gamma,\in,(\widehat B)_{B\subseteq V_\theta})$ 中序不可分，容许 $V_\theta$ 内的任意参数。更强，对每个 $s<\Delta$，从 $\theta_s$ 起的尾列在同一结构中对 $V_{\theta_s}$ 的任意参数序不可分。

首先旧 08 对 $j[V_\theta]$ 中参数的证明在这里逐字成立。对任一固定元组只需把有限多个高度放入 $M$。把判断坍缩到 $V_{\sigma_M}$，谓词变成原谓词在那里所取的迹，参数变回原参数。再由 $\sigma_M$ 的 club 测试在 $V_\theta$ 作同一判断，故真值只依赖元组分布。

固定公式 $\varphi$，固定 $\xi<\theta$，令

$$
 X_{\vec i}=\{x\in V_{j(\xi)}:
           (V_\Gamma,\in,\widehat{\vec B})\models
                   \varphi(x,\theta_{i_1},\ldots,\theta_{i_m})\}.
$$

若某两个前后分离的递增元组给出不同的 $X$，则每对前后分离元组都如此。因为不等式可用参数 $j(\xi)$ 和两个元组在上端一阶表达。可在 $\Delta$ 中取与 $V_{\theta+1}$ 的 Hartogs 数等长的两两分离的 m 元组序列。这里 Hartogs 数是无限初始序数，只需依次取连续 m 项，不用选择函数。于是不同的 $X$ 给出一条不可能的单射。一般两元组可与同一个更晚的元组比较。故所有 $X$ 相同。$j[\theta]$ 在 θ 共尾，得到第一句。

把“对所有 $x\in V_{\theta_0}$ 两个给定元组的判断相同”本身写成关于切点的公式。由无参数不可分性，把首项 $\theta_0$ 改成 $\theta_s$ 即得第二句。若首项本就是某一待比较元组的项，只需在公式中重复使用同一变量。若两个元组均不含首项，则将其另作一个在前的变量。

事实上只要 $\Delta$ 的长度逐个超过所有 $V_\eta$（$\eta<\theta$）的 Hartogs 数所需的界即可。因 θ 闭，$\Delta=\theta$ 足够；可数共尾版本可取 $\Delta=\theta+\omega$。上面采用宽松界便于看清论证。

## 3　一个真实的部分初等作用

令 $\mathcal H$ 是 $V_{\theta+1}$ 内由 $V_\theta\cup\{j^+B:B\subseteq V_\theta\}$ 生成的可定义闭包。每个 $i>0$ 有一个确定的作用

$$
 p_i:\mathcal H\longrightarrow V_{\theta_i+1},
 \quad p_i(x)=x\ (x\in V_\theta),\quad
 p_i(j^+B)=\widehat B\cap V_{\theta_i},\quad p_i(\theta)=\theta_i.
$$

此处“部分初等”意为对参数在 $\mathcal H$ 的任何公式，比较的是整个 $V_{\theta+1}$ 和整个 $V_{\theta_i+1}$ 的真值。并未声称 $\mathcal H\prec V_{\theta+1}$。

证明是把相应公式在 $V_\Gamma$ 中相对化到由切点指定的后继秩段，各个谓词取相应切点以下的截段。第二节给出真值相同。对有唯一定义的对象用同一定义取像，唯一性和不同定义的一致性也都由上述真值相同得到。对 $Y\in\mathcal H$ 和 $i<k$，用两切点时先设第一切点为 θ，再移动两个切点，得到

$$
                 p_k(Y)\cap V_{\theta_i}=p_i(Y)
$$

其中 $p_0$ 为恒等。事实上在第一切点为 θ 时，逐个 $x\in V_\theta$ 检查成员关系即可。

对 $X\subseteq\theta$ 且 $X\in\mathcal H$，置

$$
 D=\{X\in\mathcal H:X\subseteq\theta,\ \theta\in p_i(X)\},
 \qquad i>0.
$$

相容性给出与 $i$ 无关，$D$ 是该布尔代数上的非主超滤；对属于 $\mathcal H$ 的回归函数满足正规性，因为 $p_i(f)(\theta)<\theta$ 是一个固定的低处参数。若一个交集的全体成员由 $\mathcal H$ 内一个关系编码，指标集在 $V_\theta$，则它们均属 $D$ 蕴涵交集属 $D$，因为 $p_i$ 逐点固定指标。具体的联系为

$$
 \{X\subseteq\theta:j^+X\in D\}
       =\{X\subseteq\theta:\rho_0\in X\text{ 几乎处处}\}.
$$

因而低处样本的序型测度是此部分正规超滤的原像。不能据此宣称这个原像对全部回归函数正规。$p_i$ 的定义域也未证覆盖所有类。

## 4　实际样本内的加强

令 $e=e_M$、$\rho=\rho_0$。固定任何一个外部给定的可数递增指标列，从 $0$ 开始。几乎处处，相应的 $\rho_i$ 在结构

$$
                  (V_\theta,\in,(e(X))_{X\subseteq V_\rho})
$$

中对全部 $V_\rho$ 参数序不可分。这里是一张给定 $e$ 上同时容许所有 $X\subseteq V_\rho$ 的结论。

先看一个固定的 $B\subseteq V_\theta$、一个固定的 $\nu<\theta$ 和一个公式。对有限元组 $\vec d$ 定义

$$
 f(\vec d)=\{x\in V_\nu:(V_\theta,\in,B)\models\varphi(x,\vec d)\}
 \quad (\vec d\text{ 为 θ 以下序数的指定长度元组}).
$$

把 $f$ 的图视作 $V_\theta$ 上的另一个谓词。$\widehat f$ 是上端相应的全函数，因为见证公式、函数性及在低处的定义均是一阶的，可用 [05](../principles/05-field-lifts.md) 搬运。$\widehat f(\vec\theta_i)$ 属于 $V_{j(\nu)+1}$，故根据第二节对所有同长元组相同。在各固定元组上几乎处处有

$$
                 c_M(\widehat f(\vec\theta_i))=f(\vec\rho_i).
$$

这是对目标端被固定的函数值用 $\widehat f$ 的定义；也可由样本在展开结构中的初等性得到。因此 $f(\vec\rho_i)$ 与元组无关。

用多值正规性固定可能的反例参数，就能让最后这一结论同时覆盖所有 $B\in M\cap V_{\theta+1}$ 以及 $\nu\in M\cap\theta$。对有限多个 B 逐坐标做同样处理。再借可数完备性处理给定指标列的全部有限元组及全部公式。最后 $e(X)\in M\cap V_{\theta+1}$，而 $M\cap\theta$ 在 ρ 共尾，故得到本节断言。无需将长度 $\Delta$ 的所有指标同时放进 $M$。

这给出一系列共同作用于低处各谓词的部分初等变换。既没有选出全体测度的序列，也没有证明其作用在完整的下一幂集上。
