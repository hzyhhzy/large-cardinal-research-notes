# 在 $\Theta_B$ 处排除细可数完备超滤子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[主稿 20](../main/20-single-nonreflection.md)、[21](../main/21-shift-coloring.md) 的着色还排除可数完备的尾段超滤子。本稿把这一点用于 [主稿 10](../main/10-canonical-transfer.md) 的 $K_0$ 和 $K$，以及 [确定性 09](../determinacy/09-i0-low-ranks.md) 的另一底集。这里 $\Theta_B$ 逐个模型计算，不预设它等于 $M=L(V_{\lambda+1})$ 的 $\Theta$。

## 1　从着色到紧致性上界

**引理（ZF）。** 设 $\theta$ 为极限序数，$h:[\theta]^2\to\omega$ 满足

$$
   h(\alpha,\beta)\le\max\{h(\alpha,\gamma),h(\beta,\gamma)\}
                 \quad(\alpha<\beta<\gamma<\theta),
$$

且在每个无界子集的对上颜色无界。则 $\theta$ 上不存在包含所有尾段的可数完备超滤子。

若 $U$ 是这样的超滤子，每个 $\alpha<\theta$ 有唯一 $n_\alpha<\omega$ 使

$$
                  \{\gamma>\alpha:h(\alpha,\gamma)=n_\alpha\}\in U.
$$

对任何 $\alpha<\beta$，两个大集相交即给 $h(\alpha,\beta)\le\max(n_\alpha,n_\beta)$。再按 $n_\alpha$ 分成可数块，其中一块属于 $U$，这块无界且颜色有界，矛盾。

因此当 $\operatorname{cf}(\theta)>\omega$ 时，$[\theta]^{\le\omega}$ 上没有可数完备细超滤子，按 $s\mapsto\sup s$ 推前即可。同样排除以任何一族有界子集为底的细可数完备超滤子。这里不需要正规性。若某集合 $Z$ 满射到 $\theta$，按样本的直接像推前，$Z$ 上也不存在这样的细超滤子。

## 2　适用的模型和移位

采用主稿 10 的外部 I0 假设，$\lambda$ 是临界列上确界。取以下任一 $P$。

* $P=K_0=L(B)$ 或 $P=K=L(B)[F_W]$，其中 $W=N^{V_\lambda}$，$B=V_{\lambda+1}^P$，沿用主稿 10 的输入。
* 取 games 09 的 $W^*$ 和相应的 $B^*,K_0^*$ 或其带外部 club 谓词的版本，以下仍记 $W,B$。沿用该稿及主稿 10 的相应转移。这个结论不要求已在 $P$ 中构造 $W$ 上的测度。

记 $a$ 为带谓词时外部 $W$ 上 club 谓词在 $P$ 中的迹。这是一个集合，因为谓词可在 $P$ 的 $\mathcal P([W]^{\le\omega})$ 上截断。不带谓词时令 $a=\varnothing$。记 $\mathrm{OD}_a$ 为允许把 $a$ 作为**整体**参数的序数定义类，全部在 $P$ 中计算。可以在定义中使用 $B,W$，因为它们是 $P$ 的秩截段。每个 $P$ 的对象由序数、$a$ 及有限个 $B$ 参数定义。带谓词的情形可用 $a$ 在 $P$ 中逐层重算原构造。有限元组可用一个 $B$ 元素编码。

取外部 $M=L(V_{\lambda+1})$ 的 proper I0 嵌入及其有限移位 $J_n$，如 [主稿 19 §2](../main/19-i0-nonreflection.md) 和 [Schlutzenberg，Theorem 4.2 及 §6](https://arxiv.org/pdf/2006.01077#page=20)。逐项有外部初等映射

$$
        e_n=J_n|P:P\to P,\quad e_n(\lambda,B,W,a)=(\lambda,B,W,a),
        \quad c_n=\operatorname{crit}(e_n),\quad
        e_n(c_{n+k})=c_{n+k+1}.
$$

各 $J_n$ 固定 $P$ 的定义及相关参数。后一种底集的递归谓词由 games 09 在 $V_{\lambda+1}$ 上无参数指定，故也被固定。所有序数都被充分晚的每个移位固定。对原底集，10 的低秩逼近给每个 $J_n|W$ 的图在 $B$。对后一种底集，可用 games 09 的式 (1)，因为每个移位固定递归谓词，临界点 $c_n$ 属该稿的 $E$，且在 $E$ 的序号是 $c_n$。

所有图 $J_n|W$ 的序列在 $P$ 中，由 10 的外部可数 $B$ 列编码即可。因而 $P$ 中也有整个 $(c_n:n<\omega)$ 和 $(e_n|B:n<\omega)$。后一个序列按有界限制取并计算，使用 $e_n[\lambda]$ 在 $\lambda$ 共尾。

## 3　不依赖整张移位图的局部表

在 $P$ 中令 $\theta=\Theta_B$，即第一个不被 $B$ 满射的非零序数。按定义 $\theta>\lambda$。每个 $0<\beta<\theta$ 有一个 $\mathrm{OD}_a$ 满射 $\pi_\beta:B\to\beta$。把原满射定义所需的 $B$ 参数吸收到输入中，错误参数用默认值处理。总取最小成功定义码，得到 $\mathrm{OD}_a$ 的整张表。定义码通过秩截段的满足关系计算。若有 $B\to\theta$ 的共尾映射，配这张表就有 $B\times B\twoheadrightarrow\theta$，矛盾。故 $\theta$ 正则，且任何 $B\to\theta$ 的值域有界。令 $\pi_0$ 为空的部分函数。

每个 $\theta$ 上的 club $C$ 都包含一个 $\mathrm{OD}_a$ club。取 $C$ 的下一点函数的一个定义，保留序数和 $a$，让额外的 $B$ 参数变化。对每个输入取所有正确函数的输出加一后的上确界，错误参数置零。得到 $\mathrm{OD}_a$ 的逐点上界，取其极限闭点集即得所需 club。

因此

$$
       A=\{\delta<\theta:\text{有 }\mathrm{OD}_a\text{ 的严格递增共尾函数 }
                                           \lambda\to\delta\}
$$

平稳。给定上述子 club，取其最初 $\lambda$ 项的上确界即可。为每个 $\delta\in A$ 由最小定义码指定一个见证 $f_\delta$。由于 $(c_n)$ 在 $\lambda$ 共尾，$\delta$ 在 $P$ 中有可数共尾度。$A$、表 $(f_\delta)$ 和 $(\pi_\beta)$ 作为整体都被各 $e_n$ 固定。这个版本直接用长度 $\lambda$ 的序列，不需要先证明 $\lambda$ 在相对 HOD 正则。

在 $P$ 中令 $g_{\beta,n}$ 为

$$
                   \pi_\beta[(e_n|B)[B]]
$$

的递增枚举，若序型不为 $\beta$ 则不定义。若 $e_n(\beta)=\beta$，由满射和表的固定性，恰好有 $g_{\beta,n}=e_n|\beta$。全部候选表都在 $P$ 内，不用判定哪些是真实限制。

称有定义的 $g=g_{\beta,n}$ 合格，若对每个 $\delta<\beta$ 满足三条。

1. 若 $\operatorname{cf}^P\delta=\omega$，则 $g(\delta)=\sup g[\delta]$。
2. 若 $g(\delta)=\delta$，则 $g_{\delta,n}$ 有定义且等于 $g|\delta$。
3. 若 $\delta\in A$ 且 $g(\delta)=\delta$，则对每个 $k<\omega$ 有

$$
         g(f_\delta(c_{n+k}))=f_\delta(c_{n+k+1}).
$$

每个 $e_n(\beta)=\beta$ 的位置都合格。第一条由可数共尾列的连续性，后两条由两张表的固定性。

## 4　着色

按 [主稿 21](../main/21-shift-coloring.md)，若某个 $\gamma>\beta$ 处的合格 $g_{\gamma,n}$ 满足 $g_{\gamma,n}[\beta]\subseteq\beta$，令 $p_{\beta,n}=g_{\gamma,n}|\beta$，否则不定义。

验证唯一性。零序数时显然。后继 $\beta=\xi+1$ 时两候选都固定 $\xi$，用第 2 条。共尾度 $\omega$ 时两候选在 $\beta$ 处由第 1 条固定 $\beta$，再用第 2 条。共尾度不可数时，在 $\beta$ 中从任意点起反复取严格大于两个像的点，$\omega$ 步的上确界仍在 $\beta$ 内。由第 1 条它是两图共同不动点，由第 2 条两图在这些点以下一致。这样的点无界，故仍唯一。若 $\alpha<\beta$ 且 $p_{\beta,n}[\alpha]\subseteq\alpha$，同一见证还给 $p_{\alpha,n}=p_{\beta,n}|\alpha$。

现在设

$$
       h(\alpha,\beta)=\min\{n:\forall m\ge n\
          (p_{\beta,m}\text{ 有定义且 }p_{\beta,m}[\alpha]\subseteq\alpha)\}.
$$

充分晚的移位固定 $\alpha,\beta,\beta+1$，所以最小值存在。给 $\alpha<\beta<\gamma$，令 $m\ge\max(h(\alpha,\gamma),h(\beta,\gamma))$。上一段得到 $p_{\beta,m}=p_{\gamma,m}|\beta$，故 $p_{\beta,m}[\alpha]\subseteq\alpha$。这证明第 1 节的不等式。

若无界 $U\subseteq\theta$ 上全部颜色至多 $n$，取 $\delta\in A\cap\operatorname{acc}U$，$\beta\in U\setminus(\delta+1)$。令 $g$ 为 $p_{\beta,n}$ 的合格见证。对每个 $\alpha\in U\cap\delta$，有 $g[\alpha]\subseteq\alpha$。这些 $\alpha$ 在 $\delta$ 无界，故 $g[\delta]\subseteq\delta$，第 1 条给 $g(\delta)=\delta$。第 3 条使 $f_\delta(c_n)$ 的轨道共尾于 $\delta$，与任一大于 $f_\delta(c_n)$ 的上述 $\alpha$ 相冲突。

## 5　结论和局限

各个 $P$ 中的 $\Theta_B$ 不承载任何包含尾段的可数完备超滤子。因此 $\omega_1$ 不满足 $\Theta_B$ 上的细可数完备超滤子形式的强紧性。$V_{\lambda+2}^P=\mathcal P^P(B)$ 也不能有这样的细超滤子，因为将 $B$ 上预良序编码为 $B$ 的子集并读取序型，得到 $\mathcal P^P(B)\twoheadrightarrow\Theta_B$。

[确定性 14](../determinacy/14-measure-sharp.md) 排除 $K_0,D$ 中 **$B$** 上的正规细测度。本稿在更高的 **$\Theta_B$** 和 **$\mathcal P(B)$** 上连正规性的要求也去掉，并覆盖 10 的原 $K$。它未排除 $B$ 上的非正规细超滤子。实际上有 $W$ 测度时，[交叉核查中的乘积](../cross-checks/ad/02-set-base-obstruction.md) 恰给 $B$ 上的非正规细可数完备超滤子。

## 6　精确分类

对任意集合 $Z$，用 $\mathsf F(Z)$ 表示 $[Z]^{\le\omega}$ 上有细、可数完备的超滤子，**不要求正规性**。

**定理。** 若第 2 节的 $P$ 中有 $W$ 上的正规细可数完备测度，则对每个非空 $Z\in P$，在 $P$ 内有

$$
             \mathsf F(Z)
       \ \Longleftrightarrow\  B\twoheadrightarrow Z
       \ \Longleftrightarrow\  \neg(Z\twoheadrightarrow\Theta_B).
$$

前件适用于主稿 10 的原 $K$，也适用于 [确定性 13](../determinacy/13-bounded-memory.md) 的 $K_0^*$。空集用主超滤子即可。

首先 $\mathsf F(Z)$ 排除 $Z\twoheadrightarrow\Theta_B$，这是第 1 至 5 节。反过来，在 $P$ 中固定满射 $v:\eta\times B\to Z$，其中 $\eta$ 是序数，存在性由第 2 节的定义码给出。对 $z\in Z$ 令

$$
                   r(z)=\min\{\xi:\exists b\in B\ v(\xi,b)=z\}.
$$

若 $\operatorname{otp}(r[Z])\ge\Theta_B$，则读出 $r(z)$ 在值域良序中的位置，截去过大的值，就有 $Z\twoheadrightarrow\Theta_B$。若这个序型较小，则 $B\twoheadrightarrow r[Z]$。把 $v$ 限在 $r[Z]\times B$，与 $B\twoheadrightarrow B\times B$ 合成即得 $B\twoheadrightarrow Z$。

最后，在 $P$ 中由已有的 $W$ 测度 $U$ 取可数 $a\subseteq W$。非空时 $a^\omega$ 是 $\mathbb R$ 的满射像，故也是 $W$ 的满射像。由 [02 §1](02-small-boards.md) 唯一确定推前的正规细测度 $U_{a^\omega}$，无需同时选枚举。空集采用相应的主超滤子。令

$$
     A\in Q\iff
     \{a\in[W]^{\le\omega}:A\cap[a^\omega]^{\le\omega}\in U_{a^\omega}\}\in U,
            \qquad A\subseteq[W^\omega]^{\le\omega}.
$$

按定义，$Q$ 是可数完备超滤子。对固定 $x\in W^\omega$，由细性及可数完备性，几乎所有 $a$ 包含其值域。此时 $x\in a^\omega$，内层细性保证 $Q$ 细。$W^\omega$ 满射到 $B$，例如逐段限制后取并，非合格输入置空。再沿 $B\twoheadrightarrow Z$ 推前给 $\mathsf F(Z)$。这一步只用直接像，完全保留 [交叉核查 所指出的正规性障碍](../cross-checks/ad/02-set-base-obstruction.md)。

特别地，所有非零序数中恰好是 $\Theta_B$ 以下的那些有此细可数完备超滤子。$B$ 本身是这一分类和 [确定性 14](../determinacy/14-measure-sharp.md) 之间的严格差别所在，在 $K_0^*$ 内 $\mathsf F(B^*)$ 成立而相应的正规版本失败。

**对 $D$ 的限制。** [主稿 12](../main/12-determinacy-with-i0.md) 的 $D$ 保持 $\mathcal P(B)$，故由预良序编码有 $\Theta_B^D=\Theta_B^{K_0}$，且上述下界传递，只要 $K_0$ 中有 $W$ 测度。$D$ 中的新增可数序列对由 $B$ 编码的集合族亦不造成问题，因为此时可将可数交的族本身编码为 $B$ 的子集。也可在 $D$ 中直接重做乘积。不可据此把第 5 节的上界传入 $D$。无界集 $U\subseteq\Theta_B$ 未必由一个 $B$ 的子集编码。相反，在 $D$ 中已有给定 proper 嵌入的 $\Theta_B$ 限制，主稿 21 的机制说明原着色的无界性会遇到实质障碍。
