# 有限复合的值域整除及两组生成元的最小公倍元

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在原始 $J$ 的有限项中，应用写作 $\cdot$，乘法一律是普通复合，允许空积 $\mathrm{id}$。在 $V_\lambda$ 上比较有限项时使用 [主 32 §1](../main/32-linear-support.md)、[迭代 29 §1](../iterations/29-braid-criterion.md) 的相等判据，真提升取在 $H=L_\Theta(X)$ 上的图。记

$$
                Z\preceq W\iff W=Z\circ T\text{ 对某个有限项 }T.
$$

因此“公右倍元”指有每个给定项作左因子的普通复合。下文的最小性按这个整除关系。

## 1　只查 $\lambda$ 上的值域就够

**定理。** 对任意两个有限项 $Z,W$，

$$
                Z\preceq W\iff W[\lambda]\subseteq Z[\lambda].
                                                                    \tag{1}
$$

右边也可把 $\lambda$ 改成 $\Theta,V_\lambda,X,H$ 中任何一个。事实上这些域均被保持，且序数原像仍是序数。若值域相同则两个项相等。

先设 $Z$ 为纯应用项。由右边和
$(Z\cdot Z)\circ Z=Z\circ Z$，有
$Z\circ W=(Z\cdot Z)\circ W$ 在 $\lambda$ 上成立。这是等长的两个有限复合，由主 32 §1 得它们在 $V_\lambda$ 上相同。对 $J$ 作应用，得

$$
          Z\cdot(W\cdot J)=(Z\cdot Z)\cdot(W\cdot J).
$$

将普通复合的应用展开后 $W\cdot J$ 是纯项。由 [Laver 的自由性](https://arxiv.org/pdf/math/9204204#page=1) 及 [Dehornoy，Strange Questions About Braids，命题 1.2](https://dehornoy.lmno.cnrs.fr/Papers/Dgb.pdf#page=3)，存在纯项 $a$ 使 $W\cdot J=Z\cdot a$。

沿右侧路径分解 $a=T\cdot J$，若 $a=J$ 可取空积。于是

$$
                         W\cdot J=(Z\circ T)\cdot J .
$$

由 iterate 29 式 (1)，$W=Z\circ T$。空积 $W$ 时右边假设直接违背 $Z$ 漏掉自身临界点。对普通复合 $Z=Z_0\circ\cdots\circ Z_{p-1}$，先取纯因子 $Z_0$ 左除，再由单射性对余下各项归纳，得 (1)。反向显然。最后若相互整除，则由长度加法得到两个商都是空积。

特别，给定任意有限项作除数，逐次用 $Z_0\circ W=(Z_0\cdot Z_0)\circ W$ 的有限项判定即可检查是否有商。检验肯定时，按项长和字数依次枚举候选并验算，可取到实际的唯一商。

## 2　两组生成元

固定 $r\ge1$，置

$$
      E_i^r=(J_{r-1}\circ\cdots\circ J_{i+1})\cdot J_i
                 \quad(0\le i<r),
$$

空前缀时 $E_{r-1}^r=J_{r-1}$。对 $S,T\subseteq [0,r)$ 令 $J_S^\downarrow$ 是按降序的 $J_i$ 普通复合，$C_T^r$ 是按升序的 $E_j^r$ 普通复合，均以最先列出的因子为最外层。设

$$
        e=\min((S\cap T)\cup\{r\}),\qquad
                S'=S\cup[e,r),\qquad T'=T\cap[0,e).
$$

**定理。** 对 $\Omega=\Theta$ 或 $X$，有

$$
        \bigcap_{i\in S}J_i[\Omega]\ \cap\
        \bigcap_{j\in T}E_j^r[\Omega]
                 = (C_{T'}^r\circ J_{S'}^\downarrow)[\Omega] .     \tag{2}
$$

亦可取 $\Omega=\lambda,V_\lambda$，只须限制前两式。因此 $C_{T'}^r\circ J_{S'}^\downarrow$ 就是所给两组项的最小公右倍元。特别，

$$
 \begin{aligned}
       J_i[\Omega]\cap E_i^r[\Omega]&=J_i^{\circ(r-i)}[\Omega],\\
       J_i[\Omega]\cap E_j^r[\Omega]&=(E_j^r\circ J_i)[\Omega]
                                                   \quad(i\ne j).
 \end{aligned}                                                     \tag{3}
$$

例如 $J$ 与 $J_{r-1}\cdot(\cdots\cdot(J_1\cdot J))$ 的最小公右倍元为 $J^{\circ r}$。这给出了两个长度一的项，其最小公右倍元的长度可任意大。

为证 (2)，把 $\Omega$ 中的 $\eta$ 送到 $u=I_r(\eta)$，以下 $F,B$ 取 [60](60-paired-supports.md) 的两种支撑。对 $0\le i<r$，

$$
       \eta\in J_i[\Omega]\iff i\notin F(u),\qquad
       \eta\in E_i^r[\Omega]\iff i\notin B(u).                    \tag{4}
$$

首式用 $J_i I_r=I_{r+1}J_i$ 和 $J_{i+1}I_r=I_{r+1}J_{i+1}$，后一等式在 $i+1=r$ 时两边均为 $I_r$。这些式子可用 [主 26 §3](../main/26-independent-roots.md) 的 $h_i$ 搬运内部极限构造，见 [26 式 (3)](26-different-grounds.md)。再用 60 §2 的等化子即可。

次式用 $I_r E_i^r=v_i I_r$，由 [主 32 §2](../main/32-linear-support.md) 的混合极限得到。若 $u=v_i(w)$，则 $J_r(u)=u$，且 $J_r$ 与 $v_i$ 交换，故 $J_r(w)=w$。由 [59 式 (1)](59-commuting-quotients.md)，$w$ 也在 $I_r$ 值域，得所需反向。相同论证和 [主 30 §1](../main/30-ordinal-support.md) 的有限值域交给出

$$
                         \bigcap_{j\in T}E_j^r[\Omega]
                                        =C_T^r[\Omega].
$$

另一方面 $\bigcap_{i\in S}J_i[\Omega]=J_S^\downarrow[\Omega]$，用 60 的有限删除法。这里不必要求所有输入都最终不动。每次在降序中移去一个空位，利用 $J_jJ_i=J_iJ_{j-1}$（$j>i$）及 $J_iJ_a=J_{a+1}J_i$（$i\le a$）即能保持所需的较小空位。具体地，若 $\eta=J_j z$，对 $a<j$，有 $J_a\eta=J_{j+1}J_a z$ 和 $J_{a+1}\eta=J_{j+1}J_{a+1}z$，所以两者相等当且仅当 $J_a z=J_{a+1}z$。

若 $S\cap T\ne\varnothing$，则共同值 $u$ 的两种支撑都不含 $e$。由 60 式 (1)，全部 $[e,r)$ 都不在两种支撑内。因此同时要求 $S,T$ 的检验，可等价改成 $S',T'$ 的检验。反向因为所有 $i\in[e,r)$ 都不在 $F(u)$，由 60 的末位条件和 $r(u)\le r$，必有 $r(u)\le e$，于是它们也都不在 $B(u)$。

现已 $S'\cap T'=\varnothing$。写 $\eta=C_{T'}^r(\zeta)$，则 $I_r(\eta)=g_{T'}(I_r(\zeta))$。对任意 $i\in S'$，有 $\sigma_i[T']=\sigma_{i+1}[T']$。故由主 26 的搬运，施 $J_i$ 与 $J_{i+1}$ 后左乘的因子相同且单射。于是 $i\notin F(I_r(\eta))$ 等价于 $i\notin F(I_r(\zeta))$。由 (4) 即得 (2)。因 (1)，任何有限项若同时有原先各项为左因子，必有等式右侧的项为左因子。最小性得证。

## 3　同一下标在不同高度的交

对 $i<s\le r$，有

$$
         E_i^s[\Omega]\cap E_i^r[\Omega]
                       =(E_i^s)^{\circ(r-s+1)}[\Omega].           \tag{5}
$$

先令 $t=r-s+i+1$。在 (3) 第一式中把高度换成 $t$。用 $J_{i+1,s}=J_{s-1}\circ\cdots\circ J_{i+1}$ 的混合映射对整个等式取像。$J_i$ 送到 $E_i^s$，而

$$
             J_{i+1,s}\cdot E_i^t
               =(J_{i+1}^{\circ(s-i-1)}\circ
                 J_{i+1}^{\circ(t-i-1)})\cdot J_i=E_i^r .
$$

其中连续升高的后继步复合等于首步的相同次数普通幂。目标仍包含 $M$，等式用的是相同的域及实际的集合图，故得到 (5)。后继步数为零时就是 (3)。

对同一下标的任意有限组 $E_i^{s_\ell}$，只看最小高度 $s$ 和最大高度 $r$ 即可。因为右侧较长幂的值域包含关系自动满足所有中间高度的要求。用 (1) 也就得到相应的最小公右倍元。

另取 $i<s\le r,\ j<r$，若 $j<i$ 或 $j\ge s$，则

$$
          E_i^s[\Omega]\cap E_j^r[\Omega]
                         =(E_j^r\circ E_i^s)[\Omega].             \tag{6}
$$

取 $t=r-s+i+1$，仍用 $J_{i+1,s}$ 搬运 (3) 的第二式。它把 $J_i$ 送到 $E_i^s$，把 $E_{j'}^t$ 送到 $E_j^r$，其中 $j'=j$（若 $j<i$）或 $j'=j-s+i+1$（若 $j\ge s$）。这个重编号可逐项用定义验证。删除位置 $l<t$ 而不删 $j'$ 时，$J_l\cdot E_{j'}^t=E_{\sigma_l(j')}^{t+1}$，直接用 $J_l\cdot J_b=J_{b+1}$ 对 $l\le b$，以及 $J_l\circ J_b=J_{b+1}\circ J_l$ 把 $l>b$ 时需处理的因子按定义插入。

尚未由上述公式覆盖的是 $i<j<s<r$ 的交错排列，也未声称任意两个有限项都存在此种最小公右倍元。
