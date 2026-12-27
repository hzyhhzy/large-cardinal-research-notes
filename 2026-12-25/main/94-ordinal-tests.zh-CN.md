# 94　只取序数的一次幂集，再加其预良序长度有界，就排除 proto-Berkeley

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

记 $T^-$ 为 ZF 去掉幂集、保留完整收集。以下给出一个比[两重幂集定理](../extensions/126-two-powers-no.zh-CN.md)需要更少对象的反证。这里不假设选择、依赖选择或完整反射，也不假设存在任意高的累积层级。

**定理。** 给 $T^-$ 加下列两条即可排除单个 proto-Berkeley。

1. 每个序数 $\alpha$ 的幂集 $\mathcal P(\alpha)$ 是集合。
2. 对每个序数 $\alpha$，存在某个序数不能被 $\mathcal P(\alpha)$ 的任何子集满射。

第二条指有共同严格上界 $\Theta(\mathcal P(\alpha))$ 约束 $\mathcal P(\alpha)$ 子集上的所有预良序长度。不要求全体预良序是集合，甚至没有假定同一序数上的全部超滤能组成集合。构造同时仿照[原反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)与[变宽乘积](93-product-rank.zh-CN.md)，新的步骤是第三节将一列实际超滤换成一列序数并一次取齐所有违例的测试。

## 一　乘积及可宣告的序数值

对每个序数 $i$ 递归作

$$
P_i=\prod_{\xi<i}\theta_\xi,\qquad \theta_i=\Theta(P_i).
$$

$P_i$ 存在，因为它由从一个序数到另一个序数的函数组成。图可编码进某个序数的幂集，故第二条给出所需界。$\Theta$ 取最小未出现的商长度。$\theta_i\ge2$，初始空积取单元素集。这里的商长度是在子集上预良序取商所得的序型。

事实上 $\theta_i$ 可一律换成任何事先给定、可统一定义并至少为 2 的序数递归界，只须对每个 $i$ 上使 $P_i/D$ 按逐点比较模 $D$ 良序的超滤 $D$，有

$$
R_i(D)=\operatorname{otp}(P_i/D)<\theta_i.
$$

其余超滤无须赋值。乘积、每个具体超滤的商与良序判定只用集合操作。商由对各代表作替代取得。称极限 $a>\omega$ 合格，若对所有 $i<a$ 均有 $\theta_i<a$。合格序数是闭无界的，取任意起点，交替提高界，做 $\omega$ 步取上确界即可。

## 二　只记录一个序数序列所要求的最小临界点

反设 $\delta$ 是 proto-Berkeley。在所有定义中将 $\delta$ 固定。对合格 $a>\delta$ 按序数递归定义 $Q_a,m_a$。

$Q_a$ 是下列严格递增图 $t:a\to a$ 的集合。要求它固定 $\delta$，存在最小移动点 $c<\delta$，并且对所有合格 $k\in(\delta,a)$ 及 $F:\omega\to\theta_k$ 满足

$$
t(k)=k,\quad (\forall n)\ t(F(n))=F(n),\quad m_k(F)\text{ 有定义}
\quad\Longrightarrow\quad
t(m_k(F))=m_k(F).
\tag{1}
$$

$\theta_k<a$，所以这些求值都合法。这里甚至无需 $t$ 自身初等。$Q_a$ 存在，因为所有 $a\to a$ 函数形成集合。

记 $\operatorname{Fix}_a(t)=\{i<a:t(i)=i\}$。给 $F:\omega\to\theta_a$，令 $m_a(F)$ 为满足下列要求的图 $t\in Q_a$ 的最小可能临界点，无解时未定义。要求是

$$
\text{对每个 }a\text{ 上超滤 }D,\quad
R_a(D)\in\operatorname{ran}(F)
\Longrightarrow\operatorname{Fix}_a(t)\in D ,
\tag{2}
$$

其中前件要求该序型有定义。再记 $\mathcal T_a(F)$ 为通过 (2) 并达到这个最小值的图集。$m_a$、$\mathcal T_a$ 是用分离和替代得到的集合，其自变量来自集合 $\theta_a^\omega$。对单个 $D$ 的量化可直接放进分离公式。式 (1) 只引用低层 $m_k$，不存在自指。

## 三　一次收集就证明全部 $m_a(F)$ 有值

给定 $a,F$。对于 $(S,n)\in\mathcal P(a)\times\omega$，若有 $a$ 上超滤 $D$ 满足

$$
S\notin D,\qquad R_a(D)=F(n),
$$

就用收集得到至少一份这样的违例。取带标记的关系 $B$，保证每条记录都是真正违例。可以有多个答案。这里的自变量是 $a$ 的子集与一个自然数，不是超滤。

在一个传递集里包住 $\delta,a,F,B$、$\theta$ 表到 $a$、所有 $P_i,\mathcal P(i)$（$i\le a$）、全部较低 $m_k$ 的表，以及 $B$ 所涉及的每个 $D$ 与其秩标记。可将这些对象合并为有限元组 $b$，取 $b\in y$ 且 $y$ 传递，应用 proto-Berkeley 到 $y\cup\{y,\{y,b\}\}$。由唯一的顶端项及其内部的成员关系，所得初等自图 $v$ 固定整个元组，各分量也固定。令 $t=v\upharpoonright a$。它在较低的每个 $k$ 及序数列逐项固定时保持 $m_k(F')$，故 $t\in Q_a$。对序列的逐项搬运只用自然数固定。每个低层的序数列本身作为低层表中的自变量已纳入传递集，未定义者无需检查。

对任一出现在 $B$ 中的 $D$，$v(D)$ 也是真违例，且两者的商序型都等于某个相同的 $F(n)$。因此 $v(D)=D$。理由是[变宽乘积引理](93-product-rank.zh-CN.md)在这里仍逐字有效。只需 $v$ 作用在全部 $i\le a$ 的子集和全部乘积函数、并保持其截段、取值、比较集关系。对移动的 $i<a$，集合 $\{v(g)(i):g\in P_i\}$ 的序型严格小于 $\theta_i$。即使只取第一节最后所说的超滤商界，也可把这个集合识别为 $P_i$ 模 $\{A\subseteq i:i\in v(A)\}$ 的商序。所有比较都在外面进行，不要求传递集自身对外部超滤的全部断言正确。

若 $S=\operatorname{Fix}_a(t)$ 违反 (2)，对应的 $(S,n)$ 有收集好的 $D$，且 $v(D)=D$。递归定义 $A\subseteq a$ 满足

$$
i\in A\quad\Longleftrightarrow\quad i\notin v(A\cap i).
$$

在 $i\notin S$ 处，$v(i)>i$，故 $A$ 与 $v(A)$ 在该点相反。由 $S\notin D$ 与 $v(D)=D$ 矛盾。于是 $t$ 通过全部测试。

## 四　只需序数上的两个增映射

对合格的 $\delta<a<b$ 称一张严格增映射

$$
j:\max(a,\theta_a)\longrightarrow\max(b,\theta_b)
$$

合用，若 $j(\delta)=\delta$，$j$ 将 $a$ 以下送到 $b$ 以下、$\theta_a$ 以下送到 $\theta_b$ 以下，且

* 对每个 $F:\omega\to\theta_a$，$m_b(j\circ F)=j(m_a(F))$。
* 有一张函数 $w:b\to\theta_a$，使得给定任意 $F:\omega\to\theta_a$，有某个 $u\in Q_b$ 的临界点为 $j(m_a(F))$，并且

  $$
  \forall\beta<b\quad
  w(\beta)\in\operatorname{ran}(F)\Longrightarrow u(\beta)=\beta.
  \tag{3}
  $$

这样的图在外层嵌入移动高度 $a$ 时自然产生。具体地，若外层图 $v$ 将 $a$ 处的整份记录移到 $b$ 处，取 $j$ 为其序数限制。记录包含 $a,\theta_a$、$\theta$ 到 $a$、所有 $\mathcal P(a),P_a$ 的元素、$m_a$、每个 $F$ 对应的全部 $\mathcal T_a(F)$，及图与不动点集的对应。则第一条成立。对 $\beta<b$ 令

$$
D_\beta=\{A\subseteq a:\beta\in v(A)\},\qquad w(\beta)=R_a(D_\beta).
$$

布尔运算证明这是超滤，$[f]\mapsto v(f)(\beta)$ 将商保序嵌入 $\theta_\beta$，故 $w$ 有定义且取值小于 $\theta_a$。给定 $F$ 选任一 $t\in\mathcal T_a(F)$，取 $u=v(t)$，即属 $\mathcal T_b(j\circ F)$。若 $w(\beta)$ 在所给列中，则由 (2)

$$
\operatorname{Fix}_a(t)\in D_\beta,\qquad
\beta\in v(\operatorname{Fix}_a(t))=\operatorname{Fix}_b(u).
$$

这就是 (3)。$\beta\mapsto D_\beta$ 及 $w$ 可用替代，不用形成所有可能的 $D$。外层图无需作用于 $D_\beta$。

存在合格的 $h>\delta$ 可被合用图送往任意高。否则递归取长为 $\delta+1$ 的严格递增合格序数列 $H$。起点取首个超过 $\delta$ 的合格序数，每个后继取严格超过前项及前项全部合用目标的最小合格序数，极限取上确界。将 $H,\delta$ 和各处的整份记录合并，按第三节的顶端标记法取外层图 $v$ 固定它们，临界点 $c<\delta$。于是 $a=H_c$ 可以送往 $b=H_{v(c)}\ge H_{c+1}$，违背后继项的选择。

因为 $\delta^\delta$ 是集合，某一个低处限制一定支持任意高的目标，否则替代可统一界住。于是取合用图 $d,e$ 由 $h$ 分别送往 $k,L$，使

$$
\delta<h<k<L,\qquad d\upharpoonright\delta=e\upharpoonright\delta .
$$

## 五　一列序数完成反证

取 $e$ 的见证 $w:L\to\theta_h$，递归令

$$
\beta_0=k,\qquad F(n)=w(\beta_n),\qquad
\beta_{n+1}=d(F(n)).
$$

$\beta_{n+1}<\theta_k<L$，故递归合法。由 (3) 取 $u\in Q_L$，其临界点为 $e(m_h(F))$，且 $u$ 固定全部 $\beta_n$。于是 $u$ 既固定 $k$ 又逐项固定 $d\circ F$。由 (1) 和 $d$ 的第一条性质，$u$ 固定

$$
m_k(d\circ F)=d(m_h(F))=e(m_h(F)).
$$

这正是 $u$ 的临界点，矛盾。

最后两个阶段的论证只涉及增映射和序数列。收集只用于第三节捕捉违例，$\Theta$ 界只用于第一节制定乘积的宽度。

## 六　单个高度足够

更局部地，假设某个 $\Omega>\delta$ 满足[第 92 篇](92-bounded-witnesses.zh-CN.md)的 $B(\Omega)$，且对每个 $\alpha<\Omega$ 都有 $\mathcal P(\alpha)$ 为集合。则可直接排除 $\delta$ 是 proto-Berkeley。此处不假设 $V_\Omega$ 存在，或 $\mathcal P(\Omega)$ 存在。

全部高度和 $\theta_i$ 都限制在 $\Omega$ 以下。因为 $\Omega$ 正则，$\Omega$ 内较短的既有界列有共同上界，乘积 $P_i$ 可由一个较低序数的幂集形成，且秩低于 $\Omega$。$\Theta(P_i)\le\Omega$ 由 $B(\Omega)$ 立即得到。若等号成立，对每个 $\beta<\Omega$ 收集 $P_i$ 子集上长度为 $\beta$ 的预良序编码。由于编码的秩有同一个低于 $\Omega$ 的界，这些编码的集合便可用取长度的函数映满 $\Omega$，违反 $B(\Omega)$。因此 $\theta_i<\Omega$。

合格序数在 $\Omega$ 中闭无界，集合递归与记录照旧。第四节的高度阶梯只有 $\delta+1<\Omega$ 项，故不会越界。最后按低处限制统一界住目标时，指标集 $\delta^\delta$ 秩小于 $\Omega$，再用 $B(\Omega)$ 即可。由此得到所需的两个目标，反证完成。

**推论。** 在 $T^-$ 中，若 $\delta<\lambda$，$\delta$ 是 proto-Berkeley 且 $\lambda$ 是 Berkeley，那么必有 $\alpha<\lambda$ 使得 $\mathcal P(\alpha)$ 不存在。实际上只需检查 $\delta$ 以上第一个 $B$ 高度以前的序数。对照第 92 篇，哪怕没有完整累积层，所需的失败也必须已经出现在某个可良序的集合上。
