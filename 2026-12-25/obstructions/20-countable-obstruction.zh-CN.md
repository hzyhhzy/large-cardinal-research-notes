# 20　临界点处的一列超滤排除全部低临界点自图

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

以下为 ZF 中的反证。它直接排除[第 53 篇](../main/53-down-to-p2.zh-CN.md)的两项局部假设。关键是选一列超滤，使通过这列超滤的全部低图，在外图下自动保持整列。这避开了高处真值和可数共尾的困难。

记 $V_\xi$ 为真实秩段。一切嵌入均对成员关系初等。若 $\kappa$ 是不可数正则基数，且没有从某个 $V_\xi$ 的子集到 $\kappa$ 的共尾映射，其中 $\xi<\kappa$，则称 $\kappa$ 为封闭高度。此时 $V_\kappa\models\mathrm{ZF}$。

## 定理

设 $h$ 为封闭高度，有足够高的初等嵌入

$$
e:V_a\longrightarrow V_b,\qquad
\operatorname{crit}(e)=h,\quad e(h)=L,
$$

其中 $a\ge h+\omega$，$b\ge L+\omega$，且 $L$ 是封闭高度。则存在 $h$ 上的一列超滤 $\vec D=(D_n:n<\omega)$，每一项直接取自 $e$，使下列结论成立。

若 $t:V_h\to V_h$ 初等，且

$$
\forall n<\omega\quad \operatorname{Fix}(t)\in D_n,
\qquad \operatorname{Fix}(t)=\{\alpha<h:t(\alpha)=\alpha\},
$$

则 $t$ 固定所有小于 $h$ 的序数。

尤其，在任何足以包含 $\vec D$ 及所涉集合（例如 $\gamma\ge h+\omega$）的 $V_\gamma$ 上，不存在同时固定 $h,\vec D$ 而临界点小于 $h$ 的初等自嵌入。无需吸收行。

## 一　局部比较秩

这里使用[第 26 篇第二节](../main/26-higher-motion.zh-CN.md)的思想，可对照 Goldberg 的 [Measurable cardinals and choiceless axioms，Theorem 4.2 和 Lemma 4.6](https://arxiv.org/pdf/2106.05916)。为免在 ZF 中把可数完备性当成良基性，完整给出本题所需的截断证明。

对 $\alpha<h$，令 $\mathcal W_\alpha$ 是 $\alpha$ 上所有在 $V_h$ 中良基的超滤。这指对每个 $\eta<h$，函数 $\alpha\to\eta$ 模该超滤的序数比较给出良序。主超滤也允许。在 $h$ 本身则令

$$
\mathcal W_h=\{D:D\text{ 是 }h\text{ 上的超滤且 }{}^h h/D\text{ 是良序}\}.
$$

这里没有要求对所有 $\eta$ 的函数都检验。

对 $\lambda\le h$，$D,E\in\mathcal W_\lambda$，定义 $D\triangleleft_\lambda E$，若有一列 $w=(w_\alpha:\alpha<\lambda)$，在 $E$ 几乎处处有 $w_\alpha\in\mathcal W_\alpha$，且

$$
A\in D\quad\Longleftrightarrow\quad
\{\alpha<\lambda:A\cap\alpha\in w_\alpha\}\in E
\qquad(A\subseteq\lambda).
$$

无效处可填空集。

首先，在 $\lambda<h$ 时，沿 $E$ 对这种 $w$ 求和自动得到 $\mathcal W_\lambda$ 中的超滤。超滤性质由左右互补和有限交直接得到。对 $\eta<h$ 和函数 $f:\lambda\to\eta$，把每个有效位置上的 $[f\restriction\alpha]_{w_\alpha}$ 换成其在当地商中的序数位置，无效处填零。各当地商的序型在 $V_h$ 中有统一序数上界，因为 $\lambda<h$ 且 $V_h\models\mathrm{ZF}$。所给函数模所得超滤的比较，由这一列序数模 $E$ 的比较保序且反映等号，故为良序。这里只在严格低于 $h$ 的位置用求和封闭。

其次，$\triangleleft_\lambda$ 良基。按 $\lambda$ 归纳，记较低层的秩为 $\rho_\alpha$，它们在 $V_h$ 内构造，故值均小于 $h$。固定 $E$。对任意 $D\triangleleft_\lambda E$ 的表示 $w$，取

$$
[\alpha\mapsto\rho_\alpha(w_\alpha)]_E
$$

在相应函数商中的位置。无效处填零。若 $\lambda<h$，所用局部秩在 $V_h$ 内有统一上界。若 $\lambda=h$，直接使用 $\vphantom{\lambda}^h h/E$。对所有表示的这些位置取最小值，记作 $r_E(D)$。

若 $B\triangleleft_\lambda D\triangleleft_\lambda E$，选一份使 $r_E(D)$ 取到的 $w$，再取 $B$ 经 $D$ 的一份表示 $v$。在 $E$ 几乎处处，$v\restriction\alpha$ 在 $w_\alpha$ 几乎处处有效。用 $v\restriction\alpha$ 沿 $w_\alpha$ 求和得到 $u_\alpha\in\mathcal W_\alpha$，且 $u_\alpha\triangleleft_\alpha w_\alpha$。代入两次求和公式，得到 $u$ 经 $E$ 表示 $B$。所以 $B\triangleleft_\lambda E$ 且 $r_E(B)<r_E(D)$。任一非空子集里先取一个 $E$，若它不是极小元，取其下方临时秩最小的成员，即得到极小元。不需要依赖选择。

由此有秩 $\rho_h$。上述全部定义和证明可在 $V_L$ 内从 $h$ 完成，低处超滤均按 $V_h$ 判断。因此 $\rho_h(D)<L$，且任何固定 $h$ 的初等自图 $p:V_L\to V_L$ 都保持这张秩函数。

## 二　移动超滤必严格升秩

令 $p:V_L\to V_L$ 固定 $h$，$t=p\restriction V_h$。若 $D\in\mathcal W_h$ 且 $\operatorname{Fix}(t)\in p(D)$，对任意 $A\subseteq h$，$A$ 与 $p(A)$ 在 $\operatorname{Fix}(t)$ 上一致，于是

$$
A\in D\quad\Longleftrightarrow\quad p(A)\in p(D)
\quad\Longleftrightarrow\quad A\in p(D).
$$

若 $p(D)\ne D$，则在 $p(D)$ 几乎处处有 $t(\alpha)>\alpha$。在这些位置令

$$
w_\alpha=\{A\subseteq\alpha:\alpha\in t(A)\}.
$$

对每个 $\eta<h$，把 $[f]_{w_\alpha}$ 送到 $t(f)(\alpha)$ 就把当地序数函数商保序嵌入序数。故 $w_\alpha\in\mathcal W_\alpha$。又

$$
A\cap\alpha\in w_\alpha
\quad\Longleftrightarrow\quad \alpha\in p(A)
$$

在这些位置成立，因为 $t(A\cap\alpha)=p(A)\cap t(\alpha)$。因此

$$
p(D)\ne D\quad\Longrightarrow\quad
D\triangleleft_h p(D)\quad\Longrightarrow\quad
\rho_h(D)<p(\rho_h(D)).
$$

特别地，只需固定 $D$ 的一个秩就能固定 $D$。

## 三　让每一项的秩由下一项保护

对 $\beta<L$ 定义

$$
W_\beta=\{A\subseteq h:\beta\in e(A)\}.
$$

$W_\beta\in\mathcal W_h$，因为 $[f]\mapsto e(f)(\beta)$ 把 $\vphantom{\lambda}^hh/W_\beta$ 保序嵌入 $L$。现在递归取

$$
D_0=W_h,\qquad D_{n+1}=W_{\rho_h(D_n)}.
$$

每一步都只有唯一输出。令

$$
Z=\{t:V_h\to V_h\text{ 初等且移动某个序数，且 }\forall n<\omega\ \operatorname{Fix}(t)\in D_n\}.
$$

$Z$ 在 $V_L$ 中可由 $h,\vec D$ 定义。它的定义里不出现 $e$。

取任意 $t\in Z$，令 $p=e(t)$。这里把图 $t$ 本身当集合取像，所以 $p:V_L\to V_L$ 初等，且 $p\restriction V_h=t$。对任意 $\beta<L$ 有

$$
\operatorname{Fix}(t)\in W_\beta
\quad\Longleftrightarrow\quad p(\beta)=\beta .
$$

由 $D_0$ 得 $p(h)=h$。再由各 $D_{n+1}$ 得 $p(\rho_h(D_n))=\rho_h(D_n)$，故第二节推出 $p(D_n)=D_n$。于是 $p$ 固定 $\vec D$ 整列，进而固定 $Z$。

若 $Z$ 非空，取其中临界点最小的 $t$。对应的 $p$ 既固定 $Z$，就固定 $\min\{\operatorname{crit}(s):s\in Z\}$。但 $p$ 延长 $t$，它恰好移动这个序数，矛盾。故 $Z$ 为空。

## 四　任何高处回应都无法同时固定这列

若 $q:V_\gamma\to V_\gamma$ 固定 $h,\vec D$，且临界点小于 $h$，则 $q$ 固定每个 $D_n$。令 $t=q\restriction V_h$。若 $\operatorname{Fix}(t)\notin D_n$，由第二节同样的 $w_\alpha$ 公式，直接得到 $D_n\triangleleft_h D_n$，矛盾。此处只用 $q(D_n)=D_n$ 和普通的集合取像，无需 $q$ 的定义域容纳 $\rho_h$。因此 $t\in Z$，与第三节矛盾。

特别地，一个能充当上述外图临界点的 $h$，不具备任意参数的 Berkeley 回应能力。$P_2$、[第 53 篇第三节](../main/53-down-to-p2.zh-CN.md)所说明的交叉及同临界点吸收配置若确实给出这两项局部假设，均由这一论证排除。
