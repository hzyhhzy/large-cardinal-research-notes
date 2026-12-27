# 45　在满射界上出现的第二个临界点

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

这是从[读出任意输入](../extensions/21-crossed-point.zh-CN.md)得到的结构后果。这里的目标是找出比原高度 $h$ 大得多、但又不是另一座封闭高度的位置，考察它本身有何反射性质。

设 $h$ 是封闭高度，$X=V_{h+1}$，$\Lambda=\Theta(X)$，其中 $\Theta(A)$ 指不存在从 $A$ 的子集满射到它的最小序数。$X$ 可编码其任意固定有限次乘积。背景为 ZF。

## 一　一个可核查的分解

设 $e:V_{\theta+\omega}\to V_\tau$ 初等，$\operatorname{crit}(e)=h$，$H=e(h)>\theta+\omega$，$\theta>h+\omega\cdot 3$。令

$$
U=\{Y\subseteq h:h\in e(Y)\}.
$$

只要求[第 33 篇](33-readout.zh-CN.md)的 $N(h,U)$，即每个谓词分开有一条吸收行，端点集属于 $U$。特别地[第 34 篇](34-self-measure.zh-CN.md)的记录够用。

置

$$
B_e=\{e(f)(h):f:h\to V_h\}.
$$

有

$$
B_e\prec V_H,\qquad V_{h+1}\subseteq B_e,\qquad V_{h+1}\in B_e .
$$

证明。$H$ 是封闭高度，$V_H$ 满足 ZF。对任一给定公式和有限多个 $e(f_j)(h)$，把 $V_H$ 上的判断沿 $e$ 的定义读到 $h$ 处，正等价于 $U$ 几乎所有 $\alpha$ 在 $V_h$ 中用相应 $f_j(\alpha)$ 作参的判断。源、目标均留出确定集合满足关系所需的秩。对存在公式，各 $\alpha$ 处的可行见证组成 $V_h$ 的一个子集。用[局部取值](03-one-lift.zh-CN.md)可在 $U$ 大集上同时取值，其他位置填空。所得函数的像在 $h$ 处求值就是所求见证。这给出初等性，在无选择背景中没有直接假定任意超积的 Łoś 定理。

每个 $x\subseteq V_h$ 可用 $\alpha\mapsto x\cap V_\alpha$ 读出，$h$ 可用恒等函数读出，进而可在 $V_H$ 中定义 $V_{h+1}$。证毕。

把 $B_e$ 按成员关系塌缩成传递集 $M_U$，以 $i:M_U\to V_H$ 表示逆塌缩。它等同于 $V_h$ 按 $U$ 的函数超积经良基塌缩得到的传递集，因而 **$M_U$ 只依赖于 $U$**。其中

$$
M_U\models\mathrm{ZF},\qquad
V_{h+1}\subseteq M_U,\quad V_{h+1}\in M_U,\qquad
i\restriction V_{h+1}=\mathrm{id}.
$$

若把常值函数给出的图记为 $j_U:V_h\to M_U$，则 $i j_U=e\restriction V_h$。

$M_U$ 的高度为 $o(U)=\operatorname{otp}({}^h h/U)$，因为序数正是几乎处处取序数值的代表给出的。商由 $[f]\mapsto e(f)(h)$ 良序化。函数 $h\to h$ 由 $h$ 的子集编码，所以

$$
o(U)<\Theta(\mathcal P(h))\le\Lambda<H .
$$

最后一项因为 $X$ 在 $H$ 下有界，$H$ 封闭，且更大的低秩集合已经能编码从 $X$ 出发的各种预良序。具体地，若 $X$ 的子集能满射到每个 $\gamma<H$，用 $X$ 的各部分预良序的长度就在低秩集合上给出共尾映射，矛盾。

## 二　临界点和上层子集的精确描述

令

$$
\pi(U)=\Theta(X)^{M_U}.
$$

注意这里的 $X$ 与外部是同一个集合。则

$$
\boxed{
h<\operatorname{crit}(i)=\pi(U)<o(U)<\Lambda,\qquad
i(\pi(U))=\Lambda,\qquad B_e\cap\Lambda=\pi(U).
}
$$

$V_H$ 对外部 $\Theta(X)$ 的计算正确，故有中间那条像等式。若 $\alpha<\pi(U)$，在 $M_U$ 中取 $X$ 的某个子集到 $\alpha$ 的满射。其定义域被 $i$ 逐点固定，像函数的定义域也恰为同一子集，因为 $i(X)=X$。于是 $i(\alpha)=i[\alpha]$，从小到大归纳得到 $i(\alpha)=\alpha$。此后用严格保序即得方框。$h<\pi(U)$ 也由在 $M_U$ 中 $h$ 的子集可用于编码 $h+1$ 得到。

同理 $i$ 固定在 $M_U$ 中的每个 $X$ 的子集。因此能完全描述读出的这一层。

$$
\begin{aligned}
\mathcal P(X)\cap B_e
&=\mathcal P(X)\cap M_U\\
&=\left\{\left\{x\subseteq V_h:
\{\alpha<h:x\cap V_\alpha\in z_\alpha\}\in U\right\}:
z_\alpha\subseteq V_{\alpha+1}\right\}.
\end{aligned}
$$

的确，最后一行正是 $e(z)(h)$。反之若取值为 $X$ 的子集，则可在 $U$ 大集上将代表写成所需的形式。记此族为 $\Gamma_U$。$U$ 本身是 $X$ 的子集，但 $U\notin\Gamma_U$，由[截断对角论证](40-measure-chain.zh-CN.md)可知。

## 三　任意高输入给出的反射

现在只再要求每个集合 $x$ 都有一份上述记录使 $x\in B_e$；可把所需的任意高度和其他参数打包进 $x$。[第 21 篇](../extensions/21-crossed-point.zh-CN.md)的 $Y^\circ_{\rm read}(h)$ 是充分条件。

对任意给定的 $\gamma>\Lambda+\omega$ 和 $p\subseteq V_\gamma$，选择记录使 $\gamma,p\in B_e$。令 $\bar\gamma=i^{-1}(\gamma)$，$\bar p=i^{-1}(p)$。有

$$
i:(V_{\bar\gamma}^{M_U},\in,\bar p)\longrightarrow (V_\gamma,\in,p)
$$

初等，且

$$
\pi(U)<\bar\gamma<o(U)<\Lambda,\qquad i(\pi(U))=\Lambda.
$$

整个源结构是 $X$ 的部分满射像，因其元素均可用 $h\to V_h$ 的图编码。源是传递的，包含全部 $V_{h+1}$，但一般不能用真实 $V_{\bar\gamma}$ 替换。事实上，$U$ 正是一个缺失的低层集合。

给定任何集合 $a$，下列集合

$$
\{\pi(U):\text{有一份上述记录，且 }a\in B_e\}
$$

在 $\Lambda$ 中平稳。取任意闭无界集 $C\subseteq\Lambda$，要求 $a,C$ 同时在 $B_e$ 中。对每个 $\xi<\pi(U)$，$C$ 中大于 $\xi$ 的首项由初等性也在 $B_e$，故小于 $\pi(U)$。所以 $\pi(U)\in C$。在本节假设下 $\Lambda$ 正则，证明见[满射界长链](../extensions/24-long-chain.zh-CN.md)的第 2 至 4 节，那里只需可按读出要求取得导出测度，固定像行无需另外用于链的计算。

更具体地，任给一个长度 $\Lambda$ 的结构列 $(R_\xi)_{\xi<\Lambda}$，每个 $R_\xi$ 是 $X$ 的子集。若把这列作为 $a$，则在上述平稳多个截点处，每个 $\xi<\pi(U)$ 都有 $R_\xi\in\Gamma_U$。若该列是正规测度列，还得到逐项的直接求和表示。若该列在所有下标共同满足 $R_\xi\in\Gamma_{R_\eta}$（$\xi<\eta$），这也不说明 $\pi(U)$ 必是某个指定测度的序号。
