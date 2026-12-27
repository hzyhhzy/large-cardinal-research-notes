# 有限值域的生成与任意平方根的交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

结合 [17](17-ordinal-root-test.md)、[20](20-rk-root-correspondence.md)、[26](26-common-application.md) 和上一级 [28](../main/28-finite-support.md) 至 [30](../main/30-ordinal-support.md)。

**定理。** 对 $N$ 中任意 $k$ 的真根 $w$，以及任意 $A,B\subseteq\omega$，

$$
     w\in D_A\cap D_B \quad\Longleftrightarrow\quad
                       w\in D_{A\cap B}.
     \tag{1}
$$

在有限支持模型中也有相同结论。每一张根有唯一最小的有限支撑。该定理对根没有有限代数项的要求。本文未证明任意集合的模型交公式。

## 1. 逐项生成值域

令 $r<\omega$，$b_i=b_{r,i}$，$i\le r$，$a_i=b_i|Y$，$Y=V_{\lambda_*}^P$。对 $T\subseteq r$ 令 $d_T$ 为各 $b_i$ 的降序普通复合。$g_T$ 沿用各 $v_i$ 的升序普通复合。两种空复合均为恒等。用 $T_{>i},T_{<i}$ 表示相应的截段。以下域取 $H_*=L_\Theta(X_*)^P$，$R_*(u)=u[H_*]$。

由 20 §1，对 $i<r$ 有

$$
      v_i=d_{r_{>i}}\cdot b_i,\qquad
      x_i=d_{r_{>i}}(a_i),\qquad
      g_r=d_r .
$$

这里 $r$ 兼作 $\{0,\ldots,r-1\}$。对 $U\subseteq r$，令 $D=r\setminus U$。于是

$$
        g_r=g_U\circ d_D .
        \tag{2}
$$

从 $d_r$ 开始，按升序把所选下标 $i\in U$ 的因子移到前面。到达 $i$ 时比它大的因子仍全在原来的次序中。把 $d_{r_{>i}}\circ b_i$ 改写成 $v_i\circ d_{r_{>i}}$ 即得 (2)。对 $i\in D$，同样的计算给出

$$
    g_U\big(d_{D_{>i}}(a_i)\big)=g_{U_{<i}}(x_i)=:y_i^U.
    \tag{3}
$$

**生成公式。** $R_*(g_U)$ 由 $R_*(g_r)$ 以及有限个低参数 $y_i^U$，$i\in D$，通过求值生成。

事实上每个 $b_i$ 在 $P$ 上是以 $a_i$ 为种子的适当超幂，$H_*$ 中任一 $z$ 都有

$$
                    z=b_i(f)(a_i)
$$

且可取 $f\in H_*$。为此先取 $z\in L_{b_i(\gamma)}(X_*)^P$，沿 Łoś 改代表使它在各点都取值于 $L_\gamma(X_*)^P$，再用该层的 $X_*$ 满射把函数图编码为 $X_*$ 的子集。所有这些代码都在 $H_*$ 中。依次拆开 $d_D$ 的最后一步超幂，就得到 $H_*$ 由 $d_D[H_*]$ 和 $d_{D_{>i}}(a_i)$ 通过有限次求值生成。施 $g_U$ 后用 (2)、(3) 得公式。反向每个给出的参数和每次合法求值都在 $R_*(g_U)$ 内。

## 2. 两个值域共同生成的部分

令 $F,L\subseteq r$，$U=F\cap L$。那么 $R_*(g_U)$ 是包含

$$
                        R_*(g_F)\cup R_*(g_L)
                        \tag{4}
$$

的最小初等子结构。实际上只需对求值、初等可定义的运算和已有唯一解的方程取闭包。

两侧的包含使用 [30 §1](../main/30-ordinal-support.md) 的同一计算。因 17 §1 的等化子对任意元素都成立，故

$$
               R_*(g_F)=\bigcap_{i\in F}R_*(v_i).
$$

前节给出的 $R_*(g_r)$ 已包含在 (4) 的每一侧。为得到全部 $y_i^U$，按 $i\in r\setminus U$ 递增归纳。选取不含 $i$ 的一侧，设为 $F$。由 $x_i\in R_*(v_j)$ 对每个 $j>i$ 成立，有

$$
                   g_{F_{<i}}(x_i)\in R_*(g_F).
$$

又令 $E=F_{<i}\setminus U$，则

$$
 g_{F_{<i}}=
       \left(\mathop{\bigcirc}_{j\in E\text{ 递增}}
                  (g_{U_{<j}}\cdot v_j)\right)
        \circ g_{U_{<i}} .
        \tag{5}
$$

这是把普通复合中属于 $U$ 的各个因子推到右端，使用 $a\circ b=(a\cdot b)\circ a$。括号中各项的低图恰为前面已经得到的 $y_j^U$。对 $X_*$ 上的值，仅需用低图的自然延拓即可求值。故从 $g_{F_{<i}}(x_i)$ 依次取这些单射的唯一原像，就得到 $g_{U_{<i}}(x_i)=y_i^U$。归纳完成。由第 1 节的生成公式即得结论。

为免误会，(5) 中整张 $H_*$ 上的提升图无需属于 $H_*$。只以低图作为求唯一原像的参数。自然延拓的检验用 $Y$ 及 $X_*$，它们在所比较的全部值域中。

## 3. 应用到模型交

若 $w\in O_F\cap O_L$ 是 $k$ 的根，则 26 §3 给出

$$
                 R_*(g_F)\cup R_*(g_L)\subseteq
                       \operatorname{Eq}(w,k)=R_*(w).
$$

这里 $R_*(w)$ 是初等子结构。由第 2 节，$R_*(g_{F\cap L})\subseteq R_*(w)$。现在仅需将序数部分用于 17 §3，即得 $w\in O_{F\cap L}$。也可以在第 2 节中直接用等化子对明确的唯一取值运算闭合。

对任意 $A,B\subseteq\omega$，取 $r$ 使 $w$ 的低图在 $I_r[X]$ 中。若 $w\in D_A\cap D_B$，则 17 §4 给出

$$
      w\in O_{A\cap r}\cap O_{B\cap r}
          \quad\Longrightarrow\quad w\in O_{A\cap B\cap r}.
$$

这就证明 (1)。每张根均在某个有限支撑内，取其中使根出现的最小基数的支撑，由交公式便知它包含在每个其它支撑中。所以任意多次交的根也满足同一公式。

## 4. 变体

对任何给定 $b<\omega$ 的 $z\cdot z=k_b$ 且 $z\cdot k=k_b\cdot k$ 的真提升，26 §3 末段和 [23 §2](23-iterated-root-support.md) 适用，故证明逐字给出相同支撑结论。

还可以不预设平方关系。设 $z$ 是 $H_*$ 上低图在 $X_*$ 的相关真提升，并且对某些有限 $b,d$ 有

$$
                         z\cdot k_b=k_{b+d}.
                         \tag{6}
$$

则 $z$ 也满足 (1)。为说明此点，设 $z\in O_F$，比较 17 §3 的两条复合，但把 $q_F:O_F\to G$ 再接上从 $k$ 开始的 $b$ 次扩展超幂，得到 $Q_F:O_F\to P[k_b]$，其在 $H_*$ 上是 $k^{\circ b}\circ g_F$。令第一条复合在 $Q_F$ 后再作 $d$ 步，第二条先在 $O_F$ 内作 $z$ 的混合超幂再作 $Q_F$ 的像。由 (6) 目标都是 $P[k_{b+d}]$。于是

$$
     z\circ k^{\circ b}\circ g_F
             =k^{\circ(b+d)}\circ g_F
             \qquad\text{在 }\Theta\text{ 下的序数上}.
             \tag{7}
$$

这两图对 $k_b$ 的应用像相同，因为 $g_F\cdot k_b=k_{b+|F|}$，而 (6) 由平方传播到更高各项。用 26 §1 就有 (7) 在 $Y$ 上成立，继而在 $X_*$ 上成立。加上序数一致，由有限定义码在 $H_*$ 上也成立。

反过来只要 (7) 在序数上成立，$z\in O_F$。取 $O_F$ 内 $k$ 和 $g_F$ 的共同闭点中有可数共尾度的点，它们在 $P$ 中有相同的可数共尾度，因而都是共同固定点。故 (7) 给出 $O_F$ 中一列无界的 $z$ 固定点。用好层及其低图即可恢复。

若 $z\in O_F\cap O_L$，则 $z\circ k^{\circ b}$ 和 $k^{\circ(b+d)}$ 的等化子包含 (4)。虽然此等化子未必是初等子结构，但包含 $Y,X_*$，且对两边一致的可定义唯一解取闭包成立。因此第 2 节的具体生成运算仍可用，把 (7) 推到 $F\cap L$。再用反方向及 17 §4 即得 (1)。

特别，凡是上一级 [32 §1](../main/32-linear-support.md) 的有限项 $W$ 经过 $H_r$ 搬到 $H_*$ 的提升都满足 (6)。因为在原始 $H$ 上 $W\circ J^{\circ n}=J^{\circ(n+d)}$ 对足够大 $n$ 成立，取 $n=r+b$，对 $J$ 作应用得 $W\cdot J_{r+b}=J_{r+b+d}$。这里 $d$ 为普通复合的长度。该变体不要求 $W$ 的应用平方为单次移位。
