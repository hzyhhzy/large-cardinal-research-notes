# 各高度值域的非交叉分划

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [63](63-finite-range-division.md)、[64](64-crossing-ranges.md)。取 $\Omega=\Theta,X,\lambda,V_\lambda$。对 $\eta\in\Omega$ 同时检验

$$
          \eta\in E_i^s[\Omega]\qquad (i<s<\omega).
$$

下文给出全部检验的组合限制，证明任意满足限制的有限型均能在 $\Theta$ 上实现，并给出任意有限多项的最小公右倍元。

## 1　两条预备观察

对 $s\le r$，$J_s^{\circ(r-s)}=J_{r-1}\circ\cdots\circ J_s$。若 $i<t\le s$，则

$$
       J_s^{\circ(r-s)}(\eta)\in E_i^t[\Omega]
                       \iff \eta\in E_i^t[\Omega].                \tag{1}
$$

实际上 $E_i^t\cdot J_s=J_{s+1}$，从 $E_i^t\cdot E_i^t=J_t$ 及左自分配归纳即可。又 $J_t\cdot J_s=J_{s+1}$。将值域所属写成 $E_i^t,J_t$ 在给定点相等，两边的 $J_{s+1}$ 可同时消去。

对 $i<r$，把 $\Omega=\Theta,X$ 作为源域，$I_r$ 的对应目标域为 $\Theta,X_*$。由 [60](60-paired-supports.md)、63 式 (4) 有

$$
 \begin{aligned}
   F(I_r\eta)&=F(\eta)\cap[0,r),&
    F(\eta)&=\{i:\eta\notin J_i[\Omega]\},\\
   I_r\eta\in v_i[\Theta]\ \text{或}\ v_i[X_*]
                &\iff \eta\in E_i^r[\Omega].
 \end{aligned}                                                     \tag{2}
$$

首行右侧把 $F$ 扩至全部 $X$，此时允许无限。$I_r\eta$ 的两种支撑均在 $[0,r)$ 内。若 $s\le r,\ \eta=J_s^{\circ(r-s)}(\zeta)$，则 $I_r\eta=I_s\zeta$，从而

$$
     \eta\in E_i^r[\Omega]\iff
               (i\ge s\ \text{或}\ \zeta\in E_i^s[\Omega]).
                                                                    \tag{3}
$$

右侧 $i\ge s$ 时不用第二个检验。两条观察在 $\lambda,V_\lambda$ 上取限制即可。

## 2　任意有限族的值域交

给有限约束族 $\mathcal T$ 的每个 $(i,s)$ 配一个 $E_i^s$。则有一个有限普通复合 $L$，满足

$$
                    \bigcap_{(i,s)\in\mathcal T} E_i^s[\Omega]
                                             =L[\Omega].          \tag{4}
$$

因 63 式 (1)，$L$ 恰为这组项的最小公右倍元。递归计算如下。

空族取恒等。否则令 $r$ 是最大高度，$T=\{j:(j,r)\in\mathcal T\}$。

* 若有 $(i,s)\in\mathcal T,\ s<r,\ j\in T,\ i\le j<s$，则必须先取像于 $J_s^{\circ(r-s)}$。这是 64 式 (1) 及其同下标情形。对每个 $s<t\le r$，把 $(a,t)\in\mathcal T$ 改为 $(a,s)$ 若 $a<s$，否则删去。高度不超过 $s$ 的项保持。由 (1)、(3)，所得新族的答案 $L'$ 给出 $L=J_s^{\circ(r-s)}\circ L'$。具体地在高度 $t$ 的检验中，先按 (3) 去掉左侧 $J_s^{\circ(t-s)}$，再按 (1) 去掉剩余的 $J_s^{\circ(r-t)}$。
* 否则 $L=C_T^r\circ L'$，其中 $C_T^r$ 是同高度项按下标升序的普通复合，$L'$ 对所有较低高度的项递归计算。事实上每个低项 $E_i^s$ 与每个 $E_j^r$ 由 63 式 (6) 满足

$$
       E_j^r(z)\in E_i^s[\Omega]\iff z\in E_i^s[\Omega].
$$

  先用同高度的交公式取 $C_T^r$ 的原像，低项的所有要求都恰好保留。

两种情形都使最大高度严格减小。并且整套算法与所取域无关。

## 3　全部正、负检验的形状

令 $F=F(\eta)$。对 $d\in F$ 置

$$
             D_d=\{i<d:\eta\in E_i^{d+1}[\Omega]\}.
$$

则 $D_d\subseteq F\cap d$，因为 $d$ 在 $I_{d+1}\eta$ 的首种支撑内，故由 60 式 (1)，通过根值域检验的较早位置都在首种支撑内。对 $s>i$ 有

$$
 \eta\in E_i^s[\Omega]
 \iff
 \begin{cases}
  \text{成立} & F\cap[i,s)=\varnothing,\\
  i\in D_d & d=\max(F\cap[i,s))\text{ 存在}.
 \end{cases}                                                       \tag{5}
$$

若所取交为空，$I_s\eta$ 的首种支撑在 $i$ 以下，故第二种亦然，得首行。否则因 $[d+1,s)$ 内的所有 $J_\ell$ 检验都通过，可写 $\eta=J_{d+1}^{\circ(s-d-1)}(\zeta)$，用 63 的降序删除公式。此时 (1)、(3) 表明通过 $E_i^s$ 等价于通过 $E_i^{d+1}$，$i=d$ 时两者均不通过。得次行。

若 $d<e$ 都在 $F$，且 $i\in D_d,\ j\in D_e$，则

$$
                         j<i\quad\text{或}\quad j>d.              \tag{6}
$$

否则由第 2 节的第一种情形，$\eta\in J_{d+1}^{\circ(e-d)}[\Omega]$，这迫使 $e\notin F$。

所以全体

$$
              C_d=D_d\cup\{d\}\qquad
                   \big(d\in F\setminus\textstyle\bigcup_eD_e\big)
$$

组成 $F$ 的非交叉分划。确实 (6) 排除了两个非空 $D$ 之间的重合，也排除了有出边的右端点成为更晚块的成员。这里非交叉指不可能有 $a<b<c<d$，其中 $a,c$ 属于一块而 $b,d$ 属于另一块。每块均有最大元，它的其它成员构成相应的 $D$。即使 $F$ 无限，每块也是有限的。

反过来，给定 $F$ 及其有限块的非交叉分划，定义 $D_d$ 如下。若 $d$ 是某块最大元，则 $D_d$ 为该块删掉 $d$ 后所得的集合。其余 $d\in F$ 一律取 $D_d=\varnothing$。下面在 $F$ 有限时构造恰有这种检验结果的点。

## 4　所有有限型的实现

记 $e(i)$ 为 $i$ 所在块的最大元，$B_0=\{e(i):i\in F\}$。对每个 $b\in B_0$ 定义

$$
               S_b=\{i\in F:i\le b\le e(i)\}.
$$

取

$$
               \rho_b=g_{S_b\setminus\{b\}}(\kappa_b)<\lambda_* .
$$

由 60 式 (4)，$F(\rho_b)=S_b$，$B(\rho_b)=[0,b]\setminus(S_b\setminus\{b\})$。

先核对 $\rho_b$ 的整套检验。对于任意 $z\in I_t[\Theta]$ 及 $i<t$，

$$
                    z\in E_i^t[\Theta]\iff z\in v_i[\Theta].      \tag{7}
$$

事实上令 $z=I_t(w)$。则 $E_i^t I_t=I_{t+1}E_i^t$，因为 $E_i^t\cdot J_t=J_{t+1}$，用 [26 式 (3)](26-different-grounds.md) 的混合极限。相同公式对 $J_t$ 成立，故 $E_i^t(z)=J_t(z)$ 等价于 $E_i^t(w)=J_t(w)$，再用 (2)。因而 $\rho_b\in I_{b+1}[\Theta]$ 的分划恰为单块 $S_b$。它在终端的 $D_b$ 等于 $S_b\setminus\{b\}$，先前所有 $D$ 必为空。

把各 $\rho_b$ 编成一个序数 $\eta<\Theta$，用有限元组的无参数序数配对即可。所有值域检验在元组上逐项成立，因编解码都是一致可定义的。于是

$$
                              F(\eta)=\bigcup_b S_b=F .
$$

若 $i$ 不是本块最大元，写 $d=e(i)>i$。要证 $\eta$ 通过 $E_i^{d+1}$ 的检验，逐个看 $\rho_b$。

* $b<i$ 时，其支撑不及 $i$。
* $i\le b\le d$ 时，实际有 $i<b$，因为 $i\notin B_0$。此时 $i\in S_b\setminus\{b\}$，故由该分量的单块性质和 (5) 通过。
* $b>d$ 时，$S_b\cap[i,d]=\varnothing$。否则这里的某个 $j$ 具有 $e(j)\ge b>d$，与 (6) 矛盾。故仍通过。

因此所有应有的非单点块都出现。对每个块最大元 $b$，分量 $\rho_b$ 在任何高度 $s>b$ 都不通过 $E_b^s$，由 (5) 即见。因此没有哪个块最大元还能属于更晚的块。这和 (6) 一起排除任何额外的正检验。空型取 $0$。

## 5　有限窗口的低秩实现

若只指定所有 $i<s\le r$ 的结果而不限制更高的检验，则任何这样的有限型都可在 $\lambda$ 以下实现。按第 2 节将指定为真的各项取交，得 $L[\Theta]$，第 4 节的点属于这个交。对任一指定为假的项 $E$，必有 $E\not\preceq L$。按 63 式 (1)，有 $\xi_E\in L[\lambda]\setminus E[\lambda]$。对有限多个这样的见证作无参数序数配对即可，所得序数仍小于 $\lambda$。这里允许在 $r$ 及更晚的位置有新的活动下标，不声称 $\lambda$ 以下实现了全局有限型。

对每个有限 $F\subseteq[0,r)$ 及非交叉分划，还可立即读出这个交的长度。令 $m$ 为块数。只取以下各项便够。

$$
       \{J_i:i\in [0,r)\setminus F\}
         \ \cup\
       \{E_i^{e(i)+1}:i\in F,\ i<e(i)\}.
                                                                    \tag{8}
$$

若某个正检验由空区间给出，用相应的全部 $J_i$ 的交即可推出。若由 (5) 的次行给出，则由相应的 $E_i^{d+1}$ 和 $d+1$ 至 $s-1$ 的空位检验推出，正如 (5) 的证明。对 (8) 的任意两个不同高度的项，较高项的下标不在较低项的闭区间内，这是 (6) 及空位条件。故第 2 节只用第二种递归，所得 $L$ 按高度降序、同高度下标升序复合 (8) 各项。长度恰为

$$
                         (r-|F|)+(|F|-m)=r-m.
$$

由第 4 节的实现，其在所有 $E_i^s$（$s\le r$）中的左因子恰是指定为真的各项。
