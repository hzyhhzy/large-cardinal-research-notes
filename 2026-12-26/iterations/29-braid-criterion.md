# 有限项的支撑判定和投影生成

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [27](27-binary-closure.md)、[28](28-seed-hulls.md) 和上一级 [32](../main/32-linear-support.md)。这里给出**完全的**有限项判定，可与 32 的线性必要条件并用。还给出每个有限纯应用根对应的显式测度投影。本文无须断言所有投影都在最初的有限项代数里。

用 [Laver 对嵌入代数自由性的陈述](https://arxiv.org/pdf/math/9204204#page=1) 和 [Dehornoy, *Strange questions about braids*，命题 1.1、1.2、2.5 及引理 5.6](https://dehornoy.lmno.cnrs.fr/Papers/Dgb.pdf)。后者的移位记作 $s$，$s(\sigma_i)=\sigma_{i+1}$，$B_p$ 是前 $p$ 股的辫群，$\tau_p=\sigma_p\cdots\sigma_1$，$\tau_0=1$。为避免混淆，普通复合 $E_i$ 所成的词使用 $C_F$，不用上一级 32 的 $B_F$。

## 1. 有限复合的相等判定

在 $V_\lambda$ 上以 $j=J|V_\lambda$ 为生成元。每个纯应用项 $u$ 有特殊辫 $\beta_u$，规则为

$$
       \beta_j=1,\qquad
       \beta_{u\cdot v}=\beta_u s(\beta_v)\sigma_1 s(\beta_u)^{-1}.
$$

两纯项相等当且仅当辫相等，由双方的自由性。对由 $p$ 个纯项组成的普通复合 $T=u_1\circ\cdots\circ u_p$ 记

$$
              L_T=\beta_{u_1}s(\beta_{u_2})\cdots s^{p-1}(\beta_{u_p}).
$$

任意有限应用及复合项都可展开成这种形式。长度 $p$ 是 32 §1 的 $d(T)$。

**判定。** 对任意两个普通复合 $T,T'$，下列条件等价。

$$
 \begin{aligned}
    &T=T',\\
    &T\cdot j=T'\cdot j,\\
    &d(T)=d(T')=p\ \ \text{且}\ \ L_T^{-1}L_{T'}\in B_p .
 \end{aligned}
 \tag{1}
$$

第一条推出第二条。直接移位乘法给出

$$
                     \beta_{T\cdot j}=L_T\tau_p s(L_T)^{-1}.
$$

由 Dehornoy 引理 5.6 得第二、三条等价。第三条推出第一条可以直接核对。取 $p$ 股正辫 $\alpha,\alpha'$ 使 $L_T\alpha=L_{T'}\alpha'$，例如对 $L_T^{-1}L_{T'}$ 右乘足够高的正满扭转，因满扭转中心且每个正生成元均左整除它。

在相应元组中读取正辫，每个 $\sigma_i$ 以 $(u_i\cdot u_{i+1},u_i)$ 代替相邻两项。该操作保持普通复合，把上面的移位辫积右乘 $\sigma_i$。最终的两个元组有相同移位辫积，故由 Dehornoy 命题 2.5 的特殊分解唯一性逐项相同。于是原来的复合相同。

实际判定最后一条中的子群所属时，亦可用 Dehornoy 引理 1.5 的 $s(c)=\tau_p^{-1}c\tau_p$，仅剩普通辫字问题。长度为零的复合由恒等约定单独处理。

## 2. 判定首次极限中的支撑

固定 $r$，令 $E_i^r=J_{i+1,r}\cdot J_i$，$K=J_r$，$C_F$ 为按下标升序复合 $F\subseteq r$ 中的 $E_i^r$。把这些图沿混合极限 $H_r$ 搬运，成为 $v_i,k,g_F$。设 $W$ 为任意有限项，$z=H_r(W)$，$d=d(W)$。取足够大 $b$ 使

$$
                 W\circ J^{\circ(r+b)}=J^{\circ(r+b+d)} .
$$

由 32 §1 这样的 $b$ 存在，可逐次用 (1) 检验。因此 $W\cdot J_{r+b}=J_{r+b+d}$。由 28 §4，

$$
      z\in O_F
       \quad\Longleftrightarrow\quad
      W\circ K^{\circ b}\circ C_F
               = K^{\circ(b+d)}\circ C_F .
       \tag{2}
$$

这里右侧只需检验 $V_\lambda$ 上的图，因为真提升由低图唯一确定，接着可按 $H_r$ 的初等性搬运。式 (1) 对右侧的长度 $p=b+d+|F|$ 作完备判定。由 28 的交定理，只要对 $r$ 个单次剔除 $F=r\setminus\{i\}$ 检验这一式即可得到精确支撑。

特别，若 $W\cdot W=J_r$，则 $d=1$，$W$ 可写为纯应用项。可直接用 28 §3 取 $b=0$。此时 (2) 成为

$$
       z\in O_F
        \quad\Longleftrightarrow\quad
       \tau_r^{-1}\beta_W\in s(L_{C_F}) B_{|F|+1}s(L_{C_F})^{-1}.
       \tag{3}
$$

## 3. 从每个代数根直接写出投影

设 $r\ge1$，$W\cdot W=J_r$。如上 $W$ 在低图上是纯应用项。沿其最右路径展开为 $W=T\cdot j$，$T$ 为普通复合，允许恒等。因

$$
           (T\circ j)\cdot j=W\cdot W=J_r=J^{\circ r}\cdot j ,
$$

由 (1) 立刻得到

$$
                       T\circ j=J^{\circ r}.
                       \tag{4}
$$

相同图在 $H$ 上的提升也一致。另由 (1)，若 $W$ 的此种展开不唯一，各展开的 $T$ 也仍给出相同的映射。

对输入 $t_0,\ldots,t_{r-1}$ 用 [24 §3](24-ternary-projection.md) 的逆读恢复 $s_0$。输出把纯应用项 $W$ 的生成元解释为 $s_0$ 后的低图。坏输入取默认值。在 $J^{\circ r}$ 的标准种子组上 $s_0=j$，所以输出正是 $T(j)$。对任意 $A\subseteq X$ 在 $M$ 内，(4) 给出

$$
                   T(j)\in J^{\circ r}(A)\iff j\in J(A).
$$

故这是 $\mu_J^{\otimes r}\to\mu_J$ 的投影。不同的根给出模积测度不同的类。这次不需经首次极限再用初等性取回代表。

## 4. 二元公式中左除的限制

若 $a,c$ 是纯项，且存在实际低图 $b$ 满足 $a\cdot b=c$，则 $b$ 本身就是纯项。事实上，这给出 $a\cdot c=(a\cdot a)\cdot c$。由自由性和 Dehornoy 命题 1.2，这个等式已保证在纯项中存在解。低图应用左消去保证与原解相等。即使 $a$ 是普通复合，$c$ 仍为纯项，也可以按复合各项逐层逆读。这里要求中间应用在所用低图上按自然延拓有定义。

更一般地，若 $a,c$ 都是任意有限项，$a\cdot b=c$，且 $b\cdot b=J_r$，则 $b$ 是纯项。因为 $b$ 把 $\kappa_n$ 送到 $\kappa_{n+1}$ 对所有 $n\ge r$ 成立，而 $c\circ a=a\circ b$。用 32 §1 对 $a,c$ 的尾段移位公式立刻得到 $d(c)=1$，再用上段。

因此对于二元投影，标准种子可以任意作纯应用和有定义的纯项左除。最后一次解方程 $a\cdot b=c$ 时还允许 $a,c$ 为应用与普通复合的任意有限项，只要投影确实成立。所得的 $b$ 是 $J_2$ 的根，只能是两个标准种子之一，由 27。

这没有给任意 RK 函数增加代数表达式的前提，也没有将一般嵌入的右除约化为自由代数。例见 21，在改取复合见证后会出现单生成闭包以外的二元投影。
