# 后继基数上的原子分解和 $W\times\lambda^+$ 上的测度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [10](../main/10-canonical-transfer.md)、[12](../main/12-determinacy-with-i0.md) 的条件输入、符号，以及 [04](04-small-copies.md) 的小副本定理，$P$ 代表 $K_0$ 或 $K$。记 $\kappa=\operatorname{crit}(J)$。以下 $\operatorname{NS}$ 和 club 在**模型 $P$ 内**计算，外部基数用上标 $V$ 区分。把可数完备、细、对角正规的 $[Z]^{\le\omega}$ 上的超滤子简称为 $Z$ 上的测度。

**结论。**

1. $\tau=(\lambda^+)^V=(\lambda^+)^P$ 在 $P$ 中正则。令 $E=\{\alpha<\tau:\operatorname{cf}(\alpha)=\omega\}$，$I=\operatorname{NS}_\tau\restriction E$。在 $P$ 中，$I$ 对一切长度小于 $\tau$ 的并、以及以 $W$ 为指标集的并封闭。模 $I$ 可把 $E$ 分成少于 $\kappa$ 个原子。
2. 在 $P$ 中有一个 $\tau$ 上的非主正规 $\tau$-完备超滤子，它对 $W$ 指标的交也封闭。
3. 若 $P$ 中有 $W$ 上的测度，则有 $W\times\tau$ 上的测度。对 $K$ 此前件由 10 给出。对 10 原定义的 $K_0$ 在本稿仍作条件。
4. 对 $K_0$ 的这些结论转入 12 的 $D$，第 3 项仍以 $K_0$ 中的前件为条件。

第 1、2 项不以 $W$ 上的测度为条件。第 1 项的原子分解指有一个分割除去零集后覆盖 $E$，每块正且其任一子集在该块内为零或余零。

## 1　基数和小覆盖

$\lambda$ 在 $V$ 为强极限基数，共尾度 $\omega$。令 $\tau=(\lambda^+)^P$。在 $P$ 里，$\lambda$ 的子集上的良序可由单个 $B$ 中的元素编码，用有序对和底集的标记即可。读序型给满射 $B\twoheadrightarrow\tau$。

用到的 [04](04-small-copies.md) 推论为，存在共尾多 $\delta<\lambda$，对每个外部大小小于 $\delta$ 的 $A\subseteq B$，有

$$
                  p: W_\delta\longrightarrow B,\qquad
                  p\in P,\qquad A\subseteq\operatorname{ran}(p).
                  \tag{1}
$$

这里 $W_\delta=V_\delta^W$。证明是将某个长度 $\beta<\delta$ 的 $A$ 的枚举作为附加常量放入 04 命题 1 的目标结构，要求临界点高于 $\beta$。枚举以 $X$ 中的一个对象编码，故在 $H$ 内。所得 $g[B_\gamma]$ 覆盖整个 $A$，$g\in P,\ B_\gamma\subseteq W_\delta$，补上默认值即得 (1)。后文 $\delta$ 可取不可达。

若 $\tau<(\lambda^+)^V$，则 $\operatorname{cf}^V(\tau)<\lambda$，因为 $\lambda$ 奇异而 $\tau$ 是极限序数。在外部取共尾多、小于 $\lambda$ 个 $B$ 中的良序码，其序型在 $\tau$ 共尾。用 (1) 选取一个 $p$ 覆盖全部这些码。于是在 $P$ 内有满射

$$
         q:W_\delta\times\lambda\twoheadrightarrow\tau.
$$

具体地，令 $q(x,t)$ 为 $t$ 在 $p(x)$ 所编码良序中的位置，不合要求时置零。现在每个 $t<\lambda$ 给出的序数集 $q[W_\delta\times\{t\}]$ 外部大小小于 $\lambda$，故其自然良序的序型绝对小于 $\lambda$。在 $P$ 中逐列按这个良序展开即得 $\lambda\times\lambda\twoheadrightarrow\tau$，矛盾。因此 $\tau$ 正确，正则性由外部正则性下传。这个证明无需手稿 Proposition 3.13。

## 2　在无选择模型内合并 club 见证

在 $P$ 中，任一非空集合都可由某个 $\eta\times B$ 满射。固定

$$
              q:\eta\times B\twoheadrightarrow\{\text{$\tau$ 上的 club}\}.
$$

设 $(N_i:i\in T)\in P$ 是非平稳集族，$|T|^V<\lambda$。对每个 $i$，在 $P$ 中取最小 $\xi_i<\eta$ 使某个 $q(\xi_i,b)$ 避开 $N_i$。在外部选出每项的一个成功参数 $b_i$。取 (1) 中 $\delta>|T|^V$ 和 $p$ 覆盖全部 $b_i$。现于 $P$ 内取所有

$$
       q(\xi_i,p(x))\qquad (i\in T,\ x\in W_\delta,\ q(\xi_i,p(x))\cap N_i=\varnothing)
$$

的交。此交属于 $P$ 且避开全部 $N_i$。它在 $V$ 中是 club，因为每个 club 在 $V$ 仍是 club，且这一族外部大小小于 $\lambda$。闭且无界在两个模型间绝对，故这也是 $P$ 中的 club。

对 $T=W$ 或 $T=\lambda$，在 $P$ 中用 $\lambda$ 的可数共尾列把指标穷尽为可数个上述小段。各段的并非平稳，由 DC 选可数个 club 见证再交。每个 $\alpha<\tau$ 可嵌入 $\lambda$，因此 $I$ 的两种完备性都成立。关键点是 (1) 只覆盖参数，一直没有要求 $(b_i:i\in T)\in P$。

## 3　局部的取值数界

$j=J|P$ 是外部初等自嵌入。由 10，$j|B\in P$；若 $s:B\twoheadrightarrow\tau$ 在 $P$ 中，则

$$
                    j|\tau=\{(s(b),j(s)(j(b))):b\in B\}\in P.
$$

又 $j(\tau)=\tau$。所以在 $P$ 中不能把 $E$ 分成 $\kappa$ 个平稳集。否则对分割应用 $j$，在新分割的第 $\kappa$ 块中取 $j|\tau$ 的闭包点 $\alpha$。闭包点集是 $P$ 中的 club。因 $\operatorname{cf}^P(\alpha)=\omega$，得 $j(\alpha)=\alpha$，但 $\alpha$ 在原分割所属块的指标小于 $\kappa$ 且被固定，矛盾。

固定满足 (1) 的不可达 $\delta>\kappa$。对 $P$ 中任意族 $(A_x\subseteq E:x\in W_\delta)$，按

$$
                r_\alpha=\{x\in W_\delta:\alpha\in A_x\}
$$

的值分割 $E$。这些值由首次出现的序号良序，外部数目小于 $\lambda$，故该良序的序型小于 $\lambda$。由第 2 节所有非平稳块的并为零。其余块少于 $\kappa$ 个，若有至少 $\kappa$ 个则取最先的 $\kappa$ 个并将余部并入首块，违反上段。每个 $A_x$ 模 $I$ 只由它包含的平稳块决定。由于 $\kappa$ 在 $V$ 不可达，

$$
      \big|\{[A_x]_I:x\in W_\delta\}\big|^V<\kappa.                 \tag{2}
$$

## 4　从每一族到整个商代数

固定 $P$ 内的 $u:\rho\times B\twoheadrightarrow\mathcal P(E)$。在 $P$ 内递归作 $t_\xi:B\to\mathcal P(E)$，$\xi<\kappa$。每个 $P$ 内的函数 $h:W_\delta\to B$ 的图可由 $B$ 中一个元素编码，用 $(x,y)$ 标记 $y\in h(x)$ 即可。所有函数及另一个 $b\in B$ 的对仍由 $B$ 满射覆盖。对每个这样的 $h$，取最小 $\nu<\rho$，使某个 $u(\nu,b)$ 模 $I$ 不同于

$$
            t_\zeta(h(x))\qquad(\zeta<\xi,\ x\in W_\delta) .        \tag{3}
$$

用 $(h,b)$ 的代码作输入，让 $t_\xi$ 输出全部成功的 $u(\nu,b)$，无此 $\nu$ 或该 $b$ 不成功时用 $\varnothing$ 作默认值。于是这套函数不依赖于从非空参数集中选元素。

若没有一个 $P$ 内的 $W_\delta$ 指标族模 $I$ 穷尽 $\mathcal P(E)$，则每步对每个 $h$ 都有成功的输出，因为 (3) 可改由 $W_\delta$ 编号。现在在 $V$ 递归选 $b_\xi\in B$，使 $t_\xi(b_\xi)$ 两两模 $I$ 不同。到第 $\xi$ 步，用 (1) 找 $h$ 覆盖所有已选 $b_\zeta$，再任取该步此 $h$ 的一个成功输出及其原像。最后再用 (1) 找单个 $h$ 覆盖整列 $b_\xi$。于是在 $P$ 内族 $(t_\xi(h(x)):\xi<\kappa,\ x\in W_\delta)$ 有至少 $\kappa$ 个不同的模 $I$ 类，违背 (2)。这里 $\kappa\times W_\delta$ 可编码到 $W_\delta$，使用有序对及默认值即可。

取一个穷尽族，对它作第 3 节的分割。每个平稳块 $T$ 是原子，因为任一 $A\subseteq E$ 都模 $I$ 等于某个族中成员，而后者或包含 $T$ 或与之不交。这证明第 1 项。

## 5　正规化与连续增长的集合

取一块 $T$。在 $P$ 中令 $U=\{A\subseteq\tau:T\setminus A\in I\}$。它为非主超滤子，有第 2 节的两种完备性。函数 $\tau\to\tau$ 模 $U$ 的商按逐点小于几乎处处排序为良序，因 DC 与可数完备性排除无限下降。取最小非常值类的代表 $f$。$f_*U$ 仍非主并保留两种完备性，且所有几乎处处回落的函数在它下几乎处处常值，由最小性即得。故 $\nu=f_*U$ 是正规测度。此处正规化后不要求 $\nu(E)=1$。

更一般地，若 $Z$ 在 $P$ 中有连续递增穷尽 $Z=\bigcup_{\alpha<\tau} S_\alpha$，每个非空 $S_\alpha$ 可单独由 $W$ 满射，则从一个 $W$ 上的测度按 [02 §1](02-small-boards.md) 得统一的局部测度 $U_{S_\alpha}$。设

$$
          A\in\mu\iff
          \{\alpha<\tau:A\cap [S_\alpha]^{\le\omega}\in U_{S_\alpha}\}\in\nu .
$$

细性、超滤性和可数完备性直接可见。给每个 $z\in Z$ 一个 $\mu$-大集 $A_z$，记右边对应的 $\nu$-大集为 $D_z$。对每个 $\beta<\tau$，$\bigcap_{z\in S_\beta}D_z\in\nu$，因为 $\nu$ 对 $W$ 指标的交封闭。这一步只需逐个 $\beta$ 取满射证明，交集本身由 $S_\beta$ 唯一决定。按 $\beta$ 作正规对角交，在几乎所有极限 $\alpha$ 得 $\forall z\in S_\alpha\ \alpha\in D_z$。由局部正规性得 $\mu$ 的对角正规性。令 $S_\alpha=W\times\alpha$ 即得第 3 项。

最后，12 中 $K_0,D$ 的 $\mathcal P(B)$ 相同。$B$ 可满射到 $\tau$，$B^\omega$ 和 $B\times B$ 可编码到 $B$，故 $\tau$ 上的子集、对应函数图、以 $W$ 或 $\tau$ 为指标的子集族、以及 $[W\times\tau]^{\le\omega}$ 上的子集和所需族均不增加。这里对 $D$ 中新增的可数序列的顾虑由 10 的外部可数 $B$-列编码消除，逐项选取原像仅在 $V$ 中进行。新短序列不能改变 $\tau$ 的基数性与正则性，原子分割和两个测度的性质均保留。

## 6　换成下降列的 $W$

也可取 [determinacy/09](../determinacy/09-i0-low-ranks.md) 的 $W^*=M_{t_*}$ 和相应 $B^*,K_0^*,D^*$，条件为该稿及 [同目录 13](../determinacy/13-bounded-memory.md) 的所有输入和论证。09 给 $J|W^*$ 的图在 $B^*$，13 给 $\mu_{W^*}\in K_0^*$。因此只需核对上文 (1)。

在 [04 §1](04-small-copies.md) 的反射中，把 $V_\lambda$ 换成带 09 递归谓词的结构 $(V_\lambda,\in,P_{\rm rec})$。把递归及其定义条件一同记入反例记录，检验只涉及 $X$ 中的物件和集合满足关系。候选 $\delta$ 限在满足 09 第 1 节的带谓词初等正确性、属于其 $E$ 且高于 $t_*$ 的点。源端 $V_\gamma,V_\kappa$ 也用带谓词正确性。09 第 4 节保证反射后的结构是原结构的正确截段。取分量临界点 $\delta$ 高于所需界，按 09 第 1、4 节它有上述两项性质。它在 $E$ 的序号为 $\delta$，故 $\delta\ge 2\cdot t_*$。有限次复合 $r$ 的有界限制保递归谓词，由 09 式 (1) 给 $r|B^*_{\bar\lambda}\in W^*$。这正是 04 中唯一需要对 $W$ 的逼近性质的地方。其余编码和回拉相同，得到 (1) 的星号版本。

因此在这套输入下 $K_0^*,D^*$ 都有 $W^*\times\lambda^+$ 上的测度，无需对 $K_0^*$ 再另加前件。

此结论仅处理满足所述连续穷尽条件的集合。尚未从 $\tau$ 上的测度推出 $B$ 本身有测度。
