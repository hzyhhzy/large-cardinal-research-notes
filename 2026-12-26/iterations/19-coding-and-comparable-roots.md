# 用低秩编码排除可比的不同平方根

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里的编码结论是相对一致性归约。它容许反证路线在附加 $V_\lambda\models V=\mathrm{HOD}$ 的场合工作。没有断言强迫同时保存给定的任意多张图。

## 1. 归约到 $V_\lambda\models V=\mathrm{HOD}$

从 ZFC + I0 的相对一致性假设开始，用 [Dimonte–Friedman，定理 3.2、定义 3.3、定理 3.5 及引理 3.6](https://users.dimi.uniud.it/~vincenzo.dimonte/Dimonte_Friedman.pdf#page=7)。先取 ZFC + I0 + GCH。令 $\lambda$ 为当前 I0 临界列的上确界。再作长度 $\lambda$ 的反 Easton 迭代。只需要在引理 3.6 的主条件以下取泛型。

在地面模型的强 Mahlo 基数 $\delta<\lambda$ 处非平凡，即 $\delta$ 不可达且强不可达基数在其中平稳。这样的阶段无界，因为临界列由可测基数组成。在此阶段的中间模型中，用以下单个强迫作为迭代因子。

* 在所有把当前 $V_\delta$ 的隶属结构编码到 $\delta$ 上的代码 $c\subseteq\delta$ 中作 lottery sum。每个代码用一个双射 $\delta\to V_\delta$ 拉回隶属关系，再用固定可定义配对压到 $\delta$。
* 在 $c$ 分支上令 $\mu_i=\delta^{+(i+1)}$，$i<\delta$，对 $i\in c$ 使用 $\operatorname{Add}(\mu_i,\mu_i^{++})$，其余平凡。在这个基数区间作 Easton 支撑的乘积。这些坐标均大于 $\delta$，总数不超过 $\delta$，故此处也就是满支撑。

取不同代码的分支互不相容并共用一个最大元。每个因子 $<\delta$-有向闭，故整个阶段 $<\delta$-有向闭。因 $\delta^{+\delta+3}$ 小于地面下一个不可达基数，所有所用对象都可由秩小于下一个不可达基数的名字构成。前一段迭代的大小在任何后继不可达之前都保持小于该不可达基数。具体可递归只取规范秩界内的全部名字，在不超过下一不可达的小阶段作满支撑也保持此界，达到不可达界时取直接极限。因而每个阶段大小小于 $\lambda$，整个初始段递归可在 $V_\lambda$ 中无参定义，给出定理 3.5 的 $j$-协调性。在不可达的极限取直接极限，其余极限及顶端 $\lambda$ 取逆极限。

说明编码时使用的基数计算。对每个非平凡阶段 $\delta$，初始迭代 $\mathbb P_\delta$ 大小不超过 $\delta$ 且满足 $\delta$-链条件。若给定 $\delta$ 多个条件，在平稳多个不可达 $\alpha<\delta$ 上对第 $\alpha$ 个条件在 $\alpha$ 下的支撑界压低，再固定该界以下的整个限制。这样可以选出两个条件，较早条件的支撑完全低于较晚下标，余下两段支撑不冲突。故 $\delta$ 仍正则。在任意 $\xi<\delta$ 之后，可先把下方面积限制在大小 $<\delta$ 的初始迭代，后尾对 $\xi$ 的子集不再有影响。理由是后尾可从严格高于 $\xi$ 的下个非平凡阶段开始，逐坐标有向闭，且相应长度的支撑并在每个后来的地面不可达界以下有界。初始 forcing 大小小于这些界，故计算支撑并时它们仍正则。若无后继非平凡阶段则直接取平凡尾。由此 $\delta$ 保持强极限，故有所需的编码。

大小不超过 $\delta$ 的初始迭代保持严格高于 $\delta$ 的基数及 GCH，在 $\delta$ 处也仍有 $2^\delta=\delta^+$，用名字计数即可。阶段内对该区间的通常 Easton 计算得到

$$
                 i\in c\quad\Longleftrightarrow\quad
                           2^{\mu_i}=\mu_i^{++}.
$$

具体地对任意正则 $\theta\ge\delta$ 按不高于 $\theta$ 的坐标和更高坐标分开，前段由 $\Delta$ 系统有 $\theta^+$-链条件，后段在当前地面中 $<\theta^+$-闭，在前段强迫后 $<\theta^+$-分配。这里用到 $\theta^{<\theta}=\theta$。按可能的新共尾度分段即保持基数和共尾度。对 $\theta=\mu_i$，若此位不编码，前段大小至多 $\mu_i^+$，否则至多 $\mu_i^{++}$，用链条件计好名字数，配合加进的子集得到上式。后面的迭代也不再改变这些值。

因此最终扩张的 $V_\lambda$ 可以从序数 $\delta$ 读出 $c$，再作传递坍缩得到 $V_\delta$ 的有序枚举。每个秩小于 $\lambda$ 的集合在足够晚的这种阶段已经属于当时的 $V_\delta$，因而可由 $\delta$ 及其枚举位置定义。定理 3.5 同时给出 I0。必要时在扩张中再取适当见证。

## 2. 低图的可比性

现在额外假设 $V_\lambda\models V=\mathrm{HOD}$。按 [17](17-ordinal-root-test.md) 用 $P=M_\omega$、$Y=V_{\lambda_*}^P$。由初等性，

$$
                      Y\models\mathrm{ZFC}+V=\mathrm{HOD}.
$$

于是 $Y$ 中有无参可定义的全局良序及定义码。在 $Y$ 中任意元素由有限个小于 $\lambda_*$ 的序数和一个固定公式唯一确定。故对 $P$ 上的两个见证 $u,v$，若 $v\,''\lambda_*\subseteq u\,''\lambda_*$，则 $v\,''Y\subseteq u\,''Y$。在 $u$ 侧使用对应序数原像和同一公式即可。此时

$$
                 d=(u|Y)^{-1}\circ(v|Y):Y\to Y
$$

是初等映射，且其图在 $P$ 中，因两张低图均在 $X_*$ 中。

若 $u,v$ 都是 $k$ 的根且 $u\in P[v]$，由 17 的序数判据就有上述包含关系。又对 $\lambda_n=k^n(\lambda)$，两根均把 $\lambda_n$ 送到 $\lambda_{n+1}$，故 $d$ 固定每个 $\lambda_n$。若 $d$ 非平凡，取 $\lambda_n$ 严格超过其临界点。$P$ 中 $\lambda_n$ 不可达且 $d$ 的临界列在 $P$ 中存在，故其上确界 $\beta<\lambda_n$。$d|V_{\beta+2}^P$ 属于更高的 $Y$，给出 $Y$ 中违反 Kunen 定理的映射。故 $d$ 恒等，低图相同，进而由 [26 §1](../main/26-independent-roots.md) $u=v$。

特别，在这一附加条件下，$O_{\{i\}}$ 中只有 $v_i$ 一张 $k$ 的真根。不同单根模型的交中没有这样的根。没有排除几个生成元一起生成新根。

## 3. 更一般的必要分解

在同一附加假设下，$w$ 为 $O_F$ 中的根，$F=\{a_0<\cdots<a_{t-1}\}$ 非空。取 17 的 $g_F$，同样得到 $Y$ 的初等自映射 $d$，

$$
      w\circ d=g_F\ \text{ 在 }Y\text{ 上成立},\qquad
      d(\lambda_n)=\lambda_{n+t-1}.
$$

此外 $d(\kappa_{a_0})=\operatorname{crit}(w)$，而 $d(\kappa_{a_i})=\lambda_{i-1}$ 对 $1\le i<t$ 成立。这直接用 $g_F(\kappa_{a_i})=\lambda_i$。当 $t\ge2$ 时，$d$ 不固定前述 $\lambda_n$，第 2 节的局部 Kunen 检验不能原样应用。
