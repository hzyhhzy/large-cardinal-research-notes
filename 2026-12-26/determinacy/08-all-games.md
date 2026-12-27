# 从一个 Vopěnka 基数到任意集合上的弱准确定性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

**条件性论证。** 假设 ZFC 和一个 Vopěnka 基数 $\theta$，使用手稿 *A canonical model of set theory* 及 [02](02-external-games.md)、[07](07-descent.md) 的论证。则有高度 $\theta$ 的传递集模型满足

$$
   \mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}
    +\text{有真类多个 extendible 基数}
    +\text{普遍弱准确定性}.
$$

此处普遍弱准确定性取 [Taranovsky 指出的定义](https://mathoverflow.net/questions/480783/a-version-of-determinacy-for-all-sets)。对每个非空集合 $X$、每个 $A\subseteq X^\omega$，在交替出一项、I 以 $A$ 为获胜集的完全信息游戏中，某方有获胜弱准策略。该方每次可以请裁判从它提出的非空集中任选一元，依回答落子，并可保留此前回答。每种对手与裁判的行动都须使该方取胜。所有策略与辅助资料均为模型中的集合。在 DC 下至多一方有这样的策略。

所构造的模型是下降列的一个极限交。尚未由此断言原手稿的第一个 $N$ 自身满足普遍弱准确定性。本稿最需外部复核的输入为 [07](07-descent.md) 的逼近与两份泛型比较，及 [02](02-external-games.md) 在不可数离散字母表上的树生产。

## 1. 预先写下全列

在外层 ZFC 中作长度 $\theta$ 的集合递归

$$
 M_0=V_\theta,\qquad M_{s+1}=F(M_s),\qquad
 M_t=\bigcap_{s<t}M_s\quad(t>0\text{ 为极限}).
$$

这里 $F$ 就是 07 第 4 节的无参数一阶定义。在尚未核实输入公理时，直接在给定的集合结构中解释这条固定公式，得到该结构的一个子集。如此递归无论如何可作，整个列先天地下降。后面才证明每次都符合 07 的条件。以下记 $(M_s)_\alpha=M_s\cap V_\alpha$。

令 $P\subseteq V_\theta$ 编码关系 $(s,x)\mapsto x\in M_s$，例如用通常有序对。用 [Brooke-Taylor, Definition 6, Proposition 7](https://arxiv.org/pdf/1003.4707#page=4) 记 $E$ 为所有对 $P$ 在 $\theta$ 以下 extendible 的基数。也就是 $\delta\in E$ 当且仅当对每个 $\delta<\nu<\theta$，存在 $\nu'<\theta$ 和

$$
   j:(V_\nu,\in,P\cap V_\nu)\longrightarrow
     (V_{\nu'},\in,P\cap V_{\nu'})
$$

初等，$\operatorname{crit}(j)=\delta$，$j(\delta)>\nu$。

$E$ 在 $\theta$ 中平稳。给定任一 club $C\subseteq\theta$，把 $P,C$ 共同编码，应用所引命题。所得临界点 $\delta$ 是 $C$ 的极限点。否则存在 $\xi<\delta$ 使 $C$ 中严格大于 $\xi$ 的最小元 $\zeta\ge\delta$。取定义域高度大于 $\zeta+\omega$ 的嵌入，则由最小性 $j(\zeta)=\zeta$，但又 $j(\zeta)\ge j(\delta)>\zeta$。取有序对编码时可总将域高度略加大后再限制，以保留所有需用的谓词。

递增枚举 $E=\{\delta_r:r<\theta\}$。下标中的 $2\cdot t$ 表示序数乘法，左因子是 $2$。它在极限 $t$ 连续，且 $2\cdot(t+1)=2\cdot t+2$。

## 2. 要归纳的嵌入限制

除 $M_t$ 为包含全部小于 $\theta$ 的序数、对外部可数列闭的传递 ZF 模型外，还同时证明如下断言。对每个 $r\ge 2\cdot t$，每个如上临界点为 $\delta_r$ 的 $P$-嵌入 $j$，和任意 $\delta_r<\alpha$ 满足 $\alpha+\omega<\nu$，都有

$$
                         j\upharpoonright (M_t)_\alpha\in M_t.       \tag{1}
$$

这里 $j$ 是外层给出的任一个见证。因 $j$ 保持 $P$，它把 $(M_t)_\alpha$ 初等地映入 $(M_{j(t)})_{j(\alpha)}$。这可由秩截段上相对化公式的真值直接核对。若 $\delta_r>t$，它固定 $t$，于是 (1) 给出 $M_t$ 中的真正 extendibility 见证。若 $\delta_r=t$，仍只要求 (1) 的成员关系。此时目标在更晚的层，这正是第 5 节要用的情况。

有了第 $t$ 步的上述断言，就有足够多可用于 07 的截段界。事实上，所有 $r\ge 2\cdot t+1$ 的 $\delta_r$ 都在 $M_t$ 中 extendible。对任一所需域高度，只需在外层取略大的域，再用 (1)。在外层有 club 多个 $\beta<\theta$ 满足 $(M_t)_\beta\prec M_t$。取外部 Skolem 函数，$\theta$ 的强不可达性保证所有低秩输入的像都有界，取闭包点即可。于是与 $E$ 的尾部相交后，仍有平稳多个 $\beta$ 在 $M_t$ 中为 07 第 1 节的截段界。再交这些界的极限点 club，即得无界多个选取点。只需固定的 $\Sigma_3$ 正确度在 $M_t$ 里可表达。

开头 $M_0=V_\theta$ 满足要求，(1) 由其秩界立即成立。每一步的可数闭性都给出 DC。在 $M_1$，由 07 有 $\mathrm{AD}_{\mathbb R}$。对任何往后的 $M_t$，一经建立 ZF 和可数闭性，便有 AD。因为 $M_t$ 中每个实数集在 $M_1$ 中有整数博弈的实数策略，而所有实数都保留。于是 $\mathrm{DC}_{\omega_1}$ 失败，否则可同时为每个可数序数选一实数码，违反 AD。所以每次用 07 均满足其开头关于选择的假设。

## 3. 后继步

设第 $t$ 步成立。由 07，$M_{t+1}$ 满足所需 ZF 和可数闭性。这里可数闭性先相对于 $M_t$，再用 $M_t$ 的外部可数闭性。取

$$
                      d=\delta_{2\cdot t+1},\qquad r\ge 2\cdot t+2.
$$

则 $d$ 在 $M_t$ 中 extendible，且 $d<\delta_r$。取临界点为 $\delta_r$ 的 $j$ 和 $\alpha$ 如 (1)。$j$ 固定 $t,t+1$。设

$$
                         B=j\upharpoonright(M_{t+1})_\alpha .
$$

由归纳假设，$j\upharpoonright(M_t)_\alpha\in M_t$，而 $M_{t+1}$ 在 $M_t$ 中可定义，故 $B\in M_t$。$j$ 保持列的谓词，所以 $B\subseteq M_{t+1}$，把函数看成有序对集合。

用 07 第 1 节第 3 条检验 $d$-逼近。给定 $\sigma\in M_{t+1}$，由 $(M_{t+1})_\xi$ 满射覆盖，$\xi<d$。在 $M_{t+1}$ 中把覆盖逐项投到 $\sigma$ 中有序对的第一坐标，只留秩小于 $\alpha$ 的项，得到一个部分函数 $f$，满足

$$
          \operatorname{dom}(f)\subseteq (M_{t+1})_\xi,\quad
          \operatorname{ran}(f)=
          \operatorname{dom}(\sigma)\cap(M_{t+1})_\alpha .
$$

即使 $\sigma$ 秩很高，$f$ 的秩仍小于 $\alpha+\omega$。因此 $j(f)$ 有定义并属于 $M_{t+1}$。由于 $\xi<\delta_r$，$j$ 固定 $f$ 的定义域及其所有元素。故

$$
                B\cap\sigma
     =\sigma\cap\{(f(y),j(f)(y)):y\in\operatorname{dom}(f)\}
                  \in M_{t+1}.
$$

由逼近 $B\in M_{t+1}$。此处并未要求 $j$ 提升到选取点处的 Woodin 强迫扩张。

## 4. 极限步

令 $0<t<\theta$ 为极限，设所有更早步骤已证。交模型传递，含全部小于 $\theta$ 的序数，并有外部可数闭性。需证明 ZF，尤其要避免无说明地把一串内模型的交当作 ZF 模型。

对每个 $\gamma<\theta$，有

$$
                               (M_t)_\gamma\in M_t .                \tag{2}
$$

取 $\gamma+t+\omega<\lambda<\theta$，使对所有 $s<t$ 同时有 $(M_s)_\lambda\prec M_s$。这是小于 $\theta$ 个 club 的交。对任一 $s<t$，在 $M_s$ 中从集合 $(M_s)_\lambda$ 出发，以 07 的固定公式和交运算，在指标区间 $[s,t]$ 递归。每个后继的新集合就是相应真实后继截到 $\lambda$ 的集合，因使用该公式的输入层对此公式正确。极限处丢掉更早的前缀不影响交，因列下降。这样得到 $(M_t)_\lambda\in M_s$。再截到 $\gamma$ 即得 (2)。

现在对 $M_t$ 中要检验的任一分离或替换实例，取包含参数和输入集的 $\lambda<\theta$ 使 $(M_t)_\lambda\prec M_t$。这里也只在外部用 Skolem 闭包，无须预设 $M_t$ 已有 ZF。由 (2)，该集合结构在每个先前的 $M_s$ 中。各 $M_s$ 用这个集合结构的满足关系形成同一分离集或像集。替换时每个输入的唯一输出已落在该结构中。于是结果属于交。幂集用 (2) 取足够高的秩直接分离。其余 ZF 公理由传递性、各早期层的共同运算和 (2) 得到。

对 $r\ge 2\cdot t$，每个 $s<t$ 都已有 $j\upharpoonright(M_s)_\alpha\in M_s$，可用 (2) 在 $M_s$ 中限制到 $(M_t)_\alpha$。结果在所有 $M_s$ 中，故 (1) 成立。这也涵盖 $j(t)>t$ 的情形。

## 5. 选一个由嵌入送到更晚层的指标

在上述归纳完成后，取 $\kappa\in E$ 又是 $E$ 的极限点。因为 $\kappa$ 是不可达基数，有

$$
            \operatorname{otp}(E\cap\kappa)=\kappa,\qquad
            \delta_\kappa=\kappa,\qquad 2\cdot\kappa=\kappa .
$$

所以第 $\kappa$ 层的 (1) 准许使用临界点恰为 $\kappa$ 的 $P$-嵌入。记 $M=M_\kappa$，$D=M_{\kappa+1}=F(M)$。

给定 $M$ 中的非空字母表 $X$ 和任意获胜集 $A\subseteq X^\omega$。取足够高的 $\alpha$ 包含这些参数，再取临界点为 $\kappa$、域满足 $\nu>\alpha+\omega$ 的 $P$-嵌入 $j$。由它保持列的谓词和 (1)，

$$
                  j(X),j(A)\in M_{j(\kappa)}\subseteq D,
                \qquad b=j\upharpoonright X\in M .
$$

$M$ 与 $D$ 都对外部可数列闭，故 $j(A)$ 是 $D$ 中 $j(X)^\omega$ 的子集。对任意 $x\in X^\omega$，$j(x)=b^\omega(x)$，因为 $j$ 固定自然数。于是

$$
                              A=(b^\omega)^{-1}j(A).
$$

现在对 $M,D$ 使用 07 第 1 节第 4 条。只要求 $b$ 在 $M$ 中，获胜集与目标字母表则已经在 $D$ 中。所得获胜弱准策略属于 $M$，这就证明了普遍弱准确定性。

最后对 $x\in M_\kappa\cap V_\kappa$，取同样的 $j$，有 $j(x)=x\in D$。于是 $M$ 与 $D$ 的秩 $\kappa$ 相同。由 $D$ 的 $\mathrm{AD}_{\mathbb R}$ 和两边的可数闭性，$M$ 满足 $\mathrm{AD}_{\mathbb R}$。高于指标 $\kappa$ 的 $\delta_r$ 给出 $M$ 中无界多个 extendible。

## 6. 论证边界

这里的外层假设比单独真类多个超紧强。最后的 $M$ 未必在每个高秩上等于 $D$，也未识别为起始的 $N$。本证明未声称所有游戏有内层普通策略。真正用到的是 [02](02-external-games.md) 的外层获胜策略对任意外部逐字前像有效，以及能在恰好前一层从可数闭强迫名字取出弱准策略。这两点使最后一次嵌入只须保留它在原字母表上的限制。
