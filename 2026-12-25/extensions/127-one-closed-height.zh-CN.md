# 127　一个变界乘积的封闭点就足够，不要求它正则

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这条反证沿用[主线第 94 篇](../main/94-ordinal-tests.zh-CN.md)的序数列检验。新处有两点。所有测试都在同一底座 $\Omega$ 上做，但比较最小临界点的权限按 $a<\Omega$ 分层。两张图低处同迹时，这迫使它们在整个 $\Omega$ 同迹。再用一个长度不到 $\delta$ 的贪心覆盖导出矛盾。这样的覆盖适用于奇异 $\Omega$，也不需要整类闭无界高度。

工作于 $T^-$，即 ZF 删去幂集，保留完整分离、替代及强收集。以下所有幂集假设单列，不用选择公理或依赖选择。

**定理。** 设 $\Omega>\delta$ 为无限极限序数，$\mathcal P(\Omega)$ 存在。有一列 $2\le\theta_i<\Omega$（$i<\Omega$），写

$$
P_i=\prod_{\xi<i}\theta_\xi\qquad(i\le\Omega).
$$

作下列两个假设。

1. 对每个 $i<\Omega$，每个 $i$ 上的超滤 $D$ 若使 $P_i/D$ 在逐点模 $D$ 的比较下良序，就有 $\operatorname{otp}(P_i/D)<\theta_i$。
2. 不存在从 $\mathcal P(\delta)$ 的子集到 $\Omega$ 的满射。

则 $\delta$ 不可能是 proto-Berkeley，亦即不可能对每个以 $\delta$ 为元素的传递集都存在临界点低于 $\delta$ 的初等自嵌入。

特别地，递归取 $\theta_i=\Theta(P_i)$ 时，第二项自动成立。这里 $\Theta(Y)$ 是最小不能由 $Y$ 的子集满射的序数。确实，$\mathcal P(\delta)$ 注入 $P_\delta$，后者连 $\theta_\delta<\Omega$ 都不能满射。

## 1　只看底座 $\Omega$ 上秩低于 $\Omega$ 的超滤

以下反设 $\delta$ 是 proto-Berkeley，故 $\delta>\omega$。集合 $\mathcal P(\Omega)$ 足以形成所有 $\Omega$ 到 $\Omega$ 的函数和全部乘积。这里用的是无限序数与自身有限笛卡尔积等势，给定良序不需要选择。对 $\Omega$ 上的单个超滤 $D$，若 $P_\Omega/D$ 良序而且序型小于 $\Omega$，记这个序型为 $r(D)$。对其余超滤不作测试。

先说明一个移动引理。令 $v$ 是一张足够大的传递集上的初等自图，固定 $\Omega$ 和整列 $\theta$，能作用于所有有关的子集、乘积及其截段。若 $E=v(D)$ 也是真正的超滤，两个序型 $r(D),r(E)$ 均有定义，则

$$
 E\ne D\quad\Longrightarrow\quad r(D)<r(E).
\tag{1}
$$

这里的序型一律在外面计算，不要求传递集本身对任意超滤的判定正确。

证法与[第 93 篇](../main/93-product-rank.zh-CN.md)相同。若 $E\ne D$，则 $S=\{i<\Omega:v(i)>i\}\in E$，因为在不动点处 $A$ 与 $v(A)$ 的成员关系相同。对 $i\in S$，

$$
 w_i=\{A\subseteq i:i\in v(A)\},\qquad
 B_i=\{v(g)(i):g\in P_i\}.
$$

前者是超滤，$P_i/w_i$ 由取值保序同构于 $B_i$，故 $\ell(i)=\operatorname{otp}(B_i)<\theta_i$。令

$$
 g_f(i)=\operatorname{otp}(B_i\cap v(f)(i))
 \qquad (f\in P_\Omega,\ i\in S).
$$

此处 $v(f)(i)=v(f\restriction i)(i)\in B_i$，所以 $g_f(i)<\ell(i)$。在 $S$ 外均填零。比较集的取像给出 $[f]_D\mapsto[g_f]_E$ 的保序单射，整个像落在 $[\ell]_E$ 以下，这就证明了 (1)。

## 2　共同底座上的分层权限

对 $\delta\le a<\Omega$ 递归定义 $Q_a$ 和 $m_a$。所有 $Q_a$ 中的图都有**同一完整定义域** $\Omega$。一个图 $t$ 属于 $Q_a$ 当且仅当

* $t:\Omega\to\Omega$ 严格递增，固定 $\delta$，最小移动点 $\operatorname{cp}(t)<\delta$。
* 对 $\delta\le k<a$ 和 $F:\omega\to\Omega$，若 $m_k(F)$ 有定义，$t(k)=k$ 且 $t\circ F=F$，就有 $t(m_k(F))=m_k(F)$。

写 $\mathrm{Fix}(t)=\{i<\Omega:t(i)=i\}$。对 $F:\omega\to\Omega$ 定义

$$
\begin{aligned}
 T_a(F)&=\{t\in Q_a:\forall D\ [r(D)\in\operatorname{ran}(F)
          \Rightarrow \mathrm{Fix}(t)\in D]\},\\
 m_a(F)&=\min\{\operatorname{cp}(t):t\in T_a(F)\}.
\end{aligned}
$$

只量化 $r(D)$ 有定义的超滤。最小值所取的集为空时先留空。$Q_a$ 只引用更早的表，因此递归合法。$T_a(F)$ 在一个集合中用分离取出，不需要所有超滤组成集合。$\Omega^\omega$ 是集合，故所有表可用替代形成。

**每个最小值都有定义。** 固定 $a,F$。对 $A\subseteq\Omega$ 和 $n<\omega$，若有某个超滤 $D$ 满足 $r(D)=F(n)$ 且 $A\notin D$，就用强收集保留至少一个这样的见证。令 $B$ 为带标签的记录集合，不要求唯一见证。

在传递集中包住前述运算实际需要的表、$\theta,\Omega,\delta,a,F,B$ 以及全部较低阶段的 $m_k$。可直接把有限多个待固定对象合并为一项 $p$，取传递的 $y\ni p$，对 $y\cup\{y,\{y,p\}\}$ 用 proto-Berkeley。唯一顶端项及其两个可区分的成员迫使嵌入固定 $p$。需要比较乘积函数时，也可把限制、比较集等运算的整张图放进元组。令所得自图为 $v$。它在 $\Omega$ 上的限制 $t$ 属于 $Q_a$，因为逐项固定序列时完整保留较低表的求值。

每项 $(A,n,D)\in B$ 被送到 $(v(A),n,v(D))\in B$，两个实际序型都是 $F(n)$，因而 (1) 给出 $v(D)=D$。这样的 $D$ 必含 $\mathrm{Fix}(t)$。否则以序数递归定义

$$
 i\in X\quad\Longleftrightarrow\quad i\notin v(X\cap i).
$$

在一切移动点上 $X$ 与 $v(X)$ 恰好相反，与 $v(D)=D$ 冲突。因此若有测试不过，用 $A=\mathrm{Fix}(t)$ 和相应的 $n$ 在 $B$ 中取得一项就会矛盾。于是 $t\in T_a(F)$。

## 3　低处同迹必在整个底座上同迹

考虑一切足够大的传递集上的初等自图 $v$，它们固定 $\delta,\Omega,\theta$ 及第 2 节的**全表**。把全体 $\mathcal P(\Omega)$ 的成员、$P_\Omega$ 的成员、所有图和相应不动点集的对应及所需运算都纳入传递集。称 $e=v\restriction\Omega$ 为许可轨迹。这个定义可用存在某个这样的传递集与自图表述，许可轨迹本身是 $\Omega^\Omega$ 中的元素，故形成集合。添上任意有限个希望 $v$ 固定的参数仍可由 proto-Berkeley 取得这样的图。

对有一张见证 $v$ 的 $e$，每个 $\beta<\Omega$ 给出

$$
 D_\beta=\{A\subseteq\Omega:\beta\in v(A)\},\qquad
 w(\beta)=r(D_\beta).
$$

$P_\Omega/D_\beta$ 由 $[f]\mapsto v(f)(\beta)$ 保序嵌入 $\theta_\beta$，故

$$
 w(\beta)\le\theta_\beta<\Omega .
$$

**这里没有使用 $\theta_\Omega$ 存在。** 也不需 $v$ 作用在 $D_\beta$ 上。

若 $d,e$ 是两张许可轨迹，且 $d\restriction\delta=e\restriction\delta$，则 $d=e$。否则交换两者，使某个 $h\ge\delta$ 满足

$$
 k=d(h)<e(h)=L<\Omega .
$$

用 $e$ 的一张见证定义上述 $w$，递归取

$$
 \beta_0=k,\qquad F(n)=w(\beta_n),\qquad
 \beta_{n+1}=d(F(n)).
$$

取 $t\in T_h(F)$ 使 $\operatorname{cp}(t)=m_h(F)$。沿 $e$ 的外层见证取 $u=v(t)$，则 $u\in Q_L$ 且

$$
 \operatorname{cp}(u)=e(m_h(F)).
$$

对每个 $n$ 都有 $\mathrm{Fix}(t)\in D_{\beta_n}$，故 $u(\beta_n)=\beta_n$。于是 $u(k)=k$ 且 $u\circ(d\circ F)=d\circ F$。由 $k<L$，$Q_L$ 的规则迫使 $u$ 固定

$$
 m_k(d\circ F)=d(m_h(F))=e(m_h(F)).
$$

第一个等号用 $d$ 的外层见证保留全表，第二个等号用 $m_h(F)<\delta$。这等于 $u$ 自己的临界点，矛盾。

## 4　贪心覆盖

对每个 $\delta\le a<\Omega$ 令

$$
 E_a=\{e(a):e\text{ 是许可轨迹}\}.
$$

第 3 节证明了 $E_a$ 是 $\delta^\delta$ 的部分函数像。这个函数由 $a$ 和全表统一决定，不必选择各轨迹的外层见证。

从序数 $\delta$ 开始的区间中反复选最小未覆盖点 $a_\xi$，选中后覆盖该点及 $E_{a_\xi}$。若成功选了 $\delta$ 步，整列严格递增。取一张外层图额外固定整列，令 $c<\delta$ 为临界点，$e$ 为许可轨迹。则

$$
 e(a_c)=a_{e(c)},\qquad c<e(c)<\delta.
$$

这使后一项在选中 $a_c$ 时已经被覆盖，矛盾。故某个 $\xi<\delta$ 时已经覆盖整个区间。

用低于 $\delta$ 的序数标记步骤，随后给出一张 $\delta\to\delta$ 轨迹，就可以取到所有这些被覆盖项。初始的 $\delta$ 段和主动选中的点另加有限标签即可。全部输入均能用 $\delta$ 的子集编码。因此 $\mathcal P(\delta)$ 部分满射到 $\Omega$，与假设 2 冲突。

## 5　第一处失败

若每个序数都有幂集，并取 $\theta_i=\Theta(P_i)$，结论是不可能有任何 $\Omega>\delta$ 满足 $\theta_i$ 在 $i<\Omega$ 都有定义并小于 $\Omega$。等价地，从 $\delta$ 起按

$$
 a_{n+1}=\max(a_n,\theta_{a_n})+1
$$

试作递归时，某个有限阶段就必须遇到尚未定义的 $\theta$。否则取这些 $a_n$ 的上确界即可，因 $P_i$ 向以后各个乘积补零给出单射，$\theta$ 非减。这里“有限阶段”说的是**变界乘积递归的迭代**，没有偷换为 $i\mapsto\Theta(\mathcal P(i))$ 的有限次迭代。

更一般地，只要取到任一 $\Omega>\delta$ 使

$$
 i<\Omega\quad\Longrightarrow\quad
 \Theta(\mathcal P(i))\text{ 存在且小于 }\Omega
$$

且 $\Omega$ 对这套标准界的逐阶段迭代也足够封闭，例如存在从 $\nu_0=\delta$ 开始、每步 $\nu_{\xi+1}=\Theta(\mathcal P(\nu_\xi))$、极限取上确界、满足 $\nu_\Omega=\Omega$ 的正常递归，就会矛盾。事实上 $\theta_i\le\nu_{i+1}$ 对 $i<\Omega$ 由归纳得到，因每个 $P_i$ 中的函数图都可编码为 $\nu_i$ 的子集。这里的正常函数固定点足够，但尚未证明单凭第一行较弱条件也一定足够。
