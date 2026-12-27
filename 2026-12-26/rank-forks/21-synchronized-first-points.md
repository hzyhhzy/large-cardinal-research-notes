# 21　低处首个无界坐标与全局首个无界外移点精确同步

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇接续[全局首次无界稿](../rank-berkeley/01-first-unbounded.md)，讨论仅允许在任意高处反复出现的低秩标签所产生的 **有界** 版本。关键是用两个高度相互定义。以下在 ZF 中取 rank Berkeley 基数 $\delta$，极限 $b>\delta$，$B=V_b$，$X=V_{b+1}$。取外界不可数正则基数 $\kappa>b$，并有 OD 部分满射 $\pi_\kappa:X\rightharpoonup\kappa$。这样的组合可用 [03](03-outer-reflection.md)。可在预定标记中再加任意有限批 OD 对象。

## 1　图族、标签和两个坐标

把 $\delta,b,\kappa,\pi_\kappa$ 及附加对象换成一个有限序数表 $p$，点名正确计算所需的秩段及定义中的序数参数。取统一的充分高起点。令 $\mathcal J$ 是高于此起点的所有无限极限基数 $\Lambda$ 上固定 $p$ 各项、临界点低于 $\delta$ 的初等自图 $j:V_\Lambda\to V_\Lambda$。起点也可加入 $p$，记 $a(j)=\Lambda$。后文说“充分高”均指域高度，阈值对全部满足当前条件的图统一。可用 [01 §1](01-od-coding.md) 的有限标记论证获得任意高的成员。

对序数 $\gamma$ 定义

$$
 \begin{aligned}
 A_\gamma&=\{s\in X:\exists j\in\mathcal J\
               (a(j)>\gamma\ \land\ j\restriction B=s)\},\\
 A&=\{s\in X:\forall\gamma\ s\in A_\gamma\}.
 \end{aligned}
$$

$A_\gamma$ 递减，且从某个 $H$ 起恒等于 $A$。对每个非 $A$ 标签取首个失败高度，替代后取界即可。特别每张充分高的图都有标签在 $A$ 中，$A$ 非空。

设 $s=j\restriction B$。由 [02 §4](02-separated-pair.md)，

$$
       g_s=\text{递增枚举 }\pi_\kappa[s^+[X]]=j\restriction\kappa .
$$

因此单独用 $s$ 就能从固定的表恢复 $g_s$。对标签集 $D$ 定义

$$
 b_D(\xi)=\sup_{s\in D}(g_s(\xi)+1),\qquad
 h_D=\min\{\xi<\kappa:b_D(\xi)=\kappa\}
$$

后者在存在时使用。下文写 $B_0(\xi)=b_A(\xi)$，$h=h_A$，$h_\gamma=h_{A_\gamma}$。这些下标 $\gamma$ 是高度门槛。

**结论。** 上述各最小值存在，且

$$
 \boxed{\Gamma=\min\{\gamma:h_\gamma=h\}
              =\min\{\eta:\{j(\eta):j\in\mathcal J,\ a(j)>\eta\}
                          \text{ 在序数中无界}\}.} \tag{1}
$$

$h_\gamma$ 非降且从 $\Gamma$ 起恒为 $h$。此外

$$
 \boxed{\sup_{\gamma<\Gamma}h_\gamma=h,\qquad
         \operatorname{cf}(h)=\operatorname{cf}(\Gamma)=c,} \tag{2}
$$

$c$ 是 $\mathcal J$ 中能在任意高处出现的最小临界点。对任意 $s\in A$，$g_s[h]\subseteq h$。若 $g_s(h)>h$，则**限制到同一标签 $s$ 的图族**的首个全局无界外移点仍恰为 $\Gamma$，而且临界点就是 $c$。

## 2　单向包含和存在性

对每个固定 $\gamma$，在所有足够高的 $V_\Lambda$ 中，用域限于 $\Lambda$ 以下的图计算 $A_\gamma$ 就给出真实 $A_\gamma$。对所有成功标签同时界住首个成功域高即可。因为 $\Lambda$ 取极限基数，内部判定低域高的集合图及满足性都有充分余量。对任意一组集合多个 $\gamma$ 可统一取界。

特别地，取 $\gamma=H$，对充分高的 $j\in\mathcal J$ 有

$$
                  j(A)\subseteq A. \tag{3}
$$

因为域内 $A=A_H$，故 $j(A)$ 是在该域内高于 $j(H)\ge H$ 的见证给出的标签，全部属于外界 $A$。这里不声称 $j(A)=A$。另有两个方便的封闭性。若 $s,t\in A$，取任意高标签 $s$ 的图，其作用将 $t$ 送到 $s^+(t)$，由 (3) 这仍属于 $A$。还有 $s\circ s\in A$，只需对任意高处的一张同迹图作普通自复合。一般的 $s\circ t$ 暂不用。

若 $B_0(\xi)<\kappa$ 对全部 $\xi<\kappa$ 成立，$\kappa$ 的正则性和像集的可数封闭性给出 $\bigcap_{s\in A}g_s[\kappa]$ 共尾。具体可从任一序数出发逐次取各像集中下一个点的上确界，不超过当前点加一处的 $B_0$ 值，再取可数上确界。这个共尾集合是 OD 的，因而可取一张充分高的 $j\in\mathcal J$ 固定它。$j$ 的低迹在 $A$，故此集合包含于 $j[\kappa]$，同时被 $j$ 送到自身。这迫使 $j$ 在该集合及其序型 $\kappa$ 上逐点固定，矛盾。于是 $h$ 存在，$b<h<\kappa$。由 $A_\gamma\supseteq A$，各 $h_\gamma$ 存在且不超过 $h$，并在 $H$ 前或 $H$ 达到 $h$。

## 3　$h$ 内严格有界

令

$$
    R=\sup_{\xi<h}B_0(\xi)<\kappa.
$$

取 $s\in A$ 使 $g_s(h)>R$。若某个 $\xi<h$ 有 $g_s(\xi)\ge h$，则

$$
     g_s(h)\le g_s(g_s(\xi))<B_0(\xi)\le R,
$$

考虑 $s$ 的自复合就得到矛盾。因此 $g_s[h]\subseteq h$。

再设某个 $\xi<h$ 有 $B_0(\xi)\ge h$。取足够高标签 $s$ 的 $j$，将这个上确界沿 $j$ 送过去，利用 (3) 得

$$
      g_s(h)\le g_s(B_0(\xi))
       = b_{j(A)}(g_s(\xi))
       \le B_0(g_s(\xi))\le R,
$$

又矛盾。从而

$$
           B_0(\xi)<h\quad(\xi<h). \tag{4}
$$

于是每个 $s\in A$ 都有 $g_s[h]\subseteq h$。特别 $h$ 是极限序数，且移动 $h$ 的图在 $h$ 处不连续。

## 4　移动 $h$ 的每个标签都单独给出 $\Gamma$

固定 $s\in A$，$g_s(h)>h$。记 $\mathcal J_s$ 为具有标签 $s$ 的图。对固定的 $\gamma$，有两种比较。

* 如果 $j(\gamma)$ 在 $\mathcal J_s$ 中有公共上界 $L$，则所有充分高的 $j\in\mathcal J_s$ 满足

$$
        A\subseteq j(A_\gamma),\qquad g_s(h_\gamma)\le h .
        \tag{5}
$$

事实上让域同时正确计算 $A_\gamma$ 和 $A_L$，内部的 $j(A_\gamma)$ 包含内部 $A_L$，故包含 $A$。首个无界坐标在放大标签族时不会增大。
* 若 $j(\gamma)$ 在 $\mathcal J_s$ 中无界，取足够高且 $j(\gamma)>H$ 的 $j$，则

$$
        j(A_\gamma)\subseteq A,\qquad g_s(h_\gamma)\ge h.
        \tag{6}
$$

只需再用第 2 节的内部判定。

$\gamma=\Gamma$ 不可能满足 (5)，因为 $g_s(h)>h$。对 $\gamma<\Gamma$，$h_\gamma<h$，由 (4) 不可能满足 (6)。所以 $\Gamma$ 恰为 $\mathcal J_s$ 的首个全局无界外移点。对 $\gamma=\Gamma$，(5) 的证明还排除任意高处仍有 $j(\Gamma)\le L$ 的子族，故 $j(\Gamma)$ 随域高最终超过任意给定的界。

## 5　全域图族和共尾性

在充分高的 $V_\Lambda$ 中可以同时正确计算所有 $\gamma\le\Gamma$ 的 $A_\gamma,h_\gamma$。因此每个充分高的 $j\in\mathcal J$ 满足

$$
                     j(h)=h\quad\Longleftrightarrow\quad j(\Gamma)=\Gamma .
                     \tag{7}
$$

正向用 $\Gamma$ 是首次达到值 $h$ 的下标，反向用 $h=h_\Gamma$。不需要在域内正确辨认“任意高”。

若有 $\gamma<\Gamma$ 在全体图下外移无界，则充分高处的无界外移只能来自移动 $\Gamma$ 的图。由 (7) 它们都移动 $h$，且标签属于 $A$。第 4 节分别在每个这种标签上给出 $j(\gamma)$ 的界，取各自最小界，再对这个标签集取界即可得到总界，矛盾。移动 $h$ 的标签存在，因为所有 $g_s(h)$ 无界于 $\kappa$，故第 4 节也给出 $\Gamma$ 的无界外移，证明 (1)。

令 $h_-=\sup_{\gamma<\Gamma}h_\gamma$。若 $h_-<h$，则 $\Gamma$ 是满足 $h_\gamma>h_-$ 的最小下标。取一张充分高、移动 $h$ 的 $j$。由 (4) 有 $j(h_-)<h$。在此域内，$j(\Gamma)$ 应为满足 $h_\gamma>j(h_-)$ 的最小下标。但真实 $\Gamma$ 已满足，故 $j(\Gamma)\le\Gamma$，违反 (7)。所以 $h_-=h$。由单调共尾和最小下标选择，$\operatorname{cf}(h)=\operatorname{cf}(\Gamma)$。

[全局首次无界稿 §§1–2](../rank-berkeley/01-first-unbounded.md) 的假设现在对 $\mathcal J,\Gamma$ 完全成立。可要求固定有限多个序数标记，且 $\Gamma$ 超过这些标记，因为它们都受所有图固定。这给出 $\operatorname{cf}(\Gamma)=c$，且 $\Gamma$ 的每个无界共同限制都有临界点 $c$。对第 4 节的每个 $s$，利用全局首次无界稿的 $\Gamma$ 以下各秩像界，将 $\mathcal J_s$ 的图按 $V_\Gamma$ 上的限制分组，至少一组仍使 $\Gamma$ 无界外移。因此该 $s$ 的临界点为 $c$，证明 (2)。

最后，$\sigma(\xi)=\min\{\gamma:h_\gamma>\xi\}$ 给出从 $h$ 到 $\Gamma$ 的规范非降共尾函数。对每个充分高的 $j$ 和每个 $\xi<h$，

$$
                 j(\sigma(\xi))=\sigma(j(\xi)).
$$

只用 $j(\xi)<h$ 和内部对所有 $\gamma\le\Gamma$ 的正确计算。

这解释了直接把 $h$ 当成固定坐标的困难。每个真正使 $h$ 移动的标签都对应同一处全局首次无界外移。不能只用“高度任意大”把它的见证同时安排在计算 $A$ 正确、并在取像后仍能计算 $A$ 正确的两处。
