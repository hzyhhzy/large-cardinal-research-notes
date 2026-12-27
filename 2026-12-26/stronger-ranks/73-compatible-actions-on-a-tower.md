# 73　同一低图在整塔上的作用，兼容实际包含与初等转移

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[63](63-full-transitive-model-towers.md) 中的每座传递 ZF 模型都有两种方式进入下一座。它作为一个集合属于下一座，故也包含于下一座。另有一张通常不等于包含的初等图。这里得到一批同时尊重这两种方式的自图。在更高一座模型里，连早先的转移图和作用规则也会作为集合被固定。

## 一　每个种子上的完整作用

沿用 [60](60-coherent-products-and-two-actions.md)、[63](63-full-transitive-model-towers.md)。固定 $Z\in X=V_{d+1}$，使它编码低处表 $\vec W$。对任意 $d$ 完备超滤 $C$，不先要求正规，记

$$
             I_C=\{a:V_d\prec V_d:F_a\in C\},
                  \qquad F_a=\{\xi<d:a(\xi)=\xi\}.
$$

对 $x\in X$ 记 $a^+(x)=\bigcup_{\xi<d}a(x\cap V_\xi)$。函数也按它的图解释。写 $J_C=\{a\in I_C:a^+(Z)=Z\}$。两集均含恒等图并对普通复合封闭。后一项用自图对有界截段的保持及 $a[d]$ 在 $d$ 中共尾。

先在真实种子 $s_i$ 处，取 $C=B_i$，写 $N_i=N_{B_i}$、$\iota_i:N_i\prec W'$。有

$$
                   I_{B_j}\subseteq I_{B_i}\qquad(i<j).
                                                               \tag{1}
$$

事实上对 $a\in I_{B_j}$，$q=p(a):V_L\prec V_L$ 固定 $s_j$。它也固定 $d$，因为 $d$ 是首个满足 $\Theta^{V_L}(\mathcal P(\alpha))>s_j$ 的 $\alpha$，见[旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。当 $j>0$ 时，由 $q(R(B_{j-1}))=s_j$，按[旧稿 63 第三、五节](../../2026-12-25/main/63-countable-test.zh-CN.md)，先有 $q(B_{j-1})=B_{j-1}$，再有 $F_a\in B_{j-1}$。于是 $q(s_{j-1})=s_{j-1}$。倒推即得 (1)，而且

$$
                 q(B_i)=B_i,\quad q(s_i)=s_i\qquad(i<j).
                                                               \tag{2}
$$

对每个 $a\in I_{B_i}$，$q=p(a)$ 保持由 $d$ 定义的 $W'$，在其上初等，并把 $T_{s_i}\cap W'$ 映入自身。后者利用每个 $f:d\to V_d$ 的公式

$$
               q(p(f)(s_i))=p(a^+(f))(s_i).
                                                               \tag{3}
$$

确实，$p(a^+(f))$ 是 $q$ 逐截段作用于 $p(f)$ 所得的函数图，而 $q(s_i)=s_i$。在 $N_i$ 上定义

$$
             \rho_i(a)=\iota_i^{-1}q\iota_i:N_i\prec N_i.
$$

初等性用 $T_{s_i}\cap W'\prec W'$。这给出 $I_{B_i}$ 对 $N_i$ 的复合作用，固定 $d$，在 $V_d$ 上为 $a$，在 $X$ 上为 $a^+$。

记 $\tau_i(f)$ 为 63 第一节的商类 $[f]_{B_i}$ 的坍缩值。为免选择任何代表，允许 $f:d\to V_d$ 在 $B_i$ 几乎处处合法，$[g]_{B_i}=d$ 也按存在代表来读。于是

$$
                  \rho_i(a)(\tau_i(f))=\tau_i(a^+(f)).
                                                               \tag{4}
$$

给定 $d,Z,B_i$ 即在 $W'$ 中唯一确定 $\tau_i,\rho_i$，不需要 $p$。这些对象都在 $H$。代表域、低图集可在 $X$ 内编码，$N_i$ 由代表域满射可及，每张作用图由 $N_i$ 编号，整个作用由低图集编号。因此只需 $X$ 的有限配对就能覆盖这两个对象的传递闭包。由 $B_i\in T_{s_{i+1}}$ 和唯一可定义性，

$$
                  \tau_i,\rho_i\in H_{s_{i+2}}\subseteq N_{i+1}.
                                                               \tag{5}
$$

## 二　两种相容性和高处的作用

设 $i<j$。对任意 $a\in I_{B_j}$，由 $\iota_j e_{ij}=\iota_i$ 立即有

$$
                     e_{ij}\rho_i(a)=\rho_j(a)e_{ij}.
                                                               \tag{6}
$$

对任意 $a\in J_{B_j}$ 还有

$$
 \begin{split}
       &\rho_j(a)\text{ 固定 }B_i,N_i,\tau_i,\rho_i,\\
       &\rho_j(a)\restriction N_i=\rho_i(a),\\
       &\rho_j(a)(e_{hi})=e_{hi}\qquad(h<i).
 \end{split}                                                    \tag{7}
$$

确实，$q=p(a)$ 固定 $Z,d,B_i$，故在 $W'$ 中固定从这些参数唯一算出的 $N_i,\tau_i,\rho_i$。用 (4) 得 $q\restriction N_i=\rho_i(a)$。它也固定 $B_h,s_h$，从而固定预合成给出的 $e_{hi}$。由 (5)、63 第三节及 $T_{s_{i+1}}\subseteq T_{s_j}$，上述被固定的对象及各成员都在 $H_{s_{j+1}}$，$\iota_j$ 在此恒等。于是 (7) 成立。

写 $a\cdot b=a^+(b)$，即低段上的应用运算。对 $a\in J_{B_j},b\in I_{B_i}$，由 (7) 及 $\rho_j(a)(b)=a\cdot b$ 有

$$
  a\cdot b\in I_{B_i},\qquad
  \rho_j(a)(\rho_i(b))=\rho_i(a\cdot b),\qquad
  \rho_i(a)\rho_i(b)=\rho_i(a\cdot b)\rho_i(a).
                                                               \tag{8}
$$

末式将前式作用于 $N_i$ 的成员即可。若 $b\in J_{B_i}$，则 $a\cdot b\in J_{B_i}$，因为 $\rho_j(a)$ 也固定 $Z$，而 $b^+(Z)=Z$ 是在 $N_j$ 中正确的截段计算。这里用高一座模型内的集合图实现应用，无需另行在任意传递模型上定义“截段后取并”的运算。

## 三　内模型中的同时成立

把以上结论写成对 [63 第四节](63-full-transitive-model-towers.md) 有限列的附加要求。将 $B_i,s_i$ 换为 $C_i,c_i$，用 $d,Z,C_i$ 直接算出 $\tau_i,\rho_i$。检验 (1)、(4) 至 (8)，同时检验 $\rho_i$ 是第一节所述的完整复合作用。这里只涉及集合模型的满足关系和给定的表码，不要求在 $W'$ 内提 $T_{s_i},\iota_i,q$。每个真实前缀按以上证明合格，所有新参数都在 $T_d$ 内。故 [61](61-stationary-branching-and-avoidance.md) 的平稳分枝与排除结论保留，再由 [62](62-internal-infinite-branches.md) 取得 $W'$ 内的无限列。可同时加 63 第五节的外部真值表检验。

得到的列有

$$
     N_0\in N_1\in\cdots,\quad e_{ij}:N_i\prec N_j,\quad
     \operatorname{crit}(e_{ij})=c_{i+1},\quad e_{ij}(c_{i+1})=c_{j+1},
$$

以及与之相容的作用列。写

$$
                         J_\infty=\bigcap_{i<\omega}J_{C_i}.
$$

由 (8) 可知 $J_\infty$ 对复合与应用都封闭，且每张 $\rho_i$ 在它上面满足 (8) 的末式。每个 $i$ 都可以借下一座 $N_{i+1}$ 验证应用公式。

在真实的外部整列上，旧稿 63 迫使这个交只含恒等图。在 $W'$ 中取到的列上，它反而含有很多非平凡图。下一篇说明如何取得同一批有共同首跳支撑的图，并使其在整列上固定任意给定的小批标记。这一差异也解释了为何不能把真前缀逐个通过检验，直接理解成真整列属于 $W'$。
