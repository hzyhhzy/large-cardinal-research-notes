# 167　一次回返强迫一条长序列，每一步避开全部可由过去定义的低秩值

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是 [12](12-return-of-the-jump-set.md) 的必要条件。先给出一般的局部化方法。它比 [111](111-height-spectra-and-a-unique-critical-limit.md) 的固定目标检验多保留整段过去的高度和每一层的全部测度。结论本身不构成反证。

## 一　最早的无界实现

给定 12 的一次响应 $K$，环境高 $\Theta$，共同临界点 $d$，首跳集 $S$，共同测度 $D$。对每个 $x\in S$，设

$$
 A_x=\{\Gamma<\Theta:\
    \Gamma>\!x,\ (\forall\eta<\Gamma)\ \eta+\omega\cdot4<\Gamma,\
    \exists r:V_\Gamma\prec V_\Gamma\
          [\operatorname{crit}(r)=x,\ S\cap x\in U_r]\}.
$$

对其余 $x$ 取空。每个允许高度处记 $\mathcal D_{x,\Gamma}$ 为所有这样的 $U_r$。这里 $U_r$ 用种子 $x$ 导出。若有 $i\in K$ 使 $S\cap i(d)\in i(D)$，则 $x=i(d)$ 的 $A_x$ 无界。取 $j>i$，$i\cdot j$ 临界点为 $x$，测度为 $i(D)$，且固定每个在 $j$ 之后的首跳。限制到这些高度即可。

取 $y$ 最小使 $A_y$ 无界。按 $\Theta$ 的正则性，有 $\delta<\Theta$ 大于 $y+\omega$，且大于所有 $A_x$ 的全部成员，$x<y$。取任意

$$
           \Gamma\in A_y\setminus(\delta+1),\qquad
           r\text{ 在 }\Gamma\text{ 处作证},\qquad W=U_r .
$$

则

$$
                  \operatorname{cf}(\Gamma)=\omega,\qquad
                  \sup(A_y\cap\Gamma)<\Gamma.                      \tag{1}
$$

为证此事，在低处作表

$$
 f(x)=\{(\gamma,\mathcal D_{x,\gamma}):\gamma\in A_x\}
                                      \qquad(x<y).
$$

这张表属于 $V_\Gamma$。在 $V_\Gamma$ 内它由 $y,S\cap y$ 唯一定义，按所有 $\gamma<\Gamma$ 检验。确实自图、满足关系和由图导出的测度都可用有限秩余量处理，因此各 $\gamma$ 的检验正确。这里写的是在结构内已经有一张这样的表，没有使用 $V_\Gamma$ 满足整个替换公理。

由于 $y\in r(S\cap y)$，且 $r(S\cap y)\cap y=S\cap y$，沿 $r$ 在种子处求值即得

$$
              r(f)(y)=\{(\gamma,\mathcal D_{y,\gamma}):
                                       \gamma\in A_y\cap\Gamma\}.     \tag{2}
$$

右边是 $V_\Gamma$ 的一个集合，给出 (1) 的第二项。若 $\operatorname{cf}(\Gamma)>\omega$，从任意起点迭代 $\xi\mapsto r(\xi)+\omega\cdot5$，可数上确界 $\gamma<\Gamma$ 被 $r$ 固定，且满足所需余量。于是 $r\restriction V_\gamma$ 给出任意高的早期实现，矛盾。故 (1) 成立。甚至 $r$ 在 $\Gamma$ 中不能有共尾多个满足余量的固定高度。

可再收紧 $A_x$，要求 $r=u\cdot v$，其中 $u,v$ 是同一 $V_\Gamma$ 上共同临界点为 $d$ 的初等图，$u(d)=x<v(d)$，$U_v=D$，且 $u$ 固定每个 $v(X)$，$X\subseteq V_d$。这些有底参数均在 $V_y$ 中。首次无界性仍成立，由同一个 $i,j$ 作证。(2) 仍成立。若 $\Gamma$ 共尾性不可数，则取 $u,v,r$ 的共同固定高度即可。以下推论两种口径均可用。

## 二　不限制代表的秩

写

$$
       H=\{r(g)(y):g\in V_\Gamma,\ \operatorname{dom}(g)=y\}.
$$

则 $H$ 含 $y$、每个 $V_{y+1}$ 元素、(2) 的整表，并对 $V_\Gamma$ 中有限参数的唯一定义封闭。这里有必要使用不限制代表的 $H$。表 $f$ 的各值未必在 $V_y$ 内。封闭性的证明也不要求整个替换公理。若某个目标值存在且唯一，先取 $\eta<\Gamma$ 使该值属于 $V_{r(\eta)}$。在源侧对各参数代表逐项求出属于 $V_\eta$ 的唯一值，无则填空。该有界值函数属于 $V_\Gamma$，施用 $r$ 即可。

反过来若某个结果属于 $V_{r(y)}$，可以把代表截成取值在 $V_y$ 的函数。故

$$
 H\cap V_{r(y)}=\{r(g)(y):g:y\to V_y\}.
$$

令 $K_y$ 是 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的完备超滤比较秩上界，$\rho$ 用同一关系。由旧稿 [24](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 及 25，

$$
          H\cap K_y=\rho(W),\qquad
            y<\rho(W)<K_y,\qquad \operatorname{cf}(\rho(W))=\rho(W).
                                                                    \tag{3}
$$

核对其中的前提。$r\restriction V_{y+\omega\cdot3}$ 给出余量足够的外图，$r(y)$ 为封闭高度。封闭性由实际的 $y\in S$ 沿 $r$ 搬运，证伪所需的函数表都在保留的有限余量中。又 $S\cap y$ 无界，由任一 $\Gamma\in A_y$ 的见证及其测度支撑得到。因此有 $K$ 中早于 $y$ 的图固定 $y$，可把该图限制到更高首跳处，给出旧稿需要的低临界点自图。式 (3) 只用限制外图在 $y$ 上的函数值，故与这里的 $H$ 相合。

## 三　全长序列

按递增顺序把 $A_y$ 枚举为 $(\Gamma_\xi:\xi<\Theta)$，并记

$$
     \mathcal D_\xi=\mathcal D_{y,\Gamma_\xi},\qquad
     c_\xi=\min\{\rho(W):W\in\mathcal D_\xi\},\qquad
     P_\xi=\langle\Gamma_\eta,\mathcal D_\eta:\eta<\xi\rangle .
$$

由 (1)，充分晚的 $\xi$ 满足 $\xi<\Gamma_\xi$，且 $P_\xi\in V_{\Gamma_\xi}$。由 (2) 和上一节，$P_\xi\in H$。把同层的每张见证都代入 (3)，得到

$$
 \boxed{\quad
 \operatorname{dcl}^{V_{\Gamma_\xi}}
       (V_{y+1}\cup\{y,P_\xi\})\cap K_y
                  \ \subseteq\ c_\xi .
       \quad}                                                       \tag{4}
$$

这里每个定义只用指定集合的有限多个成员。还可用任意有限个小于 $c_\xi$ 的序数作额外参数。特别 $\xi$、整个 $c\restriction\xi$、所有早期实现的完整秩谱以及每一早期高度处所有测度的名单都能整体使用。不能拿其中非唯一定义的一项当作新参数。

一个可直接运用的结果是，给定 $\eta<\xi$，若 $\eta$ 能用这些参数在 $V_{\Gamma_\xi}$ 中定义，则 $c_\eta<c_\xi$。例如在充分晚的后继位置总有 $c_{\xi-1}<c_\xi$。若 $\xi<K_y$ 且位置足够晚，还必须有 $\xi<c_\xi$。最后这一项没有断言充分晚的位置从 $K_y$ 以前开始。

不能把 (4) 改成对所有 $\eta<\xi$ 同时有 $c_\eta<c_\xi$。在 $\xi\ge K_y$ 处，$\eta$ 可能既不小于 $c_\xi$，又无法用允许的参数读出。尤其 (4) 允许一个常见的边界情形，即某项恰好是其所在模型用这些参数不能读出的第一个序数。下一篇分析一条无需选取俱乐部的反射限制。
