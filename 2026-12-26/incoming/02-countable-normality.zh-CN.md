# 02　可数序列的正规性恰好增加一个幂集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

背景为 ZF，无相容性断言。这里的规则改动只涉及多值关系中容许的见证。它在可数共尾的目标上等价于一个确定的幂集扩张，且扩张唯一。这是对 [01](01-external-graph-reflection.zh-CN.md) 的加强。

## 1　共尾图与任意外部谓词

设 $e:V_\sigma\to V_\gamma$ 初等，$\sigma,\gamma$ 为极限序数，$e[\sigma]$ 在 γ 共尾，$\operatorname{cf}(\gamma)=\omega$，两高度均大于 $\omega$。取一列 $\alpha_n$ 在 σ 中递增共尾，使 $e(\alpha_n)$ 在 γ 中共尾。这只需沿 γ 的给定共尾列逐次取最小适当序数。给 $X\subseteq V_\sigma$ 定义

$$
 e^+(X)=\bigcup_{\alpha<\sigma}e(X\cap V_\alpha).
$$

则 $e$ 将 $(V_\sigma,\in,\vec X)$ 初等映入 $(V_\gamma,\in,e^+(\vec X))$，对任意有限个外部谓词都成立。无需 $\sigma$ 有外部正则性，也不要求带 $\vec X$ 的替代。

证明下列更强的逐截段等式。记 $S_\varphi$ 为下端展开结构中满足公式 $\varphi$ 的元组集，$S'_\varphi$ 为上端相应集合。则

$$
 S'_\varphi\cap (V_{e(\alpha)})^m
      =e\bigl(S_\varphi\cap (V_\alpha)^m\bigr).
 \tag{1}
$$

原子情形由一致截段和初等性，布尔运算直接。若 $\varphi(\vec x)=\exists y\,\psi(\vec x,y)$，设 $S_n$ 是 $\vec x\in(V_\alpha)^m$ 中已有见证在 $V_{\alpha_n}$ 的元组集。整个序列 $(S_n:n<\omega)$ 属于 $V_\sigma$，因为元组的秩有一个共同界。$e$ 将其送到 $(e(S_n):n<\omega)$。在每个固定 $n$ 上，用 $\psi$ 的归纳假设于能容纳两种变量的更大秩，得 $e(S_n)$ 恰为上端在 $V_{e(\alpha_n)}$ 已有见证的元组集。取并即得 (1)。无须取一族实际见证，亦无须共尾列属于 $V_\sigma$。

该论证对共同共尾度 $\mu<\operatorname{crit}(e)$ 仍适用，改用长度 μ 的显式序列。它只推出对给定谓词的一阶初等性。不能据此断言 $e^+$ 作为 $V_{\sigma+1}\to V_{\gamma+1}$ 的映射保全全部二阶量词。

## 2　一个可单独检验的多值条件

取 $\gamma$ 为大于 ω 的可数共尾极限，固定严格递增共尾序数列 $(\gamma_n:n<\omega)$。假定 $U$ 满足 [01 第一节](01-external-graph-reflection.zh-CN.md) 三项条件，且 $M\prec V_\gamma$、$\sigma_M>\omega$ 几乎处处。细性与可数完备性确保每个 $\gamma_n$ 同时属于 $M$，逆坍缩 $e_M$ 是第一节所述的共尾图。

**新增检验。** 对任意关系 $R(M,s)$，若几乎处处有 $s:\omega\to M$ 满足，就有一个常数序列 $s$ 几乎处处为从 $\omega$ 到 $M$ 的函数且满足。未要求 $s\in M$。

对好样本定义

$$
  M^\uparrow=\{X\subseteq V_\gamma:
          \forall n<\omega\ \ X\cap V_{\gamma_n}\in M\}.
$$

其余样本任取默认值。记 $U^\uparrow$ 为 $M\mapsto M^\uparrow$ 的推前超滤，底是 $\mathcal P(V_{\gamma+1})$。

**定理。** 新增检验当且仅当存在投影为 $U$ 的正规细超滤 $W$ 在 $\mathcal P(V_{\gamma+1})$ 上，具有如下性质。正规仍为对任意多值关系的正规性。$W$ 几乎每个样本 $N$ 初等于 $V_{\gamma+1}$，且具有完整的传递坍缩 $V_{\sigma_M+1}$，其中 $M=N\cap V_\gamma$。这样的 $W$ 必为 $U^\uparrow$。

**证明。** 在上述好样本上写 $e=e_M$、$\sigma=\sigma_M$。有

$$
 M^\uparrow=e^+[V_{\sigma+1}],\qquad
 M^\uparrow\cap V_\gamma=M. \tag{2}
$$

第一式从右向左用各截段。从左向右，将 $X\cap V_{\gamma_n}$ 各自坍缩，得到 $V_{c_M(\gamma_n)}$ 上相容的子集，取并即可。第二式用有界秩截段最终恒定。图 $e^+$ 在 $V_\sigma$ 上等于 $e$，且在 $V_{\sigma+1}$ 保持并反映成员关系。对于秩小于 σ 的左参数直接查截段，秩为 σ 的参数其像秩为 γ，不能属于像结构中任何元素。故该像确有完整坍缩。

细性由每个固定 $X$ 的可数多个截段同时进入 $M$ 得到。对 $M^\uparrow$ 中任意多值见证 $X$，用序列 $(X\cap V_{\gamma_n})_n$ 作为新增检验的输入，并在关系中要求这些截段一致且其并满足指定关系。得到常数序列，取并便是共同见证。于是 $U^\uparrow$ 多值正规。由 [01 第一节](01-external-graph-reflection.zh-CN.md) 的初等子结构论证，几乎处处 $M^\uparrow\prec V_{\gamma+1}$。这里同样有 $V_\omega\subseteq M^\uparrow$。

反之给定 $W$。对几乎每个 $N$，由细性将 $V_\gamma$ 置于 $N$ 内。$N$ 的坍缩限制在 $M$ 上正是 $c_M$。由各 $\gamma_n\in M$ 和初等性，$X\in N$ 蕴涵 $X\cap V_{\gamma_n}\in M$。反向由完整坍缩和 (2) 成立，因为逆坍缩对任意 $Y\subseteq V_\sigma$ 的像必在 $V_{\gamma_n}$ 上给出 $e(Y\cap V_{c_M(\gamma_n)})$。故 $N=M^\uparrow$，从而 $W=U^\uparrow$。

任意序列 $s:\omega\to M$ 的图为 $V_\gamma$ 的子集，属于 $M^\uparrow$。事实上令 $u(n)=c_M(s(n))$，其图为 $V_\sigma$ 的子集，第一节或直接查有界截段给出 $e^+(\operatorname{graph}(u))=\operatorname{graph}(s)$。遂可将新增检验的关系在 $N$ 上改写为对一个元素即该图的关系，利用 $W$ 的多值正规性得到常数见证。证毕。

## 3　与 Q 和旧 08 的关系

设 $R(\theta,\gamma)$ 为下列加强的 Q。对任意 $B\subseteq V_\gamma$、$A\subseteq V_\theta$ 和 θ 上 club $H$，要有 Q 的一次见证 $f:V_\tau\to V_\gamma$，临界点在 $H$，并且其像初等于 $(V_\gamma,\in,B)$。这里只要求在指定外部谓词下像为初等子结构，不要求 $f(B\cap V_\tau)=B$。

* 旧 08 已给出 $R(\theta,\Gamma)$。取与 $A,H$ 对应的样本，沿用 [交叉核查  02 第四节](../cross-checks/incoming/02-club-cuts.zh-CN.md) 的大事件，再交上关于固定 $B$ 的初等性事件即可。
* 若在同一目标另有一个样本 $U$ 通过第二节新增检验、$\sigma_M<\theta$ 几乎处处，则 $R(\rho_M,\sigma_M)$ 几乎处处成立。因 R 是 $V_{\Gamma+1}$ 中的一阶断言，全部 $B$ 及见证图皆为其元素，可用作一阶变元。关于 $V_\Gamma$ 的真值可由 $V_\Gamma$ 的子集编码，故初等性也能在这一层表达。用第二节的 $W$ 及其完整坍缩即可。若 $U$ 还有原低端 club 测试，则 $V_\theta$ 是 ZF 加无界多个 R 底高度的传递集合模型。

因此把旧 08 的某一个全高样本另加该检验，会带来整个 R 的平稳反射。单有 R 而 θ 是最小 R 底高度时可排除该样本。没有证明一般旧 08 能通过新增检验。

## 4　不能略去的区别

若对每个 $M$ 已给定一个序列 $s_M\in{}^\omega M$，则原多值正规性逐坐标给出唯一常值，可数完备性已够合并。困难只在关系有多种可能见证时。依次固定可延拓的有限前缀亦不足，因给定关系未要求对前缀极限封闭。此外第二节只增加一个幂集。任意 $Y\subseteq V_{\gamma+1}$ 不必由它在 $V_{\gamma_n}$ 处的截段确定。
