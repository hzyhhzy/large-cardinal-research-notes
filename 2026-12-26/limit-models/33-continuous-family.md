# 从无限子列连续补全到 Cantor 集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取 [28](28-subbase-antichain.md) 的 $\mathcal B_A$ 及 [32](32-internal-model-family.md) 的 $\mathcal C_A$，先只给无限集 $A\subseteq\omega$ 定义。以下在 $M$ 中比较前者，在 $K_0$ 中比较后者。给 $\mathcal P(Y)$ 赋逐点拓扑 $2^Y$。

**定理。** 两个族均唯一连续延拓到 $2^\omega$ 上。延拓后

$$
  \mathcal B_\varnothing=X_*,\qquad
  \mathcal C_\varnothing=\mathcal C_\infty,\qquad
  \mathcal C_A=\mathcal B_A\cap\mathcal C_\infty .                 \tag{1}
$$

每族都是 Cantor 集的同胚像，删去 $\varnothing$ 后成为按包含关系的反链。对每个有限 $F$，

$$
               \mathcal B_F\in P,\qquad
               \mathcal C_F\in\mathscr K_\infty .                 \tag{2}
$$

它们在 $G,\mathscr D_\infty$ 的可定义唯一取值运算下分别封闭，可附加任意有限个序数参数，输出限于相应底集。未证明有限非空下标仍给出初等子结构。

## 1　单个元素的判定只读有限前缀

固定 $x\in X_*$，取 $r<\omega$ 使 $x\in I_r[X]$。若无限集 $A,D$ 满足 $A\cap r=D\cap r$，则

$$
                     x\in\mathcal B_A\iff x\in\mathcal B_D .       \tag{3}
$$

取两个严格递增 $f,g:\omega\to\omega$，逐点固定 $r$，且 $f[A]=g[D]$。在 $r$ 以后的两列各对应下标之间留足空位即可。由 [迭代 05](../iterations/05-sparse-iteration.md)，$\Pi_f,\Pi_g$ 均固定 $x$，因为每个 $J_i$ 在 $i\ge r$ 时固定 $I_r[X]$ 的成员。由 28 的 (3)、(4)，

$$
                      \Pi_f(\mathcal B_A)=\mathcal B_{f[A]}.
$$

确实两端使用相同 $X_*$ 及同一实际的子列，低图的唯一原像、值域、可数交并在相应模型中绝对。对 $g,D$ 同样计算便得 (3)。

于是任意 $S\subseteq\omega$ 可按

$$
         x\in\mathcal B_S
         \iff x\in\mathcal B_{(S\cap r)\cup[r,\omega)}
                     \quad(x\in I_r[X])                            \tag{4}
$$

定义。右端由 (3) 与所选 $r$ 无关。等价地，$S$ 有某个前缀，使其全部无限延伸都给出肯定回答。后一公式只用原族和 $x,S$，故在 $M$ 中给出完整的函数。按 32 式 (3) 取交就得到 $\mathcal C_S$，亦可直接在 $K_0$ 内对原来的 $\mathcal C$ 族用同一前缀公式。这证明连续性及唯一性。若 $S=\varnothing$，则 $x\in I_r[X]$ 已给出 $x$ 在所有下标至少 $r$ 的根的值域内，故 (4) 总成立。这证明 (1)。

由有限多个开闭条件同时保持可知，若 $\bar x$ 是 $\mathcal B_S$ 成员的有限组，则所有充分长前缀的无限延伸 $A$ 均有 $\bar x\in\mathcal B_A^{<\omega}$。若 $y\in X_*$ 在 $G$ 中由该组和有限个序数唯一给出，则 [31](31-ordinal-comparisons.md) 的固定序数比较 $F_A$ 给出 $y\in\mathcal B_A$。故 $y\in\mathcal B_S$。对 $\mathscr D_\infty,\mathcal C$ 也如此。这里允许作为常量使用比较对应的底集和见证图，在目标中分别是 $X_*,\ell|\theta$ 或 $\mathcal C_\infty,h_\infty$。

## 2　有限集的所属模型

按 28 式 (5) 和连续延拓，$J_i(\mathcal B_S)=\mathcal B_{\sigma_i[S]}$，其中 $\sigma_i$ 是跳过 $i$ 的递增枚举。于是对有限 $F$，全部充分晚的 $J_i$ 固定 $\mathcal B_F$。其每个成员都在 $G$，故整个集合遗传最终稳定。由 [Schlutzenberg 第 6 节](https://arxiv.org/pdf/2006.01077#page=34) 得 $\mathcal B_F\in G$，再由 $G,P$ 对 $\mathcal P(X_*)$ 一致得第一式。

对第二式，取原始 $J$ 在 $K_0$ 的 proper 限制 $J_c$ 及其自应用移位 $J_{c,i}$。由 32 第 1 至 3 节，$\mathcal C_A$ 在 $K_0$ 中由 $A,J|W_c$ 的平坦码及底集统一给出。$J_{c,i}$ 与 $J_i$ 在这个平坦码上作用相同，且 $J_i$ 将 $K_0$ 作为定义类保持，因而

$$
             J_{c,i}(\mathcal C_A)=J_i(\mathcal C_A)
                                  =\mathcal C_{\sigma_i[A]}.
$$

最后一式也可用 (1) 和 $\mathcal C_\infty$ 的无参数相对定义。故每个有限 $F$ 给出最终稳定的 $\mathcal C_F$，其成员在 $J_c$ 的首次极限模型 $\mathscr K_\infty$ 中。再用同一遗传最终稳定结论和扩张前后低秩一致性，得到 (2)。这一步的扩张见证取自 $J_c$，无需它等于 32 由 $p$ 给出的 $h_\infty$。

## 3　反链的最后一种情形

28 式 (1) 对 $d_i,x_i$ 的判据由连续性原样延拓。第三式可写成

$$
 x_i\in\mathcal B_S\ \iff\
 S\cap(i+1)=\varnothing\ \text{或}\
 [\,i\in S,\ |S\cap i|\text{ 为正偶数}\,].
$$

$d_i\in\mathcal B_S\iff i\notin S$ 给出连续逆函数。对 $\mathcal C_S$ 使用 32 式 (6) 的 $c(d_i),c(x_i)$，该式同样连续延拓。

设非空 $A,D$ 且 $\mathcal B_A\subseteq\mathcal B_D$。由 $d_i$ 得 $D\subseteq A$。将 $A$ 写成递增枚举 $(a_i)$。若 $A$ 至少有三项，则 $a_2$ 必在 $D$ 中且下标是正偶数，只能是第 $2$ 项。这迫使前面两项相同。同理每个 $a_{2h}$ 均强迫此前两列完全一致。因此仅余 $A$ 长度为正偶数且 $D$ 删除最后一项，及 $A$ 仅两项、$D=\{a_1\}$。后一种情形亦需单独排除。

下面给出同时适用的线性检验。沿用 28 式 (3)，对任一奇数长度集 $D=\{a_0,\ldots,a_{2m}\}$ 记 $Y=y_m^D$ 的真提升，即由这些有限下标算得的根。在够长的有限层 $r$ 内以纯项表示全部低图，$E_i=E_i^r$ 代表 $v_i$，$K=J_r$ 代表 $k$。纯项的存在由 28 式 (6) 及再向上搬运给出。记 $n_i=n_{E_i}$。按 [主稿 32](../main/32-linear-support.md) 的线性代数，

$$
       n_Y=n_{a_0}+\sum_{1\le h\le m}
                         (n_{a_{2h-1}}-n_{a_{2h}}).               \tag{5}
$$

确实若新加的两项为 $b,c$，有 $E_c\cdot Y'=Y\cdot E_b$。归纳式给出 $n_Y(P_{E_b})=0$，而 $Y$ 在较早下标生成，故 $n_b(P_Y)=-1$。后一式可从 $E_b\cdot Y=K\cdot Y$ 及主稿 32 式 (9) 读出。主稿 32 式 (6)、(9)、(10) 给

$$
              n_{Y\cdot E_b}=(n_Y+n_b)/2,\qquad
              n_{Y'}=n_{Y\cdot E_b}L_{E_c}=n_Y+n_b-n_c.
$$

这里第一式在 $P_Y$ 和 $L_Y[V]$ 上分别检验即可。这证明 (5)。

若 $Z$ 为只使用前 $r_0$ 项的纯项低图，$D\subseteq r_0$，则

$$
             1+n_Y(P_Z)\ne0\quad\Longrightarrow\quad
                                  Z\notin\mathcal B_D .           \tag{6}
$$

记号上将低图和相应纯项写成同一字母。把 $D$ 加上 $[r_0,\omega)$ 延长。对所有之后的奇数长度前缀，(5) 新加项在 $P_Z$ 上抵消，因为 $n_i(P_Z)=-1$ 对 $i\ge r_0$ 成立。把已有各项移到更高有限层也保持这个检验值，因同步施 $J_s\cdot{}$ 时 $P$ 变为 $-P_{J_s}+L_{J_s}P$，相应的 $n$ 在 $P_{J_s}$ 上为零，在 $L_{J_s}v$ 上取原来的 $n(v)$。由主稿 32 式 (9) 可见相应根在 $Z$ 上均与 $k$ 不等，使用 [Laver 自由性](https://arxiv.org/pdf/math/9204204#page=1)。由 28 式 (4) 和本稿 (4) 得 (6)。

先令 $A=D\cup\{b\}$，其中 $b>\max D$，写 $a=v_b$。有

$$
     \operatorname{ran}((Y\cdot a)|X_*)\subseteq\mathcal B_A .     \tag{7}
$$

给定值域内的 $x$，取 $c>b$ 充分大使 $x\in I_c[X]$。令 $w=v_c$，并把 $A$ 用 $[c,\omega)$ 延长。因 $a\cdot Y=k\cdot Y$，

$$
 (Y\cdot a)\cdot k
   =Y\cdot(a\cdot Y)= (k\cdot k)\cdot k,\qquad
 (Y\cdot a)\cdot(Y\cdot a)=k\cdot k .
$$

故 $k|W$ 属于 $Y\cdot a$ 的值域，由 [迭代 17 §1](../iterations/17-ordinal-root-test.md) 的等化子得到。因此 $k(x)$ 亦属该值域。又 $w(x)=k(x)$，$w\cdot Y'=Y\cdot a$，由 $w$ 的初等性，$x$ 属于 $Y'$ 的值域。延长后的其余下标皆大于 $c$，故 (7) 由 28 式 (4) 成立。

取 $Z=(Y\cdot a)\cdot Y$ 的低图，按 (7) 有 $Z\in\mathcal B_A$。但

$$
             n_Y(P_{Y\cdot a})=-1,\qquad
             L_{Y\cdot a}P_Y=2P_Y,\qquad 1+n_Y(P_Z)=4 .
$$

故 (6) 排除 $Z\in\mathcal B_D$。

最后若 $A=\{i,b\},\ i<b,\ D=\{b\}$，仍用 (7)，取 $Y=v_i,\ a=v_b$ 及同一个 $Z$。由 $n_b(P_Y)=-1,\ n_b L_Y=2n_b$ 得 $n_b(P_{Y\cdot a})=3$，故

$$
                      1+n_b(P_Z)=1-3-2=-4 .
$$

此时 (6) 对单点 $D$ 再次适用。两种情形均矛盾。由 $c(Z)$ 将区分元素移至 $\mathcal C$ 即证全部反链结论。
