# 反证 G 及 K。小源末图使测度秩填满满射界

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

**定理。** 在 ZF 中，[第 5 篇](../main/05-moving-heights.zh-CN.md)的 $G(h)$ 不成立。因此[第 6 篇](../main/06-marked-reindex.zh-CN.md)的 $K(h,H)$ 也不成立，不要求额外的高处挑战。

下面用到局部捕获的思想。可参照 M. E. Habič 和 R. Honzík 的 [Capturing sets of ordinals by normal ultrapowers](https://www1.cuni.cz/~honzikr/papers/capturing.pdf) 第 7、10 条。原文的论证涉及选择公理。以下在 ZF 中直接建立所需的低处同时上界，特别避免未经核对的超积选择。

## 一　只看一个有界高度的秩

固定封闭高度 $h$，令 $X_h=V_{h+1}$，$\Theta_h$ 是没有从 $X_h$ 的子集到它的满射的最小序数。记 $\mathcal B_h$ 为 $h$ 上满足 $Q_D={}^h h/D$ 良序的全部超滤 $D$，并记 $o(D)=\operatorname{otp}(Q_D)$。这里只看一个商，没有假定所有可数完备超滤良基。

$\mathcal F_h$ 表示其中含有 $h$ 上闭无界滤子的那些超滤。在 $\mathcal F_h$ 中定义 $D\prec W$，若有一列 $p_\alpha\subseteq\mathcal P(\alpha)$，在 $W$ 几乎处处是超滤且 $Q_{p_\alpha}$ 良序，并且

$$
D=\Sigma_W p=\{Y\subseteq h:\{\alpha:Y\cap\alpha\in p_\alpha\}\in W\}.
$$

注意局部 $p_\alpha$ 不要求正规，也不要求含闭无界滤子。

若 $D\prec W$，则 $o(D)<o(W)$。证明时令 $b(\alpha)=o(p_\alpha)$，无效处填零。有效处 $b(\alpha)<h$，否则一个低秩函数集的子集满射到 $h$，违反封闭性。对 $f:h\to h$，在有效且 $f[\alpha]\subseteq\alpha$ 处以 $g_f(\alpha)$ 表示 $[f\upharpoonright\alpha]_{p_\alpha}$ 在当地良序中的位置，其余处填零。所要求的闭包点集闭无界。故 $[f]_D\mapsto[g_f]_W$ 是到 $Q_W$ 中 $[b]_W$ 严格前段的保序单射。

取 $\prec$ 的**传递闭包**，以 $\rho$ 表示其良基秩。它良基因为 $o$ 严增。并有 $\rho(D)\le o(D)<\Theta_h$，后一式来自 $Q_D$ 本身是 $X_h$ 的部分满射像。任一 $W$ 的传递严格前驱都有低处编码。一次 $\Sigma$ 的系数列是一项 $X_h$ 编码，有限多次用有限标签合并即可。故对任意 $\gamma<\rho(W)$，存在一个 $P\in X_h$，使从 $W$ 开始按 $P$ 编码作有限次 $\Sigma$，所得超滤秩恰为 $\gamma$。这里用了传递良基关系的前段中出现每个较小秩。

## 二　UR 在测度一集上给出同时上界

定义 $B(h)$ 为下面的断言。本篇的 $B$ 只是局部记号，与第 9 篇不同。

> 对任意函数 $a:X_h\to\mathcal B_h$，有一个正规测度 $W\in\mathcal B_h$，使每个 $a(x)$ 都可写为 $\Sigma_Wp$，其中 $p$ 满足第一节的局部条件。若 $a(x)\in\mathcal F_h$，这便是 $a(x)\prec W$。

这个断言不使用 $\rho$，也不使用序型 $o$ 作为参数。检验 $Q_D$ 良序只需检查商关系全部非空子集是否有最小元，因此 $B(h)$ 只需 $h$ 上方有限层编码，在 $V_{h+\omega}$ 中绝对。

**引理。** 若 [UR](../main/00-baseline.zh-CN.md) 在 $h$ 成立，令 $U$ 是其端点测度，则 $U$ 几乎所有封闭 $\alpha<h$ 都满足 $B(\alpha)$。

反设失败集属于 $U$。按[第一层提升的局部取值](../main/03-one-lift.zh-CN.md)，对几乎所有失败位置一次取得一列反例 $a_\alpha$。这是允许的，因为各个反例的秩仅比 $\alpha$ 高有限层。将整列 $a$ 和它确为反例的位置集 $S\in U$ 合并为一个低处输入，其回应行的临界点记作 $d$。由端点集与 $S$ 相交并保持 $S$，有 $d\in S$。

取此行的任一图 $k$，并令 $W=\{Y\subseteq d:d\in k(Y)\}$。$W$ 为正规测度，且 $Q_W$ 由 $[f]\mapsto k(f)(d)$ 保序嵌入 $k(d)$。对任意 $x\subseteq V_d$，令 $p_\alpha=a_\alpha(x\cap V_\alpha)$（无效处填空）。由于 $k$ 保持整列的谓词，$k(a\upharpoonright d)(d)=a_d$，且 $k(x)\cap V_d=x$。故

$$
k(p)(d)=a_d(x).
$$

这是一个超滤且相应的商良序。由 $W$ 的定义，几乎处处 $p_\alpha$ 为当地合格超滤。对 $Y\subseteq d$ 代入 $k(Y)\cap d=Y$，得 $\Sigma_Wp=a_d(x)$。由此同一个 $W$ 同时给出每个 $a_d(x)$ 的求和表示，矛盾。

## 三　末图令同时上界在顶端成立

若 [ $E_\omega(h)$ ](../main/01-terminal.zh-CN.md) 成立，取任一行首个位置 $d$ 和对应末图 $F:V_{d+\omega}\to V_{h+\omega}$。若 $B(h)$ 不成立，则每个这样的 $d$ 都失败。同行低图再把失败搬到整条端点集上，因为每个低位置的 $B$ 都可在 $V_h$ 正确判断。这与第 2 节矛盾。因此 $B(h)$ 成立。

由[小源图引理](02-small-source.zh-CN.md)，$h$ 上所有 $h$ 完备超滤可良序。这里小源与目标高度分别为 $d+\omega,h+\omega$，各有限层都有余量。令

$$
\lambda_*=\sup\{\rho(W)+1:W\text{ 是 }h\text{ 上的正规测度且属于 }\mathcal B_h\}.
$$

至少有一个这样的测度，因为可将 $B(h)$ 应用于常值为主超滤的函数。若 $\lambda_*<\Theta_h$，取一张满射 $q:X_h\to\lambda_*$。对每个 $\xi<\lambda_*$，在上述固定良序中取第一个秩不小于 $\xi$ 的合格正规测度 $W_\xi$。将 $B(h)$ 用于 $x\mapsto W_{q(x)}$，得到一个严格大于所有这些秩的合格正规测度，矛盾。故

$$
\boxed{E_\omega(h)\quad\Longrightarrow\quad
\lambda_*=\Theta_h.}
$$

这是条件结论，本节本身没有排除 $E_\omega$。

## 四　全后继移位迫使同一秩被所有图移动

现在假设 $G(h)$。它蕴涵 $E_\omega(h)$。选一处足够高的目标 $\theta$，使 $V_\theta$ 从 $h$ 正确计算 $\mathcal B_h,\prec,\rho,\Theta_h$，并包含这些对象及其上足够多的有限层。这样的高度存在，因为各处只检验给定集合、其子集、秩函数和序数运算。对 $\Theta_h$ 可令 $\theta$ 大于真实 $\Theta_h+\omega$ 与所有所需见证的秩，如此每个从 $X_h$ 的子集到较小序数的函数都在其中。

对每个 $P\in X_h$，令 $j_P$ 是把每个 $i<h$ 送到 $i+1$，固定末点 $h$ 的那张自图。它固定 $h,P$ 以及以上所有从 $h$ 定义的对象。不同输入在这个目标上有同一个正规测度 $U$ 包含其列不动点集。且 $U\in\mathcal B_h$，由小源图引理可知。

对任一 $j=j_P$，它移动 $U$ 几乎所有点。因此[固定点反证](../main/23-shift-no.zh-CN.md)说明 $j(U)\ne U$。若一个含闭无界滤子的 $D\in\mathcal B_h$ 满足 $j(D)\ne D$，则 $j$ 移动 $j(D)$ 几乎所有点。否则对 $Y\subseteq h$，$Y$ 和 $j(Y)$ 在 $j(D)$ 下等值，而 $j(Y)\in j(D)$ 等价于 $Y\in D$，矛盾。在移动处令

$$
p_\alpha=\{Y\subseteq\alpha:\alpha\in j(Y)\}.
$$

它是超滤，且 $Q_{p_\alpha}$ 保序嵌入 $j(\alpha)$。直接代入有 $D=\Sigma_{j(D)}p$，故 $D\prec j(D)$。特别地，若 $\rho(D)$ 被 $j$ 固定，$D$ 也被固定。

## 五　共同不动点

记 $\beta=\rho(U)<\Theta_h$。所有 $j_P$ 均移动 $\beta$。递归构造 $\gamma_0=\beta+1$，

$$
\gamma_{n+1}=\sup_{P\in X_h}j_P(\gamma_n)+1,\qquad
\lambda=\sup_{n<\omega}\gamma_n.
$$

每一步还同时维护一张从 $X_h$ 的子集满射到 $\gamma_n$ 的函数 $s_n$。起点由 $\beta+1<\Theta_h$ 只选一次。已有 $s_n$ 时，所有 $j_P(s_n)$ 同时给出到 $j_P(\gamma_n)$ 的部分满射。用两列输入 $(P,Q)$ 输出 $j_P(s_n)(Q)$，再用一个标签装入新加的一点，得到 $s_{n+1}$。故每步均严格低于 $\Theta_h$。同样把所有 $s_n$ 用自然数作标签合并得 $\lambda<\Theta_h$。这不依赖可数选择或 $\Theta_h$ 正则。

每张图都保持可数上确界，所以

$$
\lambda\le j_P(\lambda)=\sup_{n<\omega}j_P(\gamma_n)\le\lambda.
$$

由秩上确界和传递性取 $D\in\mathcal F_h$ 使 $\rho(D)=\lambda$。所有 $j_P$ 固定 $D$。又因 $\beta<\lambda$，取一项低处码 $P\in X_h$，使从 $D$ 按这项编码作有限次 $\Sigma$ 得到秩恰为 $\beta$ 的超滤。$j_P$ 既固定 $D$，又固定 $P$，所以固定 $\beta$，矛盾。

由此 $G(h)$ 不成立。若有 $K(h,H)$，则由[第 6 篇](../main/06-marked-reindex.zh-CN.md)在 $V_H$ 内有 $G(h)$，同样矛盾。
