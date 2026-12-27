# 实数确定性、博弈与超滤商

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

本目录 01–151 均为研究草稿，未经过同行复核。以下标明假设、候选证明和已知结果的边界。正文中的初等性涉及真类时按逐公式理解。$S=[\mathbb R]^{\le\omega}$，$m$ 为实数上的 Solovay 测度，$D$ 为 $\omega_1$ 上闭无界测度，$J_U(\lambda)$ 是全部 $\lambda$ 值函数模 $U$ 的商良序序型。没有全 DC 时，须先证明具体的商良基。

## 优先阅读的九组结论

1. **条件性的 $K_0$ 测度路线。** [13](13-bounded-memory.md) 在外部 ZFC 加 I0 下，取 [09](09-i0-low-ranks.md) 的下降列极限 $W$，$B$ 为所有低截段落在 $W$ 的 $W$ 子集，$K_0=L(B)$。目标是在 $K_0$ 中把 $W$ 棋盘弱准策略的裁判记忆压到 $W$，由此定义 $[W]^{\le\omega}$ 上的外部 club 判定，并使该测度本身属于 $K_0$。**这是换过 $W$ 的条件证明**，不能直接填入[主稿 10](../main/10-canonical-transfer.md) 原先的 $N^{V_\lambda}$。依赖手稿 *A canonical model of set theory*、[02](02-external-games.md)、[07](07-descent.md)、[08](08-all-games.md) 和 Cramer 反射。另一条[39](39-single-limit.md) 的 extendible 极限上界也依赖手稿与 [36](36-cross-height.md)–[38](38-supercompact-transfer.md)，并未给出所有截段的不动点。

2. **从普遍弱准确定性导出的变长积。** 在 ZF、DC 加该假设下，[43](43-ordered-products.md) 构造任意可数完备超滤的可数有序积及分段法则。[44](44-variable-product.md) 在首个满足 $\delta=\sup_{i<\delta}(d(y_i)+1)$ 的正闭包点停局，得到终局超滤。[59](59-countable-support.md)、[60](60-continuous-shifts.md) 用可数支撑诱导保持外部可数上确界的移位。[49](49-transitive-lower-bound.md) 和 [62](62-countable-elementarity.md) 给出可检验的传递模型后果。从这里起各项逻辑推导均可直接以文中公理为前提，**不依赖 CanonicalModel 手稿**。

3. **单参数泛型嵌入候选。** [74](74-ground-real-transfer.md)–[76](76-generic-checks.md) 在 ZF、$\mathrm{AD}^+$ 加每个实数集均普遍 Baire 下，尝试给出双重强迫间携带 $A$ 的 $L(A,\mathbb R)$ 初等嵌入，针对 Larson–Sargsyan–Wilson 发表版 Remark 9.7。复核时要查一对树同时解释参数、无全 DC 的良基性及每个秩截段包含全部前驱。属**高风险候选证明**，不宜宣布解决文献猜想。[91](91-transitive-proper-class.md) 的传递模型方向另以 $\mathrm{AD}_{\mathbb R}$ 和 $L(\mathcal P(\mathbb R),\mathbb R)$ 内部 $\Theta$ 正则为输入。

4. **长游戏与滤子。** [88](88-fixed-length-equivalence.md) 将任意序数长的有限动作、可数多个乘积开证据、正向判胜游戏归约到所有固定可数长度的实数游戏，反向亦可。在 DC 下用 Martin–Woodin 结果回到实数确定性。[127](127-all-filter-extensions.md) 在 DC、实数确定性及 $[\mathcal P(\tau)]^{\le\omega}$ 上有细可数完备超滤下，将给出一个集合后再答一实数的全部相应游戏确定性，刻画为原滤子只有至多可数个可数完备超滤扩张。[128](128-orders.md) 给出分层行棋版，须保留行棋次序限制。

5. **可数积的有限切口及精确序型。** [133](133-cut-support.md) 先解决抽列等号，[134](134-mixed-club.md)–[136](136-short-images.md)、[140](140-normal-maps.md) 在混合正规测度的齐次条件下尝试提升到实际分解及规约分类，尤其 [135](135-mixed-compression.md) 需独立审阅。纯 $D$ 的 [137](137-finite-lifts.md)–[139](139-first-high-fixed.md) 有**独立路线**，有 DC 时 $\gamma(0)=\omega_1$，$F_0=J_D$，$F_\nu$ 从零枚举较早共同不动点，$\gamma(\omega^\nu+\beta)=F_\nu(\gamma(\beta))$ 对可数指标成立。真正的 $\omega$ 次有序积商为 $\gamma(\omega+1)=F_1(\omega_2)$。[150](150-arbitrary-countable-support.md) 对任意序数长可数支撑商给出末极限共尾性修正，在 AD 加 $\mathrm{DC}_{\mathbb R}$ 下即得 $d(\Theta)=\Theta$ 当且仅当 $\mathrm{cf}\Theta>\omega$。

6. **无全 DC 的实数秩游戏。** [141](141-real-rank-game.md) 和 [145](145-rank-without-dc.md) 在 ZF 加 $\mathrm{AD}_{\mathbb R}$ 下用直接游戏得到 $J_m(\omega_1)=\Theta$，并比较同时给出的一族代表和逐一存在的差异。[142](142-regular-fubini.md) 的二重积到 $\Theta$ 值商的自然映射恰好读出有界代表。按 145 的修正，无 DC 时按线序谈满射对应 $\mathrm{cf}\Theta=\omega$ 或 $\Theta$ 正则，要求逐点由实数同时编码则对应正则。

7. **共同移位与反射。** [143](143-fixed-hulls.md)、[144](144-theta-indiscernibles.md) 在 ZF、DC 加实数确定性下给出以 $\Theta$ 为首个共同临界点的候选构造，对 $M_A=L(A,\mathbb R)$ 有 $V_\Theta^{M_A}=L_\Theta(A,\mathbb R)\prec M_A$ 及 $\Theta^{M_A}<\Theta$。[146](146-common-shifts-zf.md)、[147](147-weak-shift-separation.md) 研究去掉外部 DC 及仅用 AD 和 $\omega_1$ 对实数的超紧性得到的弱形式。共同 Skolem 闭包需复核，弱形式未声称与 144 有相同的精确首项。

8. **同时给出整张表的判据。** [148](148-long-table-criterion.md)、[149](149-simultaneous-projections.md) 以 **ZF 加 $\mathrm{AD}^+$** 为底，刻画实数确定性等价于不存在从 $\Theta$ 到 $\mathcal P(\mathbb R)$ 的单射，也等价于不存在长 $\Theta$、模 Martin 锥严格递增的图灵度到 $\omega_1$ 的实际函数列。每个更短长度能同时给出相应投影表。逆向依赖 Woodin 的 Solovay 序列结果。

9. **投影在商中的精确位置。** [151](151-closed-projections.md) 在 AD 加 $\mathrm{DC}_{\mathbb R}$ 下，给定 $\omega_1$ 值商良基的可数完备超滤 $U$，若 $K$ 为把 $U$ 推到 $D$ 的投影类位置集，则商序型为 $\gamma(\mathrm{otp}(K))$，且 $K(i)=\gamma(i)$，各点有最小有限支撑。对 $m$ 的无全 DC 情形得到 $K=\gamma[\Theta]$，不提供整张代表表。151 第 3 节使用 [137 第 2 节](137-finite-lifts.md) 的代表计算。

## 文献重叠与优先权

- Solovay 的 $\omega_1$ 上测度的有限积分类、Martin–Paris 与 Kunen 关于 $\omega_2$ 上正规测度及有限积分类属既有工作。参看 [Goldberg 的报告](https://www.mv.helsinki.fi/home/jvaanane/arctic/2025/Slides/Goldberg_UAandAD.pdf#page=70) 和 151 第 4 节。本文可单独核查的是投影的同时位置、代表选择和所需选择公理。没有据此提出新的 $\omega_2$ 全分类。
- Kleinberg 的有限迭代和 [Chan–Jackson–Trang 定理 3.9](https://doi.org/10.1017/fms.2023.130) 的纯测度短支撑结论已知，139 明确使用已有工作。$J_m(\omega_1)=\Theta$ 在相关背景下也见 [Wilson 推论 1.2.8](https://www.math.uci.edu/~twilson/thesis.pdf#page=15) 及 [Adolf 等式 (2.1)](https://arxiv.org/pdf/2111.06220#page=12)。145 主要检查能否省去额外假设，不作优先权声明。

## 已排除的外推及准确缺口

1. [02](02-external-games.md) 的外部胜策不能直接降为内部普通策略。[07](07-descent.md) 第 3 节商强迫的闭包与换棋盘仍须独立核验。[19](19-seed-obstruction.md) 排除了由相应有界树连续规约直接获得种子测度的办法。13 换底集后，原模型的问题仍在。
2. [54](54-length-bound.md)、[55](55-box-obstruction.md) 限制反复使用同一测度的直接积方案，不能把任意坐标大集的乘积当作所需大集。[68](68-limit-barrier.md) 排除相应强迫扩张下从 $\omega$ 到 $\omega+1$ 的连续原像外推。
3. [128](128-orders.md) 没有解决无末手时按最后不同坐标比较的一般情形，不能任选 $\omega_1$ 份各自存在的规约见证。超过 $\Theta$ 的任意换序还缺可比性。
4. 去掉 DC 后未证明 $\mathrm{AD}_{\mathbb R}$ 推出 $\mathrm{AD}^+$，也未证明任意高的 $m$ 商良基。145 的直接证明和 148 的等价刻画不能据此无条件拼接。

## 修订关系

以 133 对 132 的切口修正、127 对 126 的附假设推广、145 对 141–142 的无 DC 细化为准。纯测度部分可单读 139。早稿超出上述修正的推断应弃用。其中 02–13、74–76、135 和 143–147 需复核。

## 逐篇索引

### 01–25

- [01 · A countable-cover argument for transferring a rank-into-rank embedding](01-sharp-transfer.md)
- [02 · All inner games on arbitrary alphabets have outer winning strategies](02-external-games.md)
- [03 · I0 高度的博弈、外部连续前像与 Wadge 次序](03-reflected-games.md)
- [04 · 在外层精确识别 $N$ 的实数集](04-real-sets.md)
- [05 · 较高平稳塔对所有低层序数集的像表](05-canonical-image-tables.md)
- [06 · 任意集合上有双侧序数树表示的博弈，在 $N$ 中有弱准策略](06-weak-strategies.md)
- [07 · 用恢复选择公理的强迫取一次新的 canonical 模型](07-descent.md)
- [08 · 从一个 Vopěnka 基数到任意集合上的弱准确定性](08-all-games.md)
- [09 · 在 I0 的 $V_\lambda$ 中作下降列](09-i0-low-ranks.md)
- [10 · 下降列各层相对于原外层的覆盖和逼近](10-cover.md)
- [11 · 弱准确定性与再次取 canonical 模型的不动点](11-fixed-point.md)
- [12 · 任意字母表的弱 Wadge 归约和第一个有真类多个前驱的度](12-wadge.md)
- [13 · 在 I0 界内把弱准策略的记忆降到走子板，得到 $K_0$ 中的 $W$ 测度](13-bounded-memory.md)
- [14 · 基底自身的可数样本测度推出基底的 sharp](14-measure-sharp.md)
- [15 · 将测度加到整个 $V_{\lambda+1}$ 后的反射代价](15-reflection-cost.md)
- [16 · 在无选择的 $V_\lambda$ 中下降，同时保留无界多个 I0 高度](16-choiceless-descent.md)
- [17 · 在外层限制第二幂集后，向确定性模型传递整秩嵌入](17-baire-rank.md)
- [18 · 从每个第二幂集参数的 sharp 到一列同高度的初等嵌入](18-relative-sharps.md)
- [19 · 有界树和连续归约不能生成基底上的种子测度](19-seed-obstruction.md)
- [20 · 高记忆弱准策略在任意正规测度下都反映到可数局面](20-local-strategies.md)
- [21 · 用强迫后可出现的正规超滤子刻画值域游戏](21-forced-traces.md)
- [22 · 由序数超滤子的限制识别遗失的集合](22-restriction-of-measures.md)
- [23 · 下降过程精确保留哪些实数集](23-real-stability.md)
- [24 · 两个塌缩规模给出的局部自嵌入](24-local-berkeley.md)
- [25 · 在恢复选择后的模型里用可数闭强迫加 HOD 自嵌入](25-closed-virtual-berkeley.md)

### 26–50

- [26 · 固定任意额外序数参数，并在一次扩张里处理整段 HOD](26-fixed-parameters.md)
- [27 · 同一个塌缩扩张中，对新 $N$ 的 HOD 结构作实际自嵌入](27-new-hod.md)
- [28 · Poveda 强迫的高超紧投影与不可达性保持](28-poveda-projection.md)
- [29 · 满支撑乘积的指标界和齐次化问题](29-products.md)
- [30 · 外层 HOD 无法包含在新 $N$ 的实数集参数 HOD 中](30-hod-separation.md)
- [31 · 高基数上一个 HOD 的 club 同时避开全部新 $N$ 的规范平稳分拆尾部](31-hod-clubs.md)
- [32 · 用不同高度的塌缩构成严格递降的 HOD 序列](32-descending-hods.md)
- [33 · 更高两塔的序数图及最终固定](33-eventual-fixing.md)
- [34 · 高塌缩后的参数不可辨识性](34-indiscernibles.md)
- [35 · 塌缩后任意确定性内模型中的 club 与地面基数](35-cardinal-clubs.md)
- [36 · 用普通 extendible 与一个跨高度嵌入代替 Vopěnka 基数](36-cross-height.md)
- [37 · 只在一个高度内取低对，得到全部不动点](37-rank-pairs.md)
- [38 · 超紧处的覆盖、逼近和向无选择模型的传递](38-supercompact-transfer.md)
- [39 · 单个普通 extendible 极限处的普遍弱准确定性](39-single-limit.md)
- [40 · 在单个较高超紧截段取得完整的 canonical 模型](40-one-upper-supercompact.md)
- [41 · 开的 $\omega_1$ 长游戏和可数闭强迫中的策略](41-open-games.md)
- [42 · 由任意集合上的普遍弱准确定性所得的变长游戏](42-diagonal-games.md)
- [43 · 任意可数完备超滤的可数有序积及其唯一性](43-ordered-products.md)
- [44 · 可数闭包点处的变长积和 $\omega_1$ 列的有序截段](44-variable-product.md)
- [45 · 所有 $\omega$ 长子列同时齐色的选择过程](45-ramsey-chains.md)
- [46 · 临界基数逐项增大时，可数有序积由直积盒生成](46-full-boxes.md)
- [47 · 奇异极限处任意分块有限列的齐性和自由集](47-free-sets.md)
- [48 · 重复同一个高完备超滤时的完备性和移位](48-high-completeness.md)
- [49 · 一套统一的普通策略和一个可检验的传递模型下界](49-transitive-lower-bound.md)
- [50 · 各种序型上的模型系统和逐点保持的统一策略表](50-uniform-models.md)

### 51–75

- [51 · 跨任意序数长度的游戏和在继续强迫后仍可使用的策略规则](51-ordinal-games.md)
- [52 · $\omega_1$ 长的超滤游戏中同时决定全部可数观测](52-long-observations.md)
- [53 · 任意序数多个递增测度上的实际齐性和普通长策略](53-arbitrary-length-boxes.md)
- [54 · 可数停局不需预定分段，重复同一测度的强迫界在 $\omega_1+1$ 失效](54-length-bound.md)
- [55 · 从有序商造一个在每个直积盒上都分裂的事件](55-box-obstruction.md)
- [56 · 同一测度用到 $\kappa$ 轮，且外层的新长记录仍合法](56-long-cover.md)
- [57 · 外层正规测度下全部可数序型的齐性与自由集](57-outer-ramsey.md)
- [58 · 原始 canonical 模型中良序小集族的强反覆盖](58-anti-cover.md)
- [59 · 任意序数上的可数支撑超积及真正保持可数上确界的移位](59-countable-support.md)
- [60 · 普遍弱准确定性给每个 $L(X)$ 的相容自嵌入，保持外部可数上确界](60-continuous-shifts.md)
- [61 · 把可数支撑提前选定，取得在新增保序映射下仍可用的整套模型](61-common-support.md)
- [62 · 统一普通策略的传递模型可同时满足外部可数公式的初等性](62-countable-elementarity.md)
- [63 · 允许一次量化整条可数列，并把可检验的量词秩任意提高](63-block-quantifiers.md)
- [64 · 同一系统内，每个嵌入都能保持到其临界点的全部量词秩，且界精确](64-exact-depth.md)
- [65 · 从普遍弱准确定性直接取得每个地面胜集在任意强迫中的解释](65-generic-interpretation.md)
- [66 · 新的连续前像在任意集合强迫后仍有胜方，及实数值函数的解释](66-forced-preimages.md)
- [67 · 任意强迫后跨全部新旧可数长度的同一套实数策略](67-coded-uniform.md)
- [68 · 新连续前像的界线已经出现在 $\omega+1$](68-limit-barrier.md)
- [69 · 胜集有半尺度时消去弱准策略的辅助记忆](69-comparison.md)
- [70 · 在相对 HOD 的有选择扩张中，得到真普遍 Baire 树和任意新连续前像的确定性](70-hod-universal.md)
- [71 · 相对 HOD 的第二步仍可用小强迫，并保留一段 Woodin 基数](71-small-hod-forcing.md)
- [72 · 包含变长游戏量词的可数公式，及可检验的有选择传递模型下界](72-game-formulas.md)
- [73 · 在原无选择模型内，普遍 Baire 实数集恰为 Suslin 且余 Suslin 的实数集](73-universal-baireness.md)
- [74 · 地面只用实数依赖选择时的投影及良基性传递](74-ground-real-transfer.md)
- [75 · 双重强迫中 $L(A,\mathbb R)$ 的初等嵌入候选证明](75-generic-embedding.md)

### 76–100

- [76 · 第 74、75 稿的文献范围和证明自检](76-generic-checks.md)
- [77 · 新截面、相对构造模型及跨所有新棋盘的准策略](77-new-sections.md)
- [78 · 只用两个普遍 Baire 实数谓词，在 ZFC 中检验整段构造模型的泛型嵌入](78-bounded-comparison.md)
- [79 · 一个可数传递模型容纳任意给定可数序型的 Woodin 基数和嵌套的实数确定性模型](79-countable-hierarchy.md)
- [80 · 从正则 $\Theta$ 反射连续编码的变长实数游戏](80-solovay-reflection.md)
- [81 · 保留一整段实数幂集的传递秩模型，其中每个实数集都普遍 Baire](81-determinacy-rank.md)
- [82 · 移去外部 $\Theta$ 正则性的相对 HOD 秩界](82-hod-enumerations.md)
- [83 · 在共尾性也可数的 Solovay 截段中得到普遍 Baire 树](83-singular-cut.md)
- [84 · 普遍 Baire 性与任意棋盘上连续前像的准确定性](84-collapse-comparison.md)
- [85 · 一对 $\Theta$ 上的树同时处理全部实数满射像偏序](85-one-theta-pair.md)
- [86 · 任意序数长的有限动作游戏，可以同时检查可数多个乘积开条件](86-positive-games.md)
- [87 · 对开谓词的布尔组合和对无限动作所能允许的精确范围](87-game-boundaries.md)
- [88 · 任意序数的正向开条件游戏与全部固定可数长度实数游戏等价](88-fixed-length-equivalence.md)
- [89 · 任意序数段、变长实数局及任意离散棋盘局的同一普通策略规则](89-long-uniform-games.md)
- [90 · 由一个实数谓词同时编码两种交错的确定性模型](90-two-cofinalities.md)
- [91 · 有真类多个 Woodin 基数的可数传递模型，以及不同高度之间相容的泛型解释](91-transitive-proper-class.md)
- [92 · 任意共尾阈值下的开条件，及强迫改变共尾性时的保持](92-cofinal-open-games.md)
- [93 · 同一局可并用任意多个不同共尾性的判定，并允许有限个界同时趋高](93-several-cofinalities.md)
- [94 · 一个正则指标上的任意有限重无界量词](94-iterated-unbounded.md)
- [95 · 多个正则指标按不降次序嵌套，及反向次序的一个障碍](95-ordered-cofinalities.md)
- [96 · 两个不可数正则指标反向嵌套，一项开目标已能读出 Mitchell 序](96-reversed-pair.md)
- [97 · 反向双重量词的单项开反例只需一个强不可达](97-inaccessible-counterexample.md)
- [98 · 后继基数上的反向双重量词及小族闭包](98-small-closure-games.md)
- [99 · 反向次序的宽度三反例，奇异强极限版本](99-singular-counterexample.md)
- [100 · 第 99 稿的局部组合需求及其强迫检验](100-local-separation.md)

### 101–125

- [101 · 反向双层量词的一个最小反例，每项只查先后两位且要求相反](101-two-literals.md)
- [102 · 一块固定可数棋盘同时反映所有向上开放条件游戏，ZF 中不需要先有确定性](102-countable-board.md)
- [103 · 任意长度的实数游戏，按可数多个超滤极限判任意胜集](103-measure-games.md)
- [104 · 向上判胜时，I 可处处下 Baire 空间中的实数，II 可处处下 Cantor 空间中的实数](104-topological-actions.md)
- [105 · 同一长局同时读取乘积开证据和超滤极限](105-joint-ultrafilter-games.md)
- [106 · II 的超滤位也完全可见时，正规测度给出普通确定性](106-visible-normal.md)
- [107 · 两方的超滤位与原始开证据同时可见](107-mixed-normal.md)
- [108 · 每个正规测度位置都允许双方各走一步，以及任意有限输出的变长子局](108-two-step-measures.md)
- [109 · 每个标记位置可容纳完整的可数序数局](109-countable-blocks.md)
- [110 · 任意有限个正规测度的像，允许同一段内的任意序数偏移](110-normal-images.md)
- [111 · 读取正规测度下的任意开集族，不再限制每份证据经过哪些位置](111-normal-open.md)
- [112 · 可数列任意读数的准备，分层的有序域及一个同时转移引理](112-row-transfer.md)
- [113 · 可数多个任意像的联合确定性，普通开证据和测度开证据同时保留](113-repeat-measures.md)
- [114 · 同一长局的许多正规测度及后续任意长的行动](114-many-cardinals.md)
- [115 · 行内是整局游戏，行间可以有任意有限次正向联系](115-row-profiles.md)
- [116 · 沿行取一次正规测度极限，仍可对整个极限游戏继续取极限](116-normal-arrays.md)
- [117 · 预测完整的辅助记录，沿一棵树同时取可数多个测度极限](117-predicting-rows.md)
- [118 · 无统一有限深度的正规测度反复取极限](118-all-powers.md)
- [119 · 所有有限测度幂的策略证明](119-array-proof.md)
- [120 · 所有有限测度串的严格前缀次序，进一步只使用已经结束的区间](120-word-order.md)
- [121 · 所有有限测度串，不再要求标签的次序](121-all-words.md)
- [122 · 从许多不同长度的真实区间记录取极限](122-word-proof.md)
- [123 · 每个有限集位置内还可下一场任意长游戏，及对应公理的等价](123-long-positions.md)
- [124 · 子阵列上相同的对局必同胜负时，可以完全去掉胜集的构造限制](124-array-quotient.md)
- [125 · 可以在原局以后再进行 $\kappa$ 步的取样，还可对可数有序积作任意测试](125-array-sampling.md)

### 126–150

- [126 · 正规滤子的精确刻画，只需在阵列以后再让 II 下一手实数](126-filter-criterion.md)
- [127 · 一个细测度就能消去 $\Theta$ 上界，终局答复直接数出全部超滤扩张](127-all-filter-extensions.md)
- [128 · 只把有限集按长度分层就能检测可数性，不需另设最后一手](128-orders.md)
- [129 · 可数有序积的上确界投影，与高记忆无界分枝树](129-sup-projection.md)
- [130 · 由实数码的置换轨道同时满足 $\omega_1$ 多项要求](130-orbit-completeness.md)
- [131 · 可数有序积的上确界以下，完整的最小支持、Rudin–Keisler 类型及自映射](131-initial-types.md)
- [132 · 任意序数值的精确支持，包含可数积的上端点](132-ordinal-support.md)
- [133 · 任意可数序型的有序积，每个序数值只需要有限多个切口](133-cut-support.md)
- [134 · 可数多种正规测度的齐次性与混合闭无界测度](134-mixed-club.md)
- [135 · 混合正规测度的可数有序积，任意序数值函数的有限分解](135-mixed-compression.md)
- [136 · 混合有序积的全部短序数列像，及其精确等价关系](136-short-images.md)
- [137 · 有限 Fubini 商与普通迭代，怎样同时给 $\kappa$ 列商点取代表](137-finite-lifts.md)
- [138 · 正规测度有限支持商的 Veblen 型精确公式](138-veblen.md)
- [139 · 真正的可数有序积的序型，及高共尾共同不动点](139-first-high-fixed.md)
- [140 · 两个可数混合正规积间的一切函数规约](140-normal-maps.md)
- [141 · 实数样本的秩游戏和 Solovay 测度的精确首个商](141-real-rank-game.md)
- [142 · 在 $\mathrm{AD}_{\mathbb R}$ 之上，$\Theta$ 正则当且仅当一次真实二重商充满普通迭代](142-regular-fubini.md)
- [143 · 有限支持模型的临界点及共同不动点枚举的初等性](143-fixed-hulls.md)
- [144 · 实数参数上的共同临界点正是 $\Theta$](144-theta-indiscernibles.md)
- [145 · 不加 DC 的秩界、全序数编号及两种选取要求](145-rank-without-dc.md)
- [146 · 不加 DC 的全高相对构造模型及其共同临界点](146-common-shifts-zf.md)
- [147 · 公共临界点严格弱于实数确定性的一项检验](147-weak-shift-separation.md)
- [148 · 以一张不能同时选出的长表刻画 $\mathrm{AD}_{\mathbb R}$](148-long-table-criterion.md)
- [149 · 一张同时实现所有可数有序投影的表，恰到 $\Theta$ 处分岔](149-simultaneous-projections.md)
- [150 · 任意序数长的可数支撑商，及从两个商读回 $\operatorname{cf}\Theta$](150-arbitrary-countable-support.md)

### 151–151

- [151 · 一个可数完备超滤的 $\omega_1$ 值商完全由闭无界投影生成](151-closed-projections.md)
