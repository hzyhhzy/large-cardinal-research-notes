# 有限项删去坐标的充要条件

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [28](28-seed-hulls.md)、[29](29-braid-criterion.md)。所有项都用 $j=J|V_\lambda$ 作唯一生成元，允许应用和普通复合。下文在低图上检验等式，按需取其在 $H$ 上的真提升。

**定理。** 对任意有限项 $W$，任意 $r\ge1$ 和 $i<r$，下列条件等价。

$$
\begin{aligned}
 &H_r(W)\in O_{r\setminus\{i\}},\\
 &J_i\cdot W=J_{i+1}\cdot W,\\
 &W=J_i\cdot T\quad\text{对某个有限项 }T .
\end{aligned}
\tag{1}
$$

进一步，任取 $W$ 的普通复合分解 $u_1\circ\cdots\circ u_d$，其中各 $u_j$ 为纯应用项。上述条件也等价于**每个** $u_j$ 均可写成 $J_i\cdot t_j$，$t_j$ 是纯应用项。

因此 $H_r(W)$ 的精确支撑为

$$
                   \{i<r:J_i\cdot W\ne J_{i+1}\cdot W\}.
                   \tag{2}
$$

这是 $D_A$ 意义和 $O_F$ 意义下共同的精确支撑，由 28。特别，复合的支撑就是各因子支撑的并集。证明不用假设 $W$ 是平方根。

## 1. 排序的辫

沿用 29 的 $\beta,L,s,\tau$ 记号。设 $\bar\tau_j=\sigma_1\cdots\sigma_j$，$\Delta_m$ 为 $m$ 股正半扭转，$Z_m=\Delta_m^2$，$Z_0=Z_1=1$。半扭转把股按逆序排列，每两股恰交一次。以下只用标准辫关系、正半扭转和删股。尤其

$$
       Y_\ell:=\tau_\ell\bar\tau_\ell=Z_{\ell+1}Z_\ell^{-1}.
       \tag{3}
$$

这是把满扭转分成末股绕前面各股一圈和前面各股的满扭转，也可用 $\Delta_{\ell+1}=\Delta_\ell\tau_\ell=\bar\tau_\ell\Delta_\ell$ 得到。

令 $F=r\setminus\{i\}$，$C=C_F$ 为 29 §2 中的升序复合。其因子后面再放一项 $J_i$，则

$$
      Q:=L_C\,s^{r-1}(\tau_i)
             =Z_r(\sigma_{r-1}\cdots\sigma_{i+1})^{-1}.
             \tag{4}
$$

空乘积按 $1$ 计。事实上，按降序排列的 $(J_{r-1},\ldots,J_0)$ 的移位辫积是
$\tau_{r-1}s(\tau_{r-2})\cdots s^{r-2}(\tau_1)=\Delta_r$。把 $F$ 中的因子依次按升序提到前面时，用 29 §1 的正相邻交换，得到的因子就是 $C$ 中各项和末尾的 $J_i$。如果再把 $i$ 从末尾提回升序位置，要右乘 $\sigma_{r-1}\cdots\sigma_{i+1}$。两批交换合起来是把降序翻成升序，每两股交一次，所乘的辫为 $\Delta_r$。这证明 (4)。

## 2. 两个相同的子群

固定 $p\ge1$，置 $n=p+r$。令

$$
 A=(\sigma_{p+i}\cdots\sigma_{p+1})
                    (\sigma_p^{-1}\cdots\sigma_1^{-1})
       =\tau_{p+i}(\bar\tau_p\tau_p)^{-1}.
$$

要用的恒等式是

$$
       s^p(L_C) B_{n-1}s^p(L_C)^{-1}
           =s^p(Q)B_{n-1}s^p(Q)^{-1}
           =A\,s(B_{n-1}) A^{-1}.
       \tag{5}
$$

第一个等号由 (4)，因为 $s^{n-1}(\tau_i)$ 与 $B_{n-1}$ 交换。第二个等号用 $s(B_{n-1})=\tau_{n-1}^{-1} B_{n-1}\tau_{n-1}$，只需证 $s^p(Q)^{-1}A\tau_{n-1}^{-1}\in Z_n^{-1}B_{n-1}$。

设 $D=\sigma_{n-1}\cdots\sigma_{p+1}$，反序词记为 $\bar D$。有

$$
 \begin{aligned}
    \tau_{n-1}(\bar\tau_p\tau_p)\tau_{n-1}^{-1}
        &=D Y_p D^{-1}
          =Y_{n-1}\,s^p(Y_{r-1})^{-1},\\
    s^p(Q)^{-1}A\tau_{n-1}^{-1}
        &=s^p(Z_r)^{-1}s^p(Y_{r-1})Y_{n-1}^{-1}\\
        &=s^p(Z_{r-1})^{-1} Z_{n-1} Z_n^{-1}.
 \end{aligned}
$$

第一行用 $Y_{n-1}=D Y_p\bar D$ 和 $D\bar D=s^p(Y_{r-1})$，第二行用 (4) 及 (3)。末项确实在所需陪集中，因为满扭转中心。式 (5) 成立。

## 3. 用等化检验同一子群

先考虑一个 $p$ 项普通复合 $U$，满足

$$
                    U\circ J^{\circ r}=J^{\circ(r+p)} .
                    \tag{6}
$$

写 $K=J_r$，$V=K^{\circ p}$，则 $V$ 也满足 (6)。取

$$
                  h=L_V^{-1}L_U\in B_n
$$

其中所属关系由 29 §1 和 (6)，利用 $L_{J^{\circ r}}=1$。由同一判据，

$$
 U\circ C=V\circ C
      \quad\Longleftrightarrow\quad
 h\in s^p(L_C)B_{n-1}s^p(L_C)^{-1}.
 \tag{7}
$$

将 $J_i$ 应用于整个 $U$ 时，按原顺序分配到其各纯因子。由移位辫积直接得

$$
 L_{J_i\cdot U}=\tau_i\,s(L_U)\,\bar\tau_p\,s^p(\tau_i)^{-1}.
$$

把 $U$ 换成 $V$ 后，下标 $i$ 和 $i+1$ 得到的两个辫完全相同，因为每个 $K$ 均送到 $J_{r+1}$。令

$$
 B=s^p(\tau_i)\bar\tau_p^{-1},\qquad
 R=L_{J_i\cdot V}^{-1}L_{J_i\cdot U}=B\,s(h) B^{-1},
 \qquad t=\sigma_{p+i+1}.
$$

换成 $i+1$ 时 $R$ 变成 $tRt^{-1}$。因此由 29 §1，

$$
 J_i\cdot U=J_{i+1}\cdot U
       \quad\Longleftrightarrow\quad R^{-1}tRt^{-1}\in B_p
       \quad\Longleftrightarrow\quad Rt=tR .
       \tag{8}
$$

为核验最后一步，写 $R^{-1}tR=ct$，$c\in B_p$。置换上左侧为单次对换，$c$ 与 $t$ 作用的股不交，所以 $c$ 是纯辫。删去 $t$ 对换的两股。在左侧，这两股正是进入中央交叉的两股，故余下 $R^{-1}$ 和 $R$ 的限制彼此相消。在右侧剩下 $c$，所以 $c=1$。

由相邻辫关系，

$$
                 B^{-1}tB=s(A)\sigma_1s(A)^{-1}.
$$

可先把 $s^p(\tau_i)^{-1}t s^p(\tau_i)$ 写成
$(\sigma_{p+i+1}\cdots\sigma_{p+2})\sigma_{p+1} (\sigma_{p+i+1}\cdots\sigma_{p+2})^{-1}$，
再用 $\bar\tau_p\sigma_{p+1}\bar\tau_p^{-1} =(\sigma_{p+1}^{-1}\cdots\sigma_2^{-1})\sigma_1 (\sigma_2\cdots\sigma_{p+1})$。

故 (8) 最后一个条件为 $s(A^{-1}h A)$ 与 $\sigma_1$ 交换。由 [Dehornoy 引理 1.3](https://dehornoy.lmno.cnrs.fr/Papers/Dgb.pdf#page=3)，这等价于 $A^{-1}h A\in s(B_{n-1})$。这里 $A^{-1}h A\in B_n$，可直接删股证明这个有限版本。若 $s(a)$ 与 $\sigma_1$ 交换，则 $s(a)$ 的置换也固定第二股。在 $s(a)\sigma_1=\sigma_1s(a)$ 的两边删去自上数第二股，左边剩 $s(a')$，其中 $a'$ 是 $a$ 删首股所得，右边剩 $a$。所以 $a=s(a')$。

由 (5) 和 (7)，以上证明了

$$
           U\circ C=V\circ C
             \quad\Longleftrightarrow\quad J_i\cdot U=J_{i+1}\cdot U .
             \tag{9}
$$

尤其当等式成立时，(8) 还给出 $L_{J_i\cdot U}=L_{J_{i+1}\cdot U}$。由 [Dehornoy 命题 2.5](https://dehornoy.lmno.cnrs.fr/Papers/Dgb.pdf#page=11) 的特殊分解唯一性，$U$ 的每个纯因子 $u$ 都满足 $J_i\cdot u=J_{i+1}\cdot u$。再用其命题 1.2 得到纯因子 $t$ 使 $u=J_i\cdot t$。

## 4. 回到任意项

对所给的 $W$，取 $b$ 如 29 §2，令 $U=W\circ K^{\circ b}$ 和 $p=d(W)+b$。这就满足 (6)。由 29 的式 (2)，(1) 中第一条等价于 (9) 的左侧。若这条成立，上节已经给出 $W$ 的所有纯因子逐一有 $J_i$ 左商，因而 $W=J_i\cdot T$。此式经左分配给出 $J_i\cdot W=J_{i+1}\cdot W$。最后若后者成立，则因为 $J_i$ 和 $J_{i+1}$ 在每个 $K$ 上的应用相同，(9) 右侧成立，回到第一条。这一圈只依赖 29 的正向检验和上述辫演算。

## 5. 删去若干坐标

若 $F\subseteq r$，$D=r\setminus F$，令 $J_D$ 为按**降序**普通复合各 $J_i$，$i\in D$。由 (1) 及 28，

$$
                  H_r(W)\in O_F
                  \quad\Longleftrightarrow\quad
                  W=J_D\cdot T
                  \quad(T\text{ 为有限项}).
                  \tag{10}
$$

具体按升序删去 $i\in D$。若先写 $W=J_i\cdot W'$，对每个 $a>i$ 有

$$
             J_a\cdot W=J_i\cdot(J_{a-1}\cdot W'),
$$

故下一个删项条件的下标恰减一，使用应用左消去。所有左因子总复合等于 $J_D$，这也可逐次由
$J_i\circ J_{a-1}=J_a\circ J_i$ 对 $a>i$ 得出。反方向沿同样的等式读取。

特别，当 $W\cdot W=J_r$ 时，(10) 给出 $T\cdot T=J_{|F|}$，因为 $J_D\cdot J_{|F|}=J_r$。反之每个较短阶段的纯项根都可由此得到一个支撑在 $F$ 内的根。该对应保留精确支撑的递增下标重命名。为看清这一点，若 $a<i$，则

$$
 J_a\cdot(J_i\cdot W')=J_{i+1}\cdot(J_a\cdot W'),
 \qquad J_{a+1}\cdot(J_i\cdot W')=J_{i+1}\cdot(J_{a+1}\cdot W').
$$

两式连同 $a>i$ 时的式子蕴含所需的双向性。

所以对任意纯项根，不论先在多少坐标上写出，若精确支撑大小至多二，则它必为一个标准坐标。理由是 [27](27-binary-closure.md) 在两坐标时的分类和上述重命名。这里没有声称一切测度投影都属于此代数。
