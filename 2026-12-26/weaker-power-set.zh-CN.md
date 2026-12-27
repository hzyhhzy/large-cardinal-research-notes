# 削弱幂集后的 Berkeley 假设、可测基数与 I0

> 研究草稿 · [幂集专题](../2026-12-25/Power-Set.md) · [总览与适用范围](README.zh-CN.md)

工作稿，2026-12-26。以下给出两个纸面推导，尚未经独立复核或 Lean 形式化。第 1 节讨论 I0 的一个已知模型，第 2 至 6 节讨论一般的下界。两部分可以分开读。

用 $T^-$ 表示从 ZF 中去掉幂集公理，保留完整分离与替代，并加入强收集。$T_L$ 再要求可构造宇宙 $L$ 满足幂集公理。用 $\mathrm{B}$ 表示存在一个 Berkeley 基数 $\delta$。这里对任意含 $\delta$ 为元素的传递集 $z$ 和任意 $\alpha<\delta$，都要求存在初等自嵌入 $j:z\to z$，满足 $\alpha<\operatorname{crit}(j)<\delta$。若只要求临界点小于 $\delta$，就称为 proto-Berkeley。

本文会反复用到固定参数的做法。把有限个参数打成元组 $a$，取包含 $a,\delta$ 为元素的传递集 $y$，把所用传递集换成

$$
y\cup\{y,\{y,a\}\}.
$$

其中 $\{y,a\}$ 是唯一不属于任何成员的元素，且 $a\in y$ 可以区分这两个成员。因此所获嵌入固定 $a,y$，限制到 $y$ 后仍初等，临界点不变。也可固定作为参数的传递结构并限制到该结构。

## 1. 从弱版 Berkeley 的矛盾能否推出 I0 的矛盾

要用相对一致性转移反证，需要如下方向的定理，或其他能把反证直接翻译过去的解释。

$$
\operatorname{Con}(\mathrm{ZFC}+I_0)
\ \Longrightarrow\
\operatorname{Con}(T_L+\mathrm B).
$$

[仓库的条件模型](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/Restricted-Power-Set.md)从另外一组假设推出目标理论有传递模型。若目标理论矛盾，可以排除那组假设的合取。这里没有从 I0 得到那组假设。

一个容易混淆的结果是 [Jeon 的定理，见文中第 2、3 节及推论 4.17](https://arxiv.org/pdf/2406.10698)。从 ZFC 加 I0 出发，经 [Schlutzenberg 的模型](https://arxiv.org/abs/2006.01077)，可以得到满足去幂集的集合论并有共尾 Reinhardt 嵌入的传递模型。但这里可以直接检验这个具体模型。

**命题。** 从 ZFC 中通常的 I0 极限高度 $\lambda$ 出发，令 $W$ 为上述 Schlutzenberg 模型，$H=H(V_{\lambda+2})^W$ 为 Jeon 模型。则 $H$ 中连 proto-Berkeley 基数都没有。

**证明。** 以下在最外层的 ZFC 宇宙里推理。$X=V_{\lambda+1}$ 与 $W$ 共享，且 $X\in H$。$\lambda$ 有一条严格递增的 $\omega$ 长共尾列 $s$，可取 I0 的临界序列。若该序列在 $\lambda$ 以下收敛到 $\rho$，则限制嵌入会给出全部 $V_{\rho+2}$ 的非平凡初等自嵌入，违反 ZFC 中的 Kunen 定理。$s$ 的图属于 $X$，所以在 $H$ 中。

对任意非零序数 $\delta\in H$，有 $H$ 中的部分满射 $f:X\rightharpoonup\delta$。事实上由 $H$ 的定义，在 $W$ 中有 $D\subseteq X$ 到某个含 $\delta$ 为元素的传递集的满射，限制到取值于 $\delta$ 的部分即可。这个限制图也在 $H$ 中。它的传递闭包可用 $X$ 的一个子集覆盖，分别标记自变量、函数值、有序对及构造有序对所用的有限集合即可。这里用到 $X$ 能编码有限个 $X$ 的元素及有限标记。

若 $\delta$ 是 proto-Berkeley，固定 $X,V_\lambda,\lambda,s,f,\delta$，取得临界点 $\kappa<\delta$ 的嵌入 $e$。分两种情况。

* 若 $\kappa<\lambda$，则 $e$ 限制为真实 $V_\lambda$ 的初等自嵌入。因为 $s$ 被固定且每个自然数被固定，取某个 $s(n)>\kappa$ 就将 $\langle e^m(\kappa):m<\omega\rangle$ 整条序列界在 $s(n)$ 以下。其上确界 $\rho<\lambda$。这条有界序列属于 $V_\lambda$，取像得到其尾列，故 $e(\rho)=\rho$。再限制到真实 $V_{\rho+2}$，违反最外层 ZFC 中的 Kunen 定理。
* 若 $\kappa\ge\lambda$，由 $\lambda$ 被固定知 $\kappa>\lambda$。$e$ 在 $X$ 上逐点恒等，这里可同时固定 $X$ 上的秩函数，或直接在完整的 $V_{\lambda+1}$ 上按秩归纳。于是 $f$ 的每个值都被固定，矛盾。

证毕。此论证只排除这个特定构造。它不排除 I0 通过其他构造给出相对一致性。

## 2. 弱版 Berkeley 的一致性强度下界

**拟证结论。** 在 $T^-+\mathrm B$ 中，存在一个传递集合模型满足

$$
\mathrm{ZFC}+\text{存在可测基数}.
$$

推导使用 Dodd–Jensen 核心模型的经典定理。整个论证不需要环境中有 $\mathcal P(\kappa)$，也不假设环境中的 Berkeley 基数本身可测。

记 $B(r)$ 表示 $r$ 是不可数正则基数，且对每个秩小于 $r$ 的集合 $x$，从 $x$ 到 $r$ 的每个函数都有界。根据[第 92 篇](../2026-12-25/main/92-bounded-witnesses.zh-CN.md)，满足 $B$ 的高度在 $\delta$ 以下无界。简述理由。对 $\xi<\beta<\delta$，若存在从某个秩不超过 $\xi$ 的集合到 $\beta$ 的共尾函数，用强收集把这些问题的见证收进一个集合。将此记录、$\delta$ 和所需传递集上的真实秩函数一并放进待固定的参数。若临界点 $r$ 违反有界性，则记录里相应函数的自变量集被逐点固定，值又都小于 $r$。函数不变，但其像应共尾于 $j(r)>r$，矛盾。取序数为自变量集即得正则性及基数性。可要求临界点超过任意预先给定的 $\delta$ 以下界。

若 $B(t)$ 且 $A\subseteq\xi<t$，则 $L_t[A]$ 是高度 $t$ 的传递 ZFC 模型，$A$ 作为谓词参与构造且是模型元素。这里有两个需要说明的地方。

* 各层在 $t$ 以前秩小于 $t$。对有限公式表，将某一层元组的存在见证首次出现的层号用 $B(t)$ 一起界住，迭代 $\omega$ 次得到反射层。分离、替代由反射及同样的界得到。序数谓词给出通常的可构造良序。
* 对 $x\in L_t[A]$，用外部分离在这个集合模型内取出所有属于该模型的 $x$ 的子集。所得集合的秩仍低于 $t$，故其成员进入层级的时间共同有界。在足够晚的某一层以“是 $x$ 的子集”定义出来的集合，就是内部幂集。

若再有 $B(h)$ 且 $h<t$，则 $h$ 在每个这样的 $L_t[A]$ 中都强不可达。正则性向下传递。若内部有某个 $\xi<h$ 的幂集能满射到 $h$，这个内部幂集的外部秩小于 $h$，违反 $B(h)$。这里用内部的选择公理将基数比较化成满射。

## 3. 用到的经典核心模型结果

固定 Dodd–Jensen 的单测度核心模型 $K$。下文的 mouse 按 [Jech, *Set Theory*, 第 35 章](https://fa.ewi.tudelft.nl/~hart/onderwijs/set_theory/Jech/35-inner_models_for_large_cardinals.pdf)的定义 35.4 理解，包括结构上的测度谓词。用到定义 35.5、定理 35.6、引理 35.9 及其后的绝对性说明、定理 35.13。

1. $K$ 由全部这类 mice 作相对可构造闭包生成，是 ZFC 的内模型，$K^K=K$。
2. 这些 mice 有典范良序 $\le_m$，若 $P\le_m Q$ 则 $P\in L[Q]$。这里的 $L[Q]$ 允许用整个结构的编码作谓词。特别地，任何含 $Q$ 的传递 ZFC 内模型也含 $P$。
3. 在有包含关系、序数相同的传递 ZFC 模型间，对已有的结构，是否为 mouse 及其相互比较是绝对的。对单测度迭代，可以在二者中沿相同的每个序数作迭代。已完成迭代的良基性有秩函数为证，失败则有不良基见证。比较两个结构时可以在较大模型中选充分大的正则基数，较小模型也能使用它。
4. 若 $K$ 有非平凡初等自嵌入，则存在带可测基数的内模型 $L[U]$。下文只需嵌入可用一个集合参数定义的情形。

这些结果只在满足 ZFC 的宇宙中使用。另可参考 [Koepke 关于 Dodd–Jensen 核心模型的讲义，第 12 页](https://www.math.uni-bonn.de/people/koepke/Talks/Building_the_Dodd_Jensen_core_model...pdf#page=12)。

## 4. 固定高度后，先收齐所有可能参与构造的 mice

取 $h<\delta$ 满足 $B(h)$，让 $t$ 为 $h$ 以上第一个满足 $B(t)$ 的高度。对每个有界于 $t$ 的序数集 $A$，写

$$
W_A=L_t[A],\qquad M_A=V_h^{W_A},\qquad
D_A=\{P\in M_A:M_A\models P\text{ 是 mouse}\}.
$$

每个 $M_A$ 是高度同为 $h$ 的传递 ZFC 模型。$W_A$ 有其满意关系，因而 $D_A$ 连同比较关系都是 $W_A$ 的集合。这里从未假定所有 $A$ 构成集合。

**初段性。** 任取 $A,B$，用有限标记合并为 $C$，仍有界于 $t$。有 $W_A,W_B\subseteq W_C$ 以及 $M_A,M_B\subseteq M_C$。由第 3 节，$D_A$ 是 $D_C$ 的初段。事实上若 $Q\in D_A$ 且 $P\le_m Q$ 在 $M_C$ 中成立，则 $P\in L[Q]^{M_C}\subseteq M_A$，而 $M_A$ 也承认 $P$ 是 mouse。$D_B$ 同理。因此各家的第 $\xi$ 项只要存在就相同。

**每份名单的长度小于 $t$。** 在 $W_A$ 中，若 $D_A$ 的次序不良基，选择公理给出一条降链。因 $h$ 在 $W_A$ 中不可达，这条可数序列属于 $M_A$，与内部的良序矛盾。所以 $W_A$ 中有这份名单到某序数的序同构，该序数小于 $t$。此序同构在外部仍然正确。

**统一名单。** 对 $\xi<t$ 问是否有某个 $A$ 使 $D_A$ 有第 $\xi$ 项。在 $t$ 上用分离取出所有肯定位置，对唯一的相应结构用替代。记其值域为 $D$。$D$ 各成员秩小于 $h$，故 $\operatorname{rank}(D)\le h<t$。由 $B(t)$，将 $D$ 的成员送回各自位置的函数有界。因而统一名单长度 $\eta$ 也严格小于 $t$。这一步既没有选取一族 $A$，也没有在外部取幂集。

**一次编码。** 每个 mouse 都是带谓词的 Jensen 层，可由结构自身典范地良序其论域。具体可按首次出现层及有限的 rudimentary 构造代码递归排列，再把成员关系、谓词与指定参数搬到序数上。每一份这种编码使用的序数小于 $h$，因为在某个含该结构的 $M_A$ 内已能完成这项操作。将编码按 $\xi<\eta$ 作标记，得到统一的序数集 $A_h$，有界于 $t$。有限次序数乘积及标记仍可放在 $t$ 以下，因为 $t$ 是不可数初始序数。这个编码过程是统一可定义的。

在 $W_{A_h}$ 中解码，每个结构都能由良基坍缩恢复，且秩小于 $h$。与最初看见该结构的模型取共同扩张，使用绝对性可知 $D_{A_h}=D$。以后再加入任一有界于 $t$ 的序数集 $R$，仍有 $D_{A_h,R}=D$。于是

$$
K_h:=K^{M_{A_h}}=K^{M_{A_h,R}}.
$$

这里两端都是高度 $h$ 的集合。也可用 Jech 引理 35.10 所述的 mice 并集表示来读这个等式，若没有 mice 则两边都是 $L_h$。这就解决了把外部信息加入模型后核心模型可能变化的问题。

## 5. 取得一个自嵌入，并把它放进较大的 ZFC 模型

在 $\delta$ 上用分离和替代制表，记录 $B(h)$ 成立的所有 $h<\delta$ 及对应的 $K_h$。再用强收集取得一份记录，对每个共尾度为 $\omega$ 的 $\beta<\delta$ 至少含一条 $\omega\to\beta$ 的共尾列。如果 $\operatorname{cf}(\delta)=\omega$，另固定一条到 $\delta$ 的共尾列。用 Berkeley 条件，固定上述参数和 $\delta,\omega$，在含这些参数的传递集上得到自嵌入 $j$。令

$$
\kappa=\operatorname{crit}(j),\qquad
\theta=\sup_{n<\omega} j^n(\kappa).
$$

有 $\theta<\delta$。若 $\delta$ 的共尾度为 $\omega$，预先固定的共尾列逐项不动，可以取其中某一项作界。其余情形直接由共尾度得到。又 $j(\theta)=\theta$。取所收集的任一条 $f:\omega\to\theta$ 共尾列。$j(f)$ 共尾于 $j(\theta)$，但 $j(f)(n)=j(f(n))<\theta$，因为 $j$ 将 $\theta$ 以下的序数送到 $\theta$ 以下。这一步没有假设原来的传递集含有临界序列本身。

取记录中 $\theta$ 以上第一个 $h$。于是 $j(h)=h$，$j(K_h)=K_h$，限制得非平凡初等自嵌入 $e:K_h\to K_h$。在 $W_{A_h}$ 中取一个 $h$ 到 $K_h$ 的双射，存在性来自 $h$ 在其中不可达且 $K_h$ 包含全部 $h$ 以下序数。用此双射将 $e$ 的图编码为 $h\times h$ 上的关系 $R$。加入这个参数得到

$$
W=W_{A_h,R},\qquad M=V_h^W,\qquad K=K^M=K_h.
$$

现在 $e\in W$。由于 $e$ 的高度为 $h$，不能由此说 $e\in M$。下一节处理这个差别。

## 6. 在小宇宙内部应用刚性

在 $W$ 中取

$$
F=\{X\in K:X\subseteq\kappa,\ \kappa\in e(X)\}.
$$

这是秩低于 $h$ 的集合，所以 $F\in M$。它决定了 $K$ 中 $\kappa$ 的每个子集是否取值一。它不必是整个 $M$ 的测度。

在 $M$ 中用 $F$ 对 $K$ 作超幂，只用 $K$ 中的函数。Łoś 定理的见证函数在 $K$ 中由选择公理取得。该超幂的每个有界部分都良基，因为在 $W$ 中有保持成员关系的因子映射

$$
[f]_F\longmapsto e(f)(\kappa).
$$

具体地，对每个 $\alpha<h$，值落在 $K$ 内部的 $V_\alpha^K$ 的函数所给出的商是 $M$ 中的集合。若在 $M$ 中不良基，它的不良基见证在 $W$ 中仍在。单个等价类的所有前驱都有值域秩有界的代表，因为可以在 $F$ 小集上改为默认值。这些商足以逐段作相容的传递坍缩。故在 $M$ 中得到一个由集合参数 $F$ 定义的初等嵌入

$$
i:K\longrightarrow K'.
$$

这里 $K'$ 是 $M$ 的传递内模型，含有全部序数。由因子映射，$i$ 固定 $\kappa$ 以下的每个序数，而恒等函数的类介于所有这些序数和 $i(\kappa)$ 之间，故 $i$ 非平凡。

为明确刚性定理的适用形式，再验证 $K'=K$。在 $M$ 内，$K$ 满足“我是自己的 Dodd–Jensen 核心模型”，由初等性 $K'$ 也如此。$K'$ 的 mice 都是 $M$ 的 mice，故 $K'\subseteq K$。反向，对每个 $K$ 中的 mouse $P$，像 $i(P)$ 仍是 mouse，且 $P\le_m i(P)$。事实上 $i$ 在这些 mice 上保序，比较在诸模型间绝对，且像也属于 $K$。若 $i(P)<_m P$，在 $M$ 内用集合参数 $F$ 递归 $n\mapsto i^n(P)$ 便得下降链。故 $P\in L[i(P)]\subseteq K'$。由于 $K=K^K$，这给出 $K\subseteq K'$。

现在 $M$ 内有由集合参数定义的非平凡初等自嵌入 $i:K\to K$，从而由 Dodd–Jensen 刚性定理得到带可测基数的内模型 $L[U]$。在 $W$ 内，取这个内模型到 $h$ 为止的部分。它是集合 $L_h[U]$，即 $M$ 所计算的整个 $L[U]$。$h$ 在 $W$ 内不可达，故这个相对可构造层满足 ZFC，模型内的测度仍见证可测性。所得传递集合及其满意关系在原环境中仍然正确。

因此这条推导的下界是一个真正的传递集合模型。它不需要仓库的条件上界假设，不把“所有序数都有幂集”加入 $T^-$，也没有得到从 $\mathrm{ZFC}+I_0$ 到 $T_L+\mathrm B$ 的相对一致性推导。

## 7. 与完整 ZF 下的 rank Berkeley 区分

rank Berkeley 把受测的传递集限制为 $V_\beta$，同时这里重新使用完整 ZF。这个改变和前文舍弃幂集的改变不同。

* [Goldberg 与 Schlutzenberg，第 6 节](https://arxiv.org/abs/2006.01103)证明，给定 Reinhardt 嵌入 $j:V\to V$，其临界序列的上确界 $\kappa_\omega(j)$ 是 rank Berkeley。故若在 ZF 中排除 rank Berkeley，也会排除通常带 $j$ 的替代和分离模式的 Reinhardt 理论。
* 若 $\delta$ 是 rank Berkeley，取 $\beta=\delta+\omega$，令 $k:V_\beta\to V_\beta$ 为相应的嵌入。$\delta$ 是极限序数且是 $V_\beta$ 中最大的极限序数，所以 $k(\delta)=\delta$。令 $\lambda=\sup_{n<\omega}k^n(\operatorname{crit}(k))\le\delta$。临界序列本身属于 $V_\beta$，所以 $\lambda$ 固定，$k$ 可限制到 $V_{\lambda+3}$。
* 由 [Goldberg，定理 6.12 和 6.19](https://arxiv.org/pdf/2006.01084#page=52)及 [Schlutzenberg，定理 8.2、8.5](https://arxiv.org/pdf/2006.01077#page=40)，可在 ZF 加 rank Berkeley 下得到 $\operatorname{Con}(\mathrm{ZF}+I_0)$。再有依赖选择 DC 时得到 $\operatorname{Con}(\mathrm{ZFC}+I_0)$。后者只需相应高度上的局部 DC。引用这条路线时应保留这个条件。
