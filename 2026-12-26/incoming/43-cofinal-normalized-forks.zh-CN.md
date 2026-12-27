# 43　固定两个跳点后，真分歧图还带一整族更高的共同支撑

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这把 [29](29-true-cofinal-forks.zh-CN.md) 的第零层分歧与 [41](41-capturing-prescribed-classes.zh-CN.md) 的归一化合起来。仍然只用首个幂集方程。重要之处是先把成功要求施加在**同一张低图**，然后发现它的测度秩仍可取任意高。不能先后独立选两张不同的见证。

## 一　下方几乎处处无秩上界

固定 41 的 $b=i(\beta)<d=k(\beta)<C<T<\Gamma$，$r=i\cdot k$、$D=i(U)$。给定 $A\subseteq V_b$ 和有限组 $\vec E$，其中每个 $E_j\in\mathcal W_b$。对 $g<b$，令 $\mathcal N_g$ 包含所有非恒等 $\ell\in H$，满足

* $g=\ell(\beta)$，且 $A\in M_\ell$。
* 对每个非恒等 $h\in H$，$F_{\ell(h|V_T)}\cap b$ 属于给定全部 $E_j$。

还可把 D 和 36 的第一项后继种子测度加入有限组，取 [42 第一节](42-truth-with-the-measure.zh-CN.md) 的真值正确性，或加上 41 中对某个预先给定的 F 的所有截面检验。以下对这样固定的一批要求使用同一个 $\mathcal N_g$。

**定理。** D 几乎所有 g 都有

$$
       \boxed{\displaystyle
             \sup_{\ell\in\mathcal N_g}\rho_g(\ell(U))=K_g .}
\tag{1}
$$

在 b 以下对有候选的 g，令 $f(g)$ 为左侧的上确界，无候选则填零。每个有候选的 g 都是封闭高度，且有 $p_\ell:V_{g+1}\to V_{b+1}$ 及更长的相应外图。因 b 封闭，$K_g<b$，故这张 f 的图可编码到 $V_b$ 的一个子集。f 按**未加入 f 自身**的固定候选族定义。

由 41 第四节，在 D 几乎所有 g 处，可在同一批要求外再让 $f\in M_\ell$。若需要 42 的原有真值表，在起点连同 f 一起收进，真值表仍只针对原参数。因为 $p_\ell$ 的临界点是 g，且 f 本身是其值域中的函数图，所以

$$
                     f=p_\ell(f|g),\qquad f[g]\subseteq g .
$$

后一包含也可直接由对应图在 g 上的截断得到。若 $f(g)<K_g$，则 $f(g)$ 在 $p_\ell$ 的首个种子包中，因而

$$
            f(g)<\rho_g(U_{p_\ell})=\rho_g(\ell(U))\le f(g),
$$

矛盾。所用首漏点等式见 [旧稿 24](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 及 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。在 g 处另需的低临界点图可用 $\ell$ 从 $\beta$ 处的低图搬运，或者由 $p_\ell$ 的上层共尾族沿外图拉回得到。故 (1) 成立。

## 二　回到指定的 b 和 d

给定任意 $Y\subseteq V_b$。沿 r 在 b 处应用 (1)，低处先取 $A=Y$。此时 $r(Y)\in M_z$ 等价于 $z(P_d)(Y)=r(Y)$，因为 $z(P_d)$ 的临界点是 b。于是存在地面真图

$$
                z:V_\Gamma\prec V_\Gamma,\qquad
                \operatorname{crit}(z)=\beta,\qquad z(\beta)=b
$$

固定 $d,C,T$，并固定所有 $P_d(X),P_C(X)$，$X\subseteq V_\beta$。它们满足

$$
         z|V_{\beta+1}=P_b,\qquad p_z=z(P_d),\qquad
         p_z(Y)=r(Y),\qquad \sup_z\rho_b(z(U))=K_b .             \tag{2}
$$

额外地，对在 d 处定义的 $r(H)$ 中每个非恒等 h，图

$$
                                z(h|V_T)
$$

临界点为 b，首跳共尾于 d，固定 $p_z$ 的所有值，且在 d 以下的固定点集属于全部 $r(E_j)$。特别地，指定 $E_0=D$，整批图就由同一张 $r(D)$ 支撑。增添 36 的一项后继种子后，还可改用在 $V_{d+1}$ 上作用相同的一族高图，把 $r(D)$ 当作对象固定。

在这里 $\beta$、b、d、Y 都已指定。并未让 b 随测度秩增大而改变。$z(U)$ 还是 $p_z$ 的真正种子测度，式 (2) 可同时保留任给的 $V_b$ 下标的谓词截面。

## 三　用改变后的种子测度继续比较

取第二节所说的 $r(D)$。由 41 第五节，

$$
                    E_z=p_z^{-1}(r(D))
$$

是 b 上非主正规 b 完备超滤。要求 42 的真值正确性后，$E_z$ 和 $z(U)$ 在 $\mathcal R(b,z(U),Y)$ 的所有 $V_b$ 内有限参数可定义子集上相同。每张 $E_z$ 还通过固定方程分支 [19 第三节](../stronger-ranks/19-separating-the-support-from-the-outer-map.md) 的第一项真值检验。对任一给定的 $V_b$ 的子集元组，在 b 处定义使二阶真值一致的切点集合。沿 $p_z$ 搬运后就是在 d 处对应的切点集合，而 $r(D)$ 是真实长图的测度，所以它属于 $r(D)$。拉回即得。

这里尚未证明 $E_z=z(U)$，更没有证明

$$
                           r(D)=p_z(z(U)).
$$

即使 $\rho_b(z(U))$ 保持共尾，式 (2) 中的上方支撑仍然选在最后得到 z 之前。这是与 [固定方程分支 04](../stronger-ranks/04-one-power-set.md) 的区别。
