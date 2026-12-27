# 126　只对每个序数取两次幂集已经排除 proto-Berkeley

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

在以下理论中工作：

$$
\mathrm{ZF}\setminus\{\text{幂集}\}
+\text{完整收集}
+\forall\alpha\in\mathrm{Ord}\quad \mathcal P(\mathcal P(\alpha))\text{ 是集合}.
\tag{T2}
$$

保留替代、分离，不用选择。最后一条理解为先有 $\mathcal P(\alpha)$，再有它的幂集。无须另加“$L$ 内有幂集”。

**定理。** 在 (T2) 中，不存在序数 $\delta$ 使每个以 $\delta$ 为元素的传递集都有临界点小于 $\delta$ 的初等自嵌入。

沿用[完整 ZF 反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)的双图回测思路。替换两处技术：

* 用主线提出的变界函数乘积给超滤定序数，避免局部良基关系的秩。
* 全部较低位置的最小临界点都预先写成一个谓词。上层图不需含下层所有自图。需要向上搬运实际自图时，在外面用一次收集即可。全程不需要第三次幂集，也没有假设 $V_\omega$ 以上任一指定秩段存在。

## 1　何种对象可形成集合

序数、序数的有限不交并和积都有给定良序。任意可良序集合 $B$ 可通过给定良序的序型搬运而取得 $\mathcal P(B),\mathcal P^2(B)$。特别地，所有 $a\to b$ 函数形成集合，$a,b$ 为序数。这里和下文 $\mathcal P^2=\mathcal P\circ\mathcal P$。

下列两点尤其重要。

1. 集合 $\mathcal P(a)$ 上的所有二元关系组成集合。将一对 $a$ 的子集编码成带两个标签的一份子集，再取一次幂集即可。于是任何可注入某个 $\mathcal P(a)$ 的集合上，所有预良序的长度都有共同严格上界。由替代对预良序取其商良序的长度，不必选择各商类的代表。
2. 所有长度 $\omega$ 的 $\mathcal P^2(a)$ 成员列组成集合。对一列 $(D_n)$，用带标签的域 $\omega\sqcup a$，把它编码成

   $$
   \{\{(0,n)\}\cup(\{1\}\times A):n<\omega,\ A\in D_n\}\in\mathcal P^2(\omega\sqcup a).
   $$

   反向解码也由分离和替代实现。整列没有出现的某个标号对应空集。

一切集合的有限积、有限元组表、传递闭包及集合结构的满足关系仍能形成。下文的初等性都指一阶集合结构的满足关系，既不涉及真类真值，也不把全体结构自图预设成集合。

## 2　函数乘积及其序数统计量

用序数递归定义正序数 $\theta_i$。给定 $\theta_j$ 对 $j<i$，令

$$
B_i=\prod_{j<i}\theta_j .
$$

这是可良序域到某个序数的函数集合的子集，故可注入某个序数的幂集。令 $\theta_i$ 为 $B_i$ 上全部预良序的长度加一后的上确界。第一节保证有这个序数，且每个预良序长度严格低于它。特别地 $B_0$ 含唯一的空函数，各 $B_i$ 都含全零函数。

若 $D$ 是 $i$ 上的超滤，且 $B_i$ 按模 $D$ 的比较是预良序，记

$$
r_i(D)=\operatorname{otp}(B_i/D).
$$

只在商确实良序时才使用这个记号，总有 $r_i(D)<\theta_i$。对于无效输入可不记值，不用从可数完备性推出任何良基性。

称极限序数 $a>\omega$ 合格，若对所有 $i<a$ 都有 $\theta_i<a$。合格序数无界。事实上从任意序数以上开始，反复增大到超过前一位置及此前的所有 $\theta_i$，取 $\omega$ 步上确界即可。严格增加的合格序数列在极限处取并仍然合格。

取任一合格 $a$，记 $M_a$ 为下一节规定的结构。这里先列出要用的性质。它的底集传递，含有 $a$、$\langle\theta_i:i<a\rangle$、所有 $k\le a$ 的子集、这些 $k$ 上的所有超滤、每个 $B_k$ 的全部成员及每个 $\omega$ 长的超滤列。结构以常元标记 $a$ 和上述 $\theta$ 表。另有一个三元谓词，对 $k<a$ 准确记录

$$
R_a(k,D,\zeta)\quad\Longleftrightarrow\quad
D\text{ 是 }k\text{ 上的超滤且 } r_k(D)=\zeta .
$$

由于 $\zeta<\theta_k<a$，所记的每个序数都在底集内。

**移动引理。** 若 $u:M_a\to M_a$ 初等，$k<a$，$u(k)=k$，且 $r_k(D)$ 有定义，则

$$
u(D)\ne D \quad\Longrightarrow\quad r_k(D)<u(r_k(D)).
\tag{2}
$$

证。由谓词 $R_a$，$E=u(D)$ 是超滤且 $r_k(E)=u(r_k(D))$。若 $u$ 在 $k$ 内的不动点集属于 $E$，则任意 $A\subseteq k$ 与 $u(A)$ 在此集上一致，故 $A\in D$ 当且仅当 $A\in E$，得到 $D=E$。因此当 $u(D)\ne D$ 时，

$$
S=\{i<k:i<u(i)\}\in E .
$$

对 $i\in S$，取 $w_i=\{A\subseteq i:i\in u(A)\}$。它是超滤。将 $[f]_{w_i}$ 送到 $u(f)(i)$，把 $B_i/w_i$ 保序嵌入 $\theta_i$，因为 $u$ 固定整个 $\theta$ 表，且 $i<u(i)$。所以 $r_i(w_i)$ 有定义。对 $A\subseteq k$ 有

$$
A\in D \quad\Longleftrightarrow\quad
\{i\in S:A\cap i\in w_i\}\in E .
$$

这是因为在 $S$ 上 $i\in u(A\cap i)$ 等价于 $i\in u(A)$。上述比较中使用的关于序数函数、取值、布尔运算和截段的断言均可用有界量词写出，底集传递并含相应对象。

对每个 $f\in B_k$，定义

$$
g_f(i)=\operatorname{pos}_{B_i/w_i}([f\restriction i]_{w_i}),
\qquad b(i)=r_i(w_i)\qquad(i\in S).
$$

在 $S$ 外两者填零。则 $g_f,b\in B_k$。由求和等价式，$[f]_D\mapsto[g_f]_E$ 是保序嵌入，并且每个像都严格低于 $[b]_E$，因为在 $S$ 上

$$
g_f(i)<b(i)<\theta_i .
$$

故 $r_k(D)<r_k(E)$，证毕。

## 3　在外部递归记录较低层的最小值

对合格 $a$，取结构 $M_a$ 的底集为下列集合的传递闭包，其中将列举的各项自身也纳入：

* $a$、$\langle\theta_i:i<a\rangle$。
* 对 $k\le a$，纳入 $\mathcal P(k),\mathcal P^2(k), B_k$ 和 $\left(\mathcal P^2(k)\right)^\omega$。

这些集合由第一、二节和替代给出。结构有成员关系、两个指定常元、$R_a$ 和下面的四元谓词 $C_a$。对每个较低的合格 $k<a$，$C_a(k,\tau,\vec D,c)$ 记录以下真假：

$$
c=\min\bigl\{\operatorname{crit}(t):
  t:M_k\to M_k\text{ 初等},\
  t(\tau)=\tau,\ \operatorname{crit}(t)<\tau,\
  \forall n<\omega\ \mathrm{Fix}_k(t)\in D_n\bigr\}.
\tag{3}
$$

这里 $\tau<k$，$\vec D$ 是 $k$ 上超滤的 $\omega$ 长列，$\mathrm{Fix}_k(t)=\{i<k:t(i)=i\}$。只在集合非空时记最小值，不合格输入一律为假。右边求最小值的集合由 $\tau$ 上的分离形成，分离公式只量化单张 $t$ 的存在，不形成自图全集。

记 $C_a$ 完成以后，用 (3) 在 $k=a$ 处定义外部关系 $m_a(\tau,\vec D,c)$。它只作为更高层的 $C$ 数据。**$M_a$ 不带 $m_a$ 作谓词**。故这是普通沿序数递归，没有要求一个结构自行计算所有自身初等图的最小临界点。每层的 $C_a$ 和 $m_a$ 都是对某个固定有限积作分离。用有限参数的通常超限递归和替代即可作到任意给定高度。

## 4　可以同时获得两张图

对合格的 $a<b$，且 $\delta<a$，称 $j$ 合用，若：

1. $j:M_a\to M_b$ 初等，$j(\delta)=\delta$。
2. 如果 $r_a(D)$ 有定义，则 $r_b(j(D))$ 有定义。若 $\vec D$ 是 $a$ 上超滤的 $\omega$ 长列，$j(\vec D)$ 是 $b$ 上的同类序列，各项为 $j(D_n)$。对所有真记录 $m_a(\delta,\vec D,c)$，有 $m_b(\delta,j(\vec D),j(c))$。
3. 对每个这样的真记录，还存在一张实现 (3) 的 $t:M_a\to M_a$ 和一张实现对应上层记录的 $u:M_b\to M_b$，满足

   $$
   j(\mathrm{Fix}_a(t))=\mathrm{Fix}_b(u).
   \tag{4}
   $$

   特别地 $\operatorname{crit}(u)=j(c)$。

反设有题中的 $\delta$。断言存在一个合格的 $h>\delta$，有合用图把它送到任意高的合格序数。若不然，令 $H_0$ 为首个大于 $\delta$ 的合格序数。递归取 $H_{\alpha+1}$ 为大于 $H_\alpha$、并且严格超过 $H_\alpha$ 的全部合用目标的首个合格序数。在极限处取上确界。可作到长度 $\delta+1$。每步所用条件是一个固定的一阶公式，故不要求同时选取任何图。

对表中各个 $a=H_\alpha$，以及所有真记录 $m_a(\delta,\vec D,c)$，用一次完整收集，得到一族实际见证 $t$，每个记录至少有一份。所收集的输入是集合，因为低层超滤列是集合。按有效性分离，可保留带输入标记的见证关系 $B$，并不需要把它变成函数。

在传递集中放入 $\delta$、整张 $H$ 和 $B$，以及沿 $H$ 列举的下列记录：

* 结构 $M_a$、其底集及全部关系。
* $r_a$ 的定义域、$a$ 上的超滤列全集、外部最小值关系 $m_a$。

可取上述元组单点集的传递闭包 $y$，再用 $y\cup\{y,\{y,p\}\}$ 的顶端标记固定元组 $p\in y$。由 proto-Berkeley 得到一张固定元组的自图 $v$，其临界点为 $c_0<\delta$。置 $a=H_{c_0}$、$b=H_{v(c_0)}$。于是 $b\ge H_{c_0+1}$。

$v$ 在 $M_a$ 底集上的限制即为合用图。第一条由对各结构的相对化得到。第二条来自每项记录被送到同样的下一处记录。第三条只须对一份被收集的见证 $t$ 取 $u=v(t)$。因为 $v$ 固定带标记关系 $B$，$u$ 满足要求，且 (4) 由 $\mathrm{Fix}_a(t)$ 对图和序数的有界定义直接给出。这里无需大传递集自行正确判定所有外部自图。于是与 $H_{c_0+1}$ 的选法矛盾。

取所得 $h$。所有合用图的 $\delta$ 上限制落在函数集 $\delta^\delta$ 中。若每种限制只支持有界的目标，取该限制的最小严格上界，对函数集使用替代即可给全体目标一个上界。故有两张合用图

$$
d:M_h\to M_k,\qquad e:M_h\to M_L,
\qquad \delta<h<k<L,\qquad d\restriction\delta=e\restriction\delta .
\tag{5}
$$

## 5　只用两张图搬运可数测试

对 $\beta<L$ 作

$$
D_\beta=\{A\subseteq h:\beta\in e(A)\}.
$$

这是 $h$ 上的超滤。由 $\theta$ 表和函数计算，$[f]_{D_\beta}\mapsto e(f)(\beta)$ 把 $B_h/D_\beta$ 保序嵌入 $\theta_\beta$。故 $r_h(D_\beta)$ 有定义，沿 $d$ 也有 $r_k(d(D_\beta))$。令

$$
\beta_0=k,\qquad
\beta_{n+1}=r_k(d(D_{\beta_n})).
$$

各项均小于 $L$，因为 $r_k(d(D_{\beta_n}))<\theta_k<L$。令 $\vec D=\langle D_{\beta_n}:n<\omega\rangle$。

现在对 $M_h$、$\delta$ 和 $\vec D$ 再用一次顶端标记和 proto-Berkeley。得到的自图在 $M_h$ 上的限制 $t$ 固定 $\delta$，临界点低于 $\delta$。对列中的每个 $D$，自图固定 $D$。递归取 $A\subseteq h$ 使

$$
i\in A\quad\Longleftrightarrow\quad i\notin t(A\cap i).
$$

在 $t(i)>i$ 的地方，这与 $i\in t(A)$ 相反。若移动点集属于 $D$，则 $A$ 与 $t(A)$ 在 $D$ 下真值相反，矛盾。因此 $\mathrm{Fix}_h(t)\in D$。这证明 (3) 非空，记其最小临界点为 $c$。

沿 $e$ 取合用条件第三条给出的两张实现图 $t,u$，可与上一段最初取得的 $t$ 不同。由 (4) 有 $u(\beta_n)=\beta_n$ 对所有 $n$ 成立。尤其 $u(k)=k$。对于 $k$ 上的各 $d(D_{\beta_n})$，由于 $u$ 固定其秩 $\beta_{n+1}$，移动引理和 $M_L$ 的 $R_L$ 谓词给出

$$
u(d(D_{\beta_n}))=d(D_{\beta_n}).
$$

故 $u$ 固定 $d(\vec D)$。注意 $M_L$ 的底集含 $k$ 上的完整超滤列，包含这一个特定序列。

由合用条件第二条及 $M_L$ 的 $C_L$ 谓词，

$$
C_L(k,\delta,d(\vec D),d(c))
$$

成立。前三个参数都被 $u$ 固定，第四个参数唯一，所以 $u(d(c))=d(c)$。但 $u$ 的临界点为 $e(c)=d(c)$，矛盾。

## 6　资源核查

整个证明只对序数取两次幂集，不要求 $\mathcal P(\mathcal P(\mathcal P(\alpha)))$ 是集合。确实：

* 超滤、超滤列、序数函数、预良序长度所需的编码都在第一节给出。
* 结构的底集通过现有集合与各编号对应的集合列形成。所有额外谓词只是底集有限积的子集，逐个由分离得到。
* 第 3 节每一层只以单个集合变量量化一张图。第 4 节只需给已形成集合的输入收集部分见证，图的全集从未被用作对象。
* 各图不用自身承认的更高层图全集建立正确性。有限表的命名和公式相对化都直接在包住表的那张外层图上进行。

目前还没有证明仅当所有序数有一次幂集时上述反证仍然成立。
