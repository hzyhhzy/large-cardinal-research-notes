# 11　一个固定的低处正集判据为何不能完整反映

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本文把 [10](10-action-on-whole-graphs.zh-CN.md) 中继续提高切点作用的企图化成一个局部问题。结果对任意合适的初等嵌入成立。使用 ZF，所述假设的相容性待定。

## 一　单个判据的障碍

固定封闭高度 b。令 $C\subseteq V_b$ 编码一张低处判据表 $\langle T_\xi:\xi<b\rangle$，各 $T_\xi$ 是 $\mathcal P(\xi)$ 的子族，也可附加别的低码资料。给定 $T_b\subseteq\mathcal P(b)$。写

$$
 \mathcal Z(C,T_b)=\{t: V_b\prec V_b\text{ 非平凡}:
                   t^+(C)=C,\ F_t\in T_b\},
 \qquad F_t=\{\xi<b:t(\xi)=\xi\}.
$$

这里 $t^+$ 是有界截段取像后取并。记

$$
 p:V_{b+1}\longrightarrow V_{d+1},\qquad
 \operatorname{crit}(p)=b,\qquad
 D_p=\{X\subseteq b:b\in p(X)\},
$$

其中 p 初等，$d=p(b)$。记 $p(C)_b$ 为沿表的原编码在 b 处读出的值。

**定理。** 若 $\mathcal Z(C,T_b)$ 非空，令 c 为其中最小临界点。则对达到 c 的任意 t，均不可能同时有

$$
                F_t\in D_p,\qquad p(C)_b=T_b.
 \tag{1}
$$

事实上 $r=p(t)$ 是 $V_d$ 的初等自图，延伸 t。临界点给出的两个封闭高度及这个搬运事实详见 [可数障碍第一、四节](../../2026-12-25/main/63-countable-test.zh-CN.md)。由第一式，$r(b)=b$。因此 $r(C)=t^+(C)=C$。又 p 搬运 $t^+(C)=C$，给出 $r^+(p(C))=p(C)$。在 b 的位置取值，得到 $r(T_b)=T_b$。这一步只在有界的秩内解码表项，表本身可以是 $V_d$ 上的外部谓词。故 r 固定 $\mathcal Z(C,T_b)$ 及 c，但 $r(c)=t(c)>c$，矛盾。

因此不可能每个正集 $Y\in T_b$ 都有某个 p 使 $Y\in D_p$ 且 $p(C)_b=T_b$。甚至只需为最小临界点的一张 t 的 $F_t$ 要求这种实现，就已矛盾。可把 $T_\xi$ 换成一族测度 $\mathscr D_\xi$，用 $T_\xi=\bigcup\mathscr D_\xi$ 作正集判据。此时若每个 $D\in\mathscr D_b$ 都有一个实现 p，把低处测度族在 b 处复原，且 $D=D_p$，则 $\mathcal Z$ 必空。这里不需要固定族中的每一个成员。

如果已知某个高处 h 固定 b、低码 C 及非空的测度族 $\mathscr D_b$，临界点低于 b，且该族各成员有良序的 b 值函数商，则上述 $\mathcal Z$ 非空。假定 h 的高度足以包含 [可数障碍第二节](../../2026-12-25/main/63-countable-test.zh-CN.md) 的局部比较秩，取族里该秩最小的任一 D。最小秩固定，故 h 固定 D，由同文第三、五节知 $F_{h|V_b}\in D$。这只需一项最小秩，无须选出有某种唯一性的 D。

## 二　每提升一层，最小临界点就会变大

设 $\Gamma>b+\omega$ 为极限，$V_\Gamma\models\mathrm{ZF}$。假定有两张初等自图

$$
       h,p:V_{\Gamma+\omega}\longrightarrow V_{\Gamma+\omega}
$$

都固定 $\Gamma$ 和一个给定参数 $U\in V_{\Gamma+\omega}$，并且

$$
         \operatorname{crit}(h)<b,\qquad h(b)=b,\qquad
         \operatorname{crit}(p)=b.
$$

可以令 U 为空。也可令 U 是某种 $\mathcal P(V_\Gamma)$ 上的取样超滤。这时取足够大的正整数 $k$ 使 $U\in V_{\Gamma+k}$。令 $E_n(\xi)$ 是由 $V_{\Gamma+k+10n}$ 上固定 $\Gamma,U$ 且临界点为 $\xi$ 的初等自图在 $\xi$ 处导出的全部正规超滤。这里只考虑 $\xi<\Gamma$。记

$$
 T_n(\xi)=\bigcup E_n(\xi),\qquad
 C=\langle\langle T_n(\xi):n<\omega\rangle:\xi<b\rangle .
$$

C 按第一节的办法编码为 $V_b$ 的子集。亦可把 $T_n$ 全部换成 $E_n$ 编入 C，另读出正集判据。

有 $T_{n+1}(\xi)\subseteq T_n(\xi)$。每个第 $n+1$ 层的自图 q 都保持第 n 层的表作为集合，因为该表在足够大的有限秩余量内由 $\Gamma,U,n$ 定义。为核验编码，对 $\Gamma$ 用通常有序对，对有限后继逐层构造单射 $\omega\times V_{\Gamma+i}\to V_{\Gamma+i}$。在后继层对 X 的各成员加零标签，再放入一个用非零标签标记自然数的空集。这样任意有限元组都可用同层一个元素编码，因而候选图、满足关系及核验规则都在十层余量内可表达。对 $\operatorname{crit}(q)=b$，因此

$$
                          q(C)_{b,n}=T_n(b).
 \tag{2}
$$

这里不声称 q 固定整张全部层级的表。只需它能读取一列中第 n 个分量。

令 $\kappa_n$ 是 $\mathcal Z(C,T_n(b))$ 中的最小临界点。则

$$
   \kappa_0<\kappa_1<\cdots,\qquad
   \sup_{n<\omega}\kappa_n<\operatorname{crit}(h).
 \tag{3}
$$

先核验所有类非空。令 $D=D_p$。用 [应用尾项最终固定](../stronger-ranks/01-common-support.md) 取 $h_m=h^m(h|V_\Gamma)$，这里外层幂是普通复合。每个 $h_m$ 固定 b 和 C，因为 h 固定它们。h 固定 C 用到了它逐层保持各 $T_n$ 及固定自然数。应用尾项的临界点是 $h^m(\operatorname{crit}(h))<b$。这些尾项最终固定局部比较秩 $\rho_b(D)$，从而最终固定 D。该秩低于 $p(b)<\Gamma$，故所用序数和秩函数均在 $V_\Gamma$。于是对充分大的 m，$F_{h_m|V_b}\in D$。而 $D\in E_n(b)$ 对每个 n 成立，故这**同一张**低处图属于全部 $\mathcal Z(C,T_n(b))$。

最小值随 n 非降。如果相邻两项相等，取第 $n+1$ 层的一个最小临界点见证 t。由定义可取一个第 $n+1$ 层的 q，使 $F_t\in D_q$。由 (2)，在第一节使用第 n 分量即可矛盾。

最后 h 固定每个 $\kappa_n$ 和它们的上确界。前段已给出一个共同上界 $h^m(\operatorname{crit}(h))$。若该上确界不小于 $\operatorname{crit}(h)$，它作为 h 的不动点就不小于 $\sup_m h^m(\operatorname{crit}(h))$，不可能。得证。

## 三　没有得到的结论

(3) 给出的是一列严格上升的最小值。不能把它当作下降矛盾。即使某张 D 属于每一层的 $E_n(b)$，在各层实现它的图仍可能不同。一般不知有某张图既支持指定的低处 t，又复原整列 $T_n(b)$。若能在 $T_\infty(b)=\bigcap_n T_n(b)$ 上得到第一节的按正集实现，这将直接矛盾。此处要求的是正集，不必把不同测度的交误认为测度。

这个难点与 [单个最小临界点的目标唯一性](../stronger-ranks/17-isolated-targets.md) 有关。后者只用目标间的可见性。这里固定的是能在同一目标内恢复一层更低的判据。两项都没有直接排除一对满足第二节前提的高图。
