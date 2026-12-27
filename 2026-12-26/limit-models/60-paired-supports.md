# 相邻移位与根值域的两套有限支撑

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取 $E=\Theta$ 或 $E=X_*$，相应地 $E^-=\Theta$ 或 $E^-=X$。取 $u\in E$。以下符号中的 $B$ 在序数情形就是 [主 30](../main/30-ordinal-support.md) 所用的 $B(\xi)$：

$$
 \begin{aligned}
       F(u)&=\{i:J_i(u)\ne J_{i+1}(u)\},\\
       B(u)&=\{i:u\notin v_i[E]\},\\
       r(u)&=\min\{r:u\in I_r[E^-]\}.
 \end{aligned}
$$

令 $\Pi_f$ 是 [迭代 05](../iterations/05-sparse-iteration.md) 的严格递增 $f:\omega\to\omega$ 所给的映射，$A=\operatorname{ran}f$。

## 1　全部限制

**定理。** 写 $r=r(u)$。则

$$
         F(u)\cup B(u)=[0,r),\qquad
       r>0\Longrightarrow r-1\in F(u)\cap B(u).                   \tag{1}
$$

所有满足 (1) 的有限对均可实现，甚至只用有限个低于 $\lambda_*$ 的序数作参数。又有

$$
 \begin{aligned}
       F(\Pi_f u)&=f[F(u)],\\
       r' = r(\Pi_f u)&=
                    \begin{cases}0&r=0,\\ f(r-1)+1&r>0,\end{cases}\\
       B(\Pi_f u)&=f[B(u)]\cup([0,r')\setminus A),\\
       u\in\Pi_f[E]&\iff F(u)\subseteq A .
 \end{aligned}                                                     \tag{2}
$$

$F$ 记录哪些相邻移位会在该点有区别，$B$ 记录哪些根的值域漏掉该点。两者在第一个下标起便不能同时空缺，直至最后的共同点。

先证 (1)。$r$ 存在由首次极限的阶段值域穷尽。对 $i\ge r$，$J_i$ 固定 $u$，且 $u\in v_i[E]$。对 $i<r$，两种检验若同时通过，[57 式 (1)](57-one-coordinate-test.md) 会给 $u\in I_i[E^-]$，矛盾。又若 $r>0$ 且 $r-1\notin F(u)$，则 $J_{r-1}(u)=J_r(u)=u$，由 [59 式 (1)](59-commuting-quotients.md) 得矛盾。若 $r-1\notin B(u)$，令 $u=v_{r-1}(w)$。沿 [主 26](../main/26-independent-roots.md) 的移位 $h_r$ 把这个等式搬运，它保持 $v_{r-1}$，在 $u,w$ 上按 $J_r$ 作用，故由单射性有 $J_r(w)=w$。再由 59 式 (1)，$w\in I_r[E^-]$，于是

$$
                    u\in v_{r-1} I_r[E^-]=I_{r-1}[E^-],
$$

又矛盾。这证明了 (1)。

## 2　重编号

设 $j=f(i)$，令 $f'$ 在 $f$ 的第 $i$ 项处连续写入 $j,j+1$，后续各值加一。由自然数列的复合律，

$$
             J_j\Pi_f=\Pi_{f'}J_i,\qquad
           J_{j+1}\Pi_f=\Pi_{f'}J_{i+1}\qquad\text{在 }G\text{ 上}.
$$

若 $j\notin A$，则 $\Pi_f$ 可写为 $J_j\Pi_h$，其中 $h=\sigma_j^{-1}f$，$\sigma_j$ 跳过 $j$。故这时 $J_j\Pi_f=J_{j+1}\Pi_f$。这就证明了 (2) 的首行，次行由 (1) 的最后一个共同点给出。

再由 [主 27](../main/27-expanded-sparse.md) 的扩张稀疏映射，在真图和底集上搬运可得

$$
                 i\in B(u)\iff f(i)\in B(\Pi_f u).
$$

目标模型计算的 $v_{f(i)},E$ 是实际相同的集合图和域，所以有无原像在目标与外界一致。对遗漏的 $j<r'$，已知 $j\notin F(\Pi_f u)$，故它在 $B(\Pi_f u)$ 中。得第三行。

最后，用 [迭代 17 式 (1)](../iterations/17-ordinal-root-test.md) 的双重超幂等化子在起点 $J_i$ 的版本，

$$
                  i\notin F(u)\iff u\in J_i[E].
$$

确实 $J_i$ 保持 $E$ 这个集合，故 $M$ 中的原像也在 $E$。等化子证明直接在 $M[J_i]$ 内用 $J_i$ 的扩张超幂，$J_{i+1}=J_i\cdot J_i$。

若 $F(u)\subseteq A$，把 $[0,r)\setminus A$ 的各项依次从大到小移去，每步用上式求原像。首行保证尚未移去的较小空位保持为空。所得 $u'$ 由枚举 $(A\cap r)\cup[r,\omega)$ 的 $g$ 满足 $\Pi_g u'=u$。并且 $r(u')\le |A\cap r|$。因 $f,g$ 在前 $|A\cap r|$ 项相同，有限跳号的逐点稳定给 $\Pi_f u'=\Pi_g u'$。这是末行的反向，正向由首行。特别

$$
          \Pi_f[E]\cap\Pi_g[E]
                   =\{u:F(u)\subseteq\operatorname{ran}f
                                          \cap\operatorname{ran}g\}.
                                                                    \tag{3}
$$

当右边所用下标交有限时，上式仍适用。

## 3　实现所有允许的有限对

对非空有限 $S\subseteq\omega$，令 $j=\max S$，
$\rho_S=g_{S\setminus\{j\}}(\kappa_j)$。由 [迭代 23](../iterations/23-iterated-root-support.md)，

$$
       B(\rho_S)=[0,j]\setminus(S\setminus\{j\}),\qquad
                              F(\rho_S)=S.                         \tag{4}
$$

后式因 $J_i(\rho_S)=\rho_{\sigma_i[S]}$，同长的不同下标组有不同的序数值。此处所有 $\rho_S<\lambda_*$，用 $E=X_*$ 或 $E=\Theta$ 时两套检验都相同。

给定满足 (1) 的非空有限对 $F_0,B_0$。对每个 $j\in F_0\cap B_0$，取

$$
                         \rho_{F_0\cap(j+1)} .
$$

把这些序数按下标递增顺序配为一个码。两种支撑在有限元组上都取各分量支撑的并，这是因为码和投影均可无参数定义。序数情形可用规范的序数配对函数，具有序数参数的有限个码仍在 $\Theta$ 以下。底集情形直接用有限元组。最后一项的 $F$ 恰为 $F_0$，其 $B$ 包含全部 $F_0$ 以外的所需点。先前各项只额外贡献相应的 $j$。于是所得码正给出所需的对。双空集取 $0$ 即可。

## 4　任意混合交与包含

对任意 $A,C\subseteq\omega$，记

$$
      K(A,C)=\{u\in E:F(u)\subseteq A,\ B(u)\subseteq C\}.
$$

例如当 $A=\operatorname{ran}f$，有

$$
                K(A,C)=\Pi_f[E]\cap\bigcap_{i\notin C}v_i[E] .
$$

即使 $A$ 有限也可写成 $\bigcap_{i\notin A}J_i[E]\cap\bigcap_{i\notin C}v_i[E]$。任意族取交时两套下标各自取交。为判包含，令

$$
     h=\sup\{i+1:i\in A\cap C,\ [0,i]\subseteq A\cup C\},
       \qquad (A',C')=(A\cap h,C\cap h).
$$

则

$$
 \begin{split}
       K(A,C)&=K(A',C'),\\
       K(A,C)\subseteq K(D,L)
                  &\iff A'\subseteq D\ \text{且}\ C'\subseteq L .
 \end{split}                                                       \tag{5}
$$

第一式和第二式的充分性由 (1) 直接得到。为证必要性，对 $h$ 定义中的任意合格 $i$，取 $F_0=A\cap(i+1), B_0=C\cap(i+1)$，由第 3 节找到同时实现它们的点即可。所有这些点的两种支撑的并分别是 $A',C'$。

还有直接给出原像的公式。写 $Y_D^E=\bigcap_{i\in D}v_i[E]$。若 $A=\operatorname{ran}f$，则

$$
 \Pi_f[E]\cap Y_D^E=
  \begin{cases}
     \Pi_f\big[Y_{f^{-1}D}^E\big] & D\subseteq A,\\
     \Pi_f\big[Y_{f^{-1}D}^E\cap I_n[E^-]\big] & D\not\subseteq A,
  \end{cases}                                                       \tag{6}
$$

第二行用 $d=\min(D\setminus A), n=|A\cap d|$。这是因为 (2) 第三行在保留位置要求原像避开 $f^{-1}D$，在遗漏位置则只需保证 $r'\le d$，即 $r\le n$。尤其 $A\ne\omega$ 时，取 $D=\omega\setminus A$ 得

$$
                 \Pi_f[E]\cap Y_{\omega\setminus A}^E
                        = I_{\min(\omega\setminus A)}[E^-] .
$$

若只看 $\Pi_f$ 的不动点，同样恰为这个值域。确实有限 $F(u)$ 被严格递增 $f$ 保持为集合，便被它逐点固定，所以 $r(u)\le\min(\omega\setminus A)$。反过来该前缀上的恒等性已保证固定。

本文的 (1) 在全 $H_*$ 上仍有 [59](59-commuting-quotients.md) 所述的额外问题。只涉及序数或 $X_*$ 单点的所有等式均没有使用那个额外条件。
