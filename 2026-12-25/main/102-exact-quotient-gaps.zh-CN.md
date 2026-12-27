# 102　只要每套商长还漏掉任意大的值，就能把第一次崩溃推到临界基数本身

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

本篇在任意 $T_{\rm ord}$ 模型内工作，即 ZF 去掉幂集，保留完整收集，并保留每个序数的全部子集所成的集合。相比[第 129 篇](../extensions/129-small-graph-test.zh-CN.md)，本篇无需把一批自图限制收进同一个集合，也不用预先给出商长上界。只要**每一套商长偶尔跳过某些序数**即可。对一般模型的加强仍有明确的条件。

设 $\delta$ 是 proto-Berkeley。固定任意集合参数 $p$。以下为二择一结论。

1. 对任意序数 $\xi$，都有从 $\mathcal P(\delta)$ 的子集到 $\xi$ 的满射。
2. 存在固定的序数 $\eta>\delta$、位置 $i<\eta$ 和固定的严格递增序数列 $b:i\to\mathrm{Ord}$，各项至少为 $2$。对于每个充分大的序数 $\gamma$，均有一个 $i$ 上超滤 $D$ 满足

   $$
   \operatorname{otp}\Big(\big(\prod_{j<i} b(j)\big)/D\Big)=\gamma .
   $$

   其中 $D$ 可以取成一张固定 $p,\eta,\delta$、临界点低于 $\delta$ 的传递集初等自图 $v$ 在 $i$ 处导出的超滤

   $$
      i<v(i)<\eta,\qquad D=\{A\subseteq i:i\in v(A)\}.
   $$

   还能要求 $v(b)\restriction i=b$ 且 $v(b)(i)=\gamma$。

第二项要求**一个底座、同一套乘积、精确得到整条序数尾段**。只知道商长无界弱得多。下文的证明还允许预先指定任意可定义的新的起始下界 $B(i,b)$。

## 1. 在第一个没有间隙的位置停下

反设第一项失败。取一个 $\eta_0>\delta$ 不可从 $\mathcal P(\delta)$ 的子集满射。对任意给定 $\eta\ge\eta_0$，将用到一次如下递归。

在 $i<\eta$ 处，假设已得到 $b=\theta\restriction i$。在所有至少为 $2$、严格大于 $\sup_{j<i}b(j)$ 以及指定下界 $B(i,b)$ 的序数中，找出最小的 $\gamma$，使**不存在**以下见证。

* 初等自图 $v:M\to M$，$M$ 传递，含 $b,p,\delta,\eta,\mathcal P(\eta)$，固定 $p,\delta,\eta$，临界点低于 $\delta$，且 $i<v(i)$。
* $v(b)\restriction i=b$ 且 $v(b)(i)=\gamma$。
* 对导出超滤 $D=\{A\subseteq i:i\in v(A)\}$，$\big(\prod_{j<i}b(j)\big)/D$ 是序型恰好为 $\gamma$ 的良序。

找得到就用该值作 $\theta_i$。若找不到，便已有第二项。注意 $v(b)$ 是一张定义域为 $v(i)$ 的函数，这里可以把函数及其定义域的表也明列为要求。取导出超滤时可要求传递集含所有所需的布尔运算，以保证其绝对正确。整个检验是一条公式，允许对单个超滤或图作量化，不把所有图收进一个集合。

假定始终能继续。得到 $\theta$ 后置

$$
L(\eta)=\sup(\{\eta+1\}\cup\{\theta_i+1:i<\eta\}).
$$

由最小化得到统一的递归，取 $\eta_{n+1}=L(\eta_n)$，$\eta_*=\sup_n\eta_n$。若某轮失败即取第一轮第一个失败位置。以下均假定每轮成功，记第 $n$ 轮的表为 $\theta^n$，$P_i^n=\prod_{j<i}\theta_j^n$，$i\le\eta_n$。这些对象都是集合，因为其元素可用一个序数的子集编码。

## 2. 局部严格不等式来自避开等号

对 $\eta_n$ 上的超滤 $D$，只有当 $P_{\eta_n}^n/D$ 良序且序型严格小于 $\eta_{n+1}$ 时才记这个序型为 $r_n(D)$。即使全体超滤不存在，是否有给定值仍是一条公式。

取足够大的传递集，保证下述所有必需的实际集合和运算都在其中，并用顶端标记要求初等自图 $v$ 固定 $p,\delta$、高度和乘积表等。请特别包含全部 $b=\theta^n\restriction i$ 及截段运算。对 $i<\eta_n$ 且 $i<v(i)$，置

$$
w_i=\{A\subseteq i:i\in v(A)\},\qquad
C_i=\{v(f)(i):f\in P_i^n\}.
$$

由于 $v$ 固定 $\theta^n$，可得

$$
v(\theta^n\restriction i)=\theta^n\restriction v(i),\qquad
C_i\subseteq\theta_i^n.
$$

由比较集运算，$P_i^n/w_i$ 保序同构于 $C_i$。所以 $\ell_i=\operatorname{otp}(C_i)\le\theta_i^n$。若等号成立，$v$ 正好是第一节递归**排除**的见证。于是

$$
\ell_i<\theta_i^n .
$$

这里只用到本次 $v$，即使任意其他超滤的商长很大也没关系。

因此[第 93 篇](93-product-rank.zh-CN.md)的移动证明适用。若 $E=v(D)\ne D$，$D,E$ 都是真超滤且两边秩都有定义，则有 $r_n(D)<r_n(E)$。确实 $E$ 集中在 $i<v(i)$ 的点上，把 $f$ 送到函数 $i\mapsto\operatorname{otp}(C_i\cap v(f)(i))$，在其余位置填零。这个函数在 $E$ 下小于 $i\mapsto\ell_i$，因为 $v(f)(i)=v(f\restriction i)(i)\in C_i$。比较集保证严格保序，故得结论。

对每个 $\beta<\eta_n$，$D_\beta=\{A\subseteq\eta_n:\beta\in v(A)\}$ 也满足

$$
r_n(D_\beta)\le\theta_\beta^n<\eta_{n+1}.
$$

这里只要非严格的第一步，因为商的元素可在 $\beta$ 处取值，嵌入 $\theta_\beta^n$。

## 3. 最小临界点表

采用[第 128 篇](../extensions/128-first-theta-exact.zh-CN.md)的多层高度。令 $\mathcal F=\prod_{n<\omega}\eta_{n+1}$。对 $\delta\le a<\eta_0$ 递归定义 $Q_a,T_a,m_a$。

$Q_a$ 中的 $t:\eta_*\to\eta_*$ 严格递增，固定 $\delta$，把每个 $\eta_n$ 以下的序数送到 $\eta_n$ 以下，有临界点低于 $\delta$，且满足

$$
\delta\le k<a,\quad F\in\mathcal F,\quad
t(k)=k,\quad t\circ F=F,\quad m_k(F)\text{ 已定义}
\quad\Longrightarrow\quad t(m_k(F))=m_k(F).
$$

$T_a(F)$ 为 $Q_a$ 中通过下列要求的所有图

$$
\forall n<\omega\ \forall D\quad
r_n(D)=F(n)\quad\Longrightarrow\quad
\operatorname{Fix}(t)\cap\eta_n\in D .
$$

$m_a(F)$ 为 $T_a(F)$ 中最小的临界点，为空时先留空。所有表均为集合。

给定 $a,F$，对 $n$ 和 $S\subseteq\eta_n$ 使用收集，若有 $D$ 满足 $r_n(D)=F(n)$ 且 $S\notin D$，则至少收进一份这样的记录，保留标记。取充分大的传递集，用 proto-Berkeley 得自图 $v$，满足第二节列出的要求，并固定这些记录的集合及 $a,F$ 和全表。方法见[第 94 篇第三节](94-ordinal-tests.zh-CN.md)。令 $t=v\restriction\eta_*$，显然 $t\in Q_a$。记录中的每个 $D$ 都有 $r_n(v(D))=F(n)=r_n(D)$，故由第二节 $v(D)=D$。

递归取 $A\subseteq\eta_n$ 满足 $i\in A\iff i\notin v(A\cap i)$。在 $i<v(i)$ 处，$A$ 与 $v(A)$ 相反，故 $v(D)=D$ 迫使 $\operatorname{Fix}(t)\cap\eta_n\in D$。若有未通过的测试，令 $S$ 为这个不动点集，所收集的记录便产生矛盾。因此 $T_a(F)$ 非空，所有 $m_a(F)$ 实际有值。

## 4. 两张图与最终覆盖

现在把第二节的要求和上述全表、各候选图的不动点集运算等当作必须保留的有限组参数。所有如此取得的自图在 $\eta_*$ 上的限制组成集合，记为 $\mathcal E$。这由对序数图分离得到。可以任意增加要固定的个别参数后再取得一项。

若 $d,e\in\mathcal E$ 在 $\delta$ 以下相同，则它们在 $\eta_0$ 以下相同。否则可设 $\delta\le a<\eta_0$ 且 $k=d(a)<e(a)=L$。取给出 $e$ 的整张自图 $v$，递归令

$$
\beta_0=k,\qquad
F(n)=r_n(\{A\subseteq\eta_n:\beta_n\in v(A)\}),\qquad
\beta_{n+1}=d(F(n)).
$$

第二节表明各 $\beta_n<\eta_n$ 且 $F\in\mathcal F$。取 $t\in T_a(F)$ 达到 $m_a(F)$。则 $u=v(t)\in Q_L$，临界点为 $e(m_a(F))$。它固定每个 $\beta_n$，因为 $\operatorname{Fix}(t)\cap\eta_n$ 属于定义 $F(n)$ 的超滤。于是它既固定 $k$ 又逐项固定 $d\circ F$，必须固定

$$
m_k(d\circ F)=d(m_a(F))=e(m_a(F)).
$$

这与移动自己的临界点矛盾。

最后在 $[\delta,\eta_0)$ 反复取最小未覆盖点 $a_\xi$，覆盖该点及所有 $e(a_\xi)$，$e\in\mathcal E$。若取得 $\delta$ 项，让外层自图固定整列。其临界点 $c<\delta$ 处有 $e(a_c)=a_{e(c)}$，而后一项当时已被覆盖，矛盾。故少于 $\delta$ 步覆盖全段。每步的所有输出由 $\delta\to\delta$ 的限制唯一决定，加上步号、主动选点和初始段所需的有限标签，都能用 $\delta$ 的子集编码。得 $\mathcal P(\delta)$ 到 $\eta_0$ 的部分满射，矛盾。至此证明二择一。

## 5. 第二项还强迫什么

第一节在任一步都可预设 $B(i,b)$，只要它由固定参数和当前历史统一给定。故若第一项不成立，给定 $p$ 后可以要求商长达到任意大的值，且每个得到该值的 $v$ 都固定同一 $p$。取 $\sigma=\sup_{j<i}(b(j)+1)+1$。可在第一节增加 $M$ 含 $\sigma$ 和实际值域的要求，并在应用时预先把 $\sigma$ 与 $b$ 的计算一并加入。因此所有这些 $v$ 均满足 $\gamma<v(\sigma)$。特别地，这个固定 $\sigma$ 的像无界，但 $i$ 的像始终在 $\eta$ 以下。

这个结论并未给出第二项的矛盾。若固定乘积已可在各种超滤下实现全部大的序型，不能先把这些超滤看作集合再用替代界住，因这正是所缺的幂集。
