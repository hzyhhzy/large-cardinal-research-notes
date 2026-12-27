# 不同高度可以有不同的 Berkeley 结构吗

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里试一种把强度放在有向图上的公理。图里允许自环，保边映射只须单射，并且每条边的像仍是边。没有要求整个宇宙中真的存在某个 Berkeley 基数。下面恰好能证明若公理成立，全局连 proto-Berkeley 序数都没有，但从任意高处往上能找到满足 ZF 且有 Berkeley 基数的传递秩段。

图的非刚性与 Berkeley 性质的联系在文献中已有研究。参看 Marwan Salam Mohammd 的博士论文 [Contributions to the Theory of Large Cardinals Beyond Choice](https://hdl.handle.net/2445/227606)，第二章，尤其 [Theorem 2.5.1，正文第 28 页](https://diposit.ub.edu/server/api/core/bitstreams/22b0024a-9b18-4d69-8fda-edca4e80ff5c/content)。下文独立给出所用的图编码。这里的量词安排强调给定逐点固定区，先找一个顶点域，再对这个域上的所有图求解。

## 1　规则

称传递集 $U$ 为宇宙，若 $\omega\in U$，$U$ 对无序对、并、幂集封闭，并且对每个 $I\in U$ 与任意函数 $f:I\to U$ 都有 $f[I]\in U$。这是通常的 Grothendieck 宇宙闭包，明确放在不加选择的 ZF 中。

对于 $X,D\in U$，记 $R(X,D,U)$ 为

> $X\subseteq D$。以 $U$ 为顶点集的每张有向图都有一个保边单射，逐点固定 $X$，却移动 $D$ 中至少一个顶点。

本篇的候选公理是

$$
\mathsf G:\qquad \forall X\ \exists U\ \exists D\in U\quad
U\text{ 是宇宙},\quad X\in U,\quad R(X,D,U).
$$

$X,D$ 只是预先选好的两块顶点。图随意，映射依图而变，无需选择表。下面推导不把相容性当前提。即使结论出乎意料，仍需要检验公理本身会不会矛盾。

### 宇宙的高度

令 $\lambda=U\cap\mathrm{Ord}$。按 $\alpha<\lambda$ 归纳，由幂集和像集封闭得 $V_\alpha\in U$。反向按元素归纳，由 $x\in U$ 及每个成员的秩在 $U$ 内，先收齐这些秩的后继再取并，得 $\operatorname{rank}(x)\in U$。故 $U=V_\lambda$。这个 $\lambda$ 是大于 $\omega$ 的极限，且无 $\alpha<\lambda$ 到 $\lambda$ 的共尾函数。每个 $a\in U$ 的任意子集都在 $U$ 中，所有定义在 $a$ 上取值于 $U$ 的函数的图也都在 $U$ 中。特别地，以全部外部子类为类，$(U,\mathcal P(U))$ 满足带全类替代的二阶 ZF。

## 2　一张图能要求什么

**编码引理。** 若 $R(X,D,U)$，则对 $U$ 上任意有限个有限元关系，都有一个逐点固定 $X$ 且移动 $D$ 中某点的自单射，同时保持并反映全部关系。

使用 Kuratowski 序偶，以下每个加标签的对象均以 $\langle D,z\rangle$ 的形式编码，故不属于 $D$。否则会有一条有限隶属环。所有有限元组都在 $U$ 中。

1. 给每个 $x\in U$ 设一个主点 $c(x)$。若 $x\in D$ 就取 $c(x)=x$，否则用加标签的点。以下其他类型都使用互不混淆的标签。
2. 对每个关系符号和每个真值各用一种元组点。每个元组只设一个该符号的元组点，其类型取决于真值。另为每个位置 $i$ 和每个 $x$ 设一个位置点 $p(i,x)$。从元组点向 $p(i,x_i)$ 连边，从 $p(i,x)$ 向 $c(x)$ 连边。
3. 每种类型使用一个标记点。只有标记点有自环。将它们排成有限顺序，从第 $i$ 个向第 $k$ 个连边当且仅当 $i\le k$。每个主点、元组点、位置点再向自己的唯一类型标记点连边。其余顶点一律孤立。

保边单射必在自环点上给出一个保序置换，于是固定每个标记点，又因单射不把其他点映成标记点。由出边可知它保留所有类型。它对主点的作用给出一个自单射 $j:U\to U$，位置点的像由 $j$ 确定，元组点的像也由 $j$ 确定，故真值保持。因 $c$ 在 $D$ 上恒等，所需固定和移动都保留。

### 得到完整的初等性

给任意一个外部关系 $A\subseteq U$，可以在引理的有限个表中加上 $(U,\in,A)$ 的真值表。具体做法如下。

* 每个 $s:\omega\to U$ 都是 $U$ 的元素，用一个一元关系区分这些赋值，再用三元关系记录 $s(n)=y$。附加 $0$ 与自然数上的后继表，保证每个自然数固定。
* 给带自然数变量编号的有限公式取通常的自然数编码。用二元表记录 $(m,s)$ 是否表示公式 $m$ 在赋值 $s$ 下为真。这是对**集合结构**的通常真值表，在外界使用 ZF 定义即可，无需真值表属于 $U$。
* 因 $j(s)(n)=j(s(n))$ 且 $j$ 逐点固定公式编号，任意带有限参数的公式都保真且反映。一个有限元组可以用常值填充其余坐标扩成这样的赋值。

于是每个 $A$ 都有一张 $j:(U,\in,A)\to(U,\in,A)$ 初等，逐点固定 $X$ 且移动 $D$ 中某点。可额外指定有限多个常元。反过来，只需能对任意二元关系作为附加谓词取得这样的初等图，即蕴涵原图条件。

## 3　这个图条件的准确下界

对 $U=V_\lambda$ 和 $0<\delta<\lambda$，暂写 $B^*(\delta,\lambda)$ 表示

$$
\forall A\subseteq V_\lambda\ \forall\xi<\delta\
\exists j:(V_\lambda,\in,A)\longrightarrow(V_\lambda,\in,A)
\quad j\text{ 初等},\quad\xi<\operatorname{crit}(j)<\delta.
$$

各张图的图像关系都可看作 $U$ 的外部子类。谓词 $A$ 也允许是 $U$ 的任意外部子类。用有限标签编码为单谓词，可同时要求保留任意给定的有限多个谓词、关系和常元。

**定理。** $\mathsf G$ 在 ZF 中等价于

$$
\forall\eta\in\mathrm{Ord}\ \exists\delta,\lambda\
  \bigl(\eta<\delta<\lambda,\quad V_\lambda\text{ 是宇宙},\quad
  B^*(\delta,\lambda)\bigr).
$$

**证明。** 正向仅需 $X=\eta+1$ 的图条件。取得 $U=V_\lambda,D$，令 $b=\operatorname{rank}(D)+1<\lambda$。第 2 节对每个 $A$ 给出的初等图 $j$ 都有临界点 $h$ 满足 $\eta<h<b$。上界来自移动 $D$ 中某个点。若 $j$ 逐点固定 $b$ 以下的序数，则按秩归纳它逐点固定 $V_b$，矛盾。

在外界选最小 $\delta<\lambda$，使每个 $A$ 都可取 $\eta<h<\delta$。若对某个 $\xi<\delta$ 和某个 $A_0$ 没有临界点介于 $\xi$ 与 $\delta$ 的图，则 $\xi>\eta$。给任意 $A$，把 $A_0,A,\xi$ 一起编码。由 $\delta$ 的性质取得的图必固定三个参数。其临界点介于 $\eta$ 与 $\delta$，但不能大于 $\xi$，也不能等于固定点 $\xi$。因此 $\xi$ 自己就可作统一上界，矛盾。这里复用了 [Bagaria–Koellner–Woodin 预印本，第 13–14 页，Theorem 3.4](https://par.nsf.gov/servlets/purl/10149501#page=13) 的最小性论证，改为对 $U$ 的任意外部谓词最小化。

反向给任意 $X$，取 $\eta>\operatorname{rank}(X)$，由右式得到 $B^*(\delta,\lambda)$。置 $D=V_\delta\in U$。给任意图，将边集编码为 $U$ 的子类，取保持它且临界点介于 $\eta,\delta$ 的初等图。由按秩归纳，该图逐点固定 $X$，同时移动 $D$ 中的临界点。证毕。

**推论。** 对每个这样的 $(\delta,\lambda)$，$\delta$ 是真正的初始序数，且

$$
(V_\lambda,\mathcal P(V_\lambda))\models
\mathrm{ZF}_2+\text{“$\delta$ 是 Berkeley 基数”}.
$$

若有 $\alpha<\delta$ 和满射 $f:\alpha\to\delta$，要求固定 $f$ 且临界点大于 $\alpha$，便逐点固定了 $\delta$，矛盾。再取任意 $M\in V_\lambda$ 传递且 $\delta\in M$，要求固定 $M$。限制到 $M$ 得初等自图，图属于 $U$ 且临界点不变。$\delta$ 在这些模型里的 Berkeley 性质成立。

由任意高的 $\delta$ 可见，公理蕴涵存在一整个真类的这类传递模型。因此它也推出对应的一阶算术一致性陈述。更精确地，这些模型本身还满足上面的全参数 $B^*$ 条件，可直接用二阶语言中的图条件表达，或用集合结构的赋值码加类真值表表达初等性。这里的“两阶”均不含全局选择。

## 4　不可能把这些局部基数拼成全局基数

由第 3 节，任意 $\eta$ 以上都有临界点 $h$，带一张初等图

$$
e:V_{h+1}\longrightarrow V_{L+1},
\qquad
L=e(h)>h,\quad\operatorname{crit}(e)=h.
$$

这是将 $j$ 限制到 $V_{h+1}$ 的结果。由[可数检测](../proof-drafts/Proof.md)知，全局不存在 proto-Berkeley 序数。故绝不能把 $\mathsf G$ 宣称为在同一宇宙里蕴涵 Berkeley。强度下界是模型存在，不是全局蕴涵。

把上式中所有可能的首坐标记作 $H$。若 $V_\lambda$ 如第 3 节所述且 $B^*(\delta,\lambda)$，则

$$
H\cap[\delta,\lambda]=\varnothing,\qquad\sup(H\cap\lambda)=\delta.
$$

先排除 $\delta\le h<\lambda$。因 $\lambda$ 为宇宙高度，$h+\omega+2<\lambda$。对 $e$ 的那串阻碍超滤，给定任意所需的小参数都在 $V_\lambda$ 内。第 3 节取得的低图可要求固定 $h$ 与超滤序列，限制到 $V_{h+\omega}$ 后直接矛盾。

再排除 $h=\lambda$。此时 $e:V_{\lambda+1}\to V_{L+1}$，因两段各自可定义其中的最大秩层，$e(V_\lambda)=V_L$。于是 $e$ 限制在 $V_\lambda$ 上给出初等图 $V_\lambda\to V_L$，固定 $\delta$。$V_\lambda$ 中成立的 ZF 及“$\delta$ 是 Berkeley 基数”全部搬到 $V_L$。后者对集合结构的初等性判断绝对。又 $L$ 满足[可数检测第 3 引理](../proof-drafts/Proof.md)的界，特别地 $L>\lambda+\omega\cdot 2$。因此在 $V_L$ 内就能取阻碍 $\lambda$ 的低图，仍与可数检测矛盾。

最后由 $B^*$ 可取临界点在 $\delta$ 以下共尾，得到所写的上确界。

**边界检验。** 对任意 $\eta$，若新要求对所有闭无界真类都能选 $\lambda$ 落入其中，这会矛盾。令 $f(\alpha)=\min(H\setminus(\alpha+1))$。$f$ 的闭包点构成一个闭无界真类，在其中的 $\lambda$ 必有 $H\cap\lambda$ 共尾，违背上面的间隙。这个要求甚至只需对无参数可定义的闭无界真类就失败。

另一方面，若外界恰有一个 Berkeley 基数 $\delta$，在其上还有宇宙 $V_\lambda$，则第 3 节的**单个** $B^*(\delta,\lambda)$ 已经成立。取带 $V_\lambda,A$ 的高处集合，给它一张固定这两个参数的自图，再限制即可。这个检查没有给出无界版本的相对一致性上界。它只说明固定一组高度没有偷渡显然矛盾的附加结构。

## 5　下一步

若要把这个构造提高到有其自身的模型，不能把各个 $\lambda$ 直接放入闭无界类。一个可测试的下一步是把较小见证的高度限制在 $\delta$ 内，考察 $\delta$ 是否同时是许多更小的 $\lambda'$ 的极限。前面的禁止区间从 $\delta$ 开始，因而不直接排除这个方向。
