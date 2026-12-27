# 105　没有整行时的局部预测障碍

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

[104](104-no-listed-rows.zh-CN.md) 已经反证一次选齐无界多张图。这里研究同一临界点 $h$ 的像逐个存在，能否只靠取序数最小值恢复其中一部分选择。得到一条很强的必要条件，但没有反证逐点版。

## 1　颜色在目标内部不可预测

取封闭高度 $\Lambda$。设在 $\Lambda$ 以下，无界多个 $L$ 使

$$
\exists p:V_{h+1}\longrightarrow V_{L+1}
\quad(p\text{ 初等且 }\operatorname{crit}(p)=h).
\tag{1}
$$

还设有一张临界点低于 $h$ 的初等自图 $q$ 固定 $h$，高度足以计算[主线第 63 篇](../main/63-countable-test.zh-CN.md)的比较秩。可直接取 $q:V_\Lambda\to V_\Lambda$。没有要求同时选定各个 $p$。

写 $U_p=\{X\subseteq h:h\in p(X)\}$。对满足 (1) 的 $L$ 定义序数颜色

$$
r(L)=\min_p\rho_h(U_p).
$$

所有颜色都有同一个界 $K<\Lambda$，例如全体 $\mathcal W_h$ 上秩的上确界加一。对每个 $L$ 都有 $r(L)<L$。比较关系及秩见主线第 63 篇。

**必要条件。** 每个 $r(L)$ 在 $V_L$ 都不能从 $h$ 唯一定义。

取 $r(L)=\rho_h(U_p)$。假定这条定义存在。取 $q$ 的应用尾项同时固定 $h$ 和 $r(L)$，它就固定 $U_p$。由第 63 篇第五节，集合

$$
Z=\{t:V_h\longrightarrow V_h\text{ 非平凡初等}:
\operatorname{Fix}(t)\in U_p\}
$$

非空。在 $Z$ 中取临界点最小的 $t$。则 $p(t)$ 是 $V_L$ 的初等自图，延伸 $t$ 并固定 $h$，所以也固定 $r(L)$。由第 63 篇的移动引理，$p(t)$ 固定 $U_p$，进而固定 $Z$ 及其最小临界点，与它延伸 $t$ 矛盾。

若把 (1) 中的图统一加高，要求能按[首个漏点引理](../obstructions/24-first-gap.zh-CN.md)工作，例如取 $p:V_{h+\omega\cdot3}\to V_{L+\omega\cdot3}$，则该引理排除的定义还可以带任意有限个低于 $r(L)$ 的序数参数以及 $V_{h+1}$ 中的任意有限个参数。以下采用加高版。这里的高度增加不影响真正的自图行。

## 2　为什么把目标按后继位置重新编号

令 $S$ 为加高版 (1) 的全体目标，按递增次序枚举。令 $T$ 为 $S$ 中序号是后继的目标，同样按递增次序写成 $(L_\delta:\delta<\Lambda)$。则 $S\cap L_\delta$ 有最大元，$V_{L_\delta}$ 可以从 $h$ 唯一读出这个有界的集合及相应的颜色历史。旧目标所需的完整图、真值表和有限秩余量都在 $L_\delta$ 以内。于是

$$
b(\delta)=r(L_\delta)
$$

是一列小于 $K$ 的序数，且 $b(\delta)$ 不能在 $V_{L_\delta}$ 中从 $h,b\restriction\delta$ 和有限多个小于 $b(\delta)$ 的序数参数预测。这里的 $\delta$ 可由历史的长度读出。即使原来的 $S$ 并不平稳，这个序列仍是全长的。本篇的闭点均指序号的闭点，不对 $S$ 强加新的平稳性。

## 3　对颜色作闭点筛选

令 $A_0=\Lambda$。有了 $A_\alpha$，令 $C_\alpha$ 为如下共同闭点集。对每个 $c<K$ 和 $\nu<\delta$，只要 $A_\alpha$ 中在 $\nu$ 之后还有颜色 $c$ 的位置，就已经有一个这样的位置小于 $\delta$。令

$$
A_{\alpha+1}=A_\alpha\cap C_\alpha,\qquad
A_\lambda=\bigcap_{\alpha<\lambda}A_\alpha
\quad(\lambda\text{ 极限}).
$$

每个 $C_\alpha$ 为闭无界集，因为对每种颜色取相应下一位置的最小值即可，缺失填零。长度小于 $\Lambda$ 的实际给定序列的闭无界集仍有闭无界交，故全程不需选择公理。

再写

$$
B_\alpha=\{c<K:\{\delta\in A_\alpha:b(\delta)=c\}
                 \text{ 在 }\Lambda\text{ 中无界}\},
\qquad m_\alpha=\min B_\alpha .
$$

$B_\alpha$ 非空，随 $\alpha$ 递减。

对任意 $\alpha<\Lambda$，若 $\delta\in A_{\alpha+1}$ 且充分大，则在历史 $b\restriction\delta$ 上运行同一算法，从第零步至第 $\alpha$ 步所得无界颜色集都是原来的 $B_\xi$。证明如下。对 $\xi\le\alpha$ 逐步归纳，先由 $\delta\in C_\xi$ 知道从更早处问“在这里之后是否还出现某种颜色”都与全域回答相同，故各截段上的 $A_\xi$ 计算一致。每种在全域无界的颜色都在 $\delta$ 中共尾。至于全域有界的各组出现位置，将这些界对 $\xi\le\alpha$ 和 $c<K$ 同时取上确界，仍小于 $\Lambda$。取 $\delta$ 大于它即可。可再取 $\delta>\alpha,K$，不影响后续无界性。截段计算是有界集合递归，因此在 $V_{L_\delta}$ 中绝对。

## 4　最低颜色的严格下降条件

若 $c\in B_{\alpha+1}$ 能由 $h$、$\alpha$ 和前面计算到 $B_\alpha$ 为止的历史唯一读出，而且 $\alpha<c$，则在 $A_{\alpha+1}$ 中取足够大的 $\delta$ 使 $b(\delta)=c$。由上节，$V_{L_\delta}$ 能作同样计算，违反第一节的必要条件。特别地

$$
\boxed{\quad m_\alpha>\alpha\quad\Longrightarrow\quad
m_{\alpha+1}>m_\alpha.\quad}
$$

因所有值都小于 $K$，一定有最早的 $\alpha<K$ 使 $m_\alpha=m_{\alpha+1}$。在其以前严格递增，故 $m_\alpha\ge\alpha$，再由方框得

$$
\boxed{m_\alpha=\alpha.}
$$

由首个漏点引理，这个首次停留点必须是大于 $h$ 的正则基数。若它能由更小的序数和已知历史定位，也会被第一节排除。

## 5　两个没有奏效的修补

* 把“最早停止”当作 $\alpha$ 的内部定义还不够。位置 $\delta\in A_{\alpha+1}$ 只保证能看到 $B_\alpha$，不保证正确看到 $B_{\alpha+1}$。改三次相同或更长的有限次相同仍有最后一步。若最早停留立即再停留一次，则可取 $\delta\in A_{\alpha+2}$ 读出第一次停留，故这种情形确已排除。
* 若 $f$ 临界点为 $\lambda>h$，想先选一个目标 $M>\lambda$，再把同一颜色搬到 $f(M)$，最后让 $V_{f(M)}$ 识别 $\lambda$，这种做法行不通。因为 $f\restriction V_M:V_M\to V_{f(M)}$ 初等，若目标从 $h$ 唯一读出 $\lambda$，它就属于 $f$ 的值域，与临界点矛盾。改用不在值域里的目标位置仍可调查。
