# 144　一张短外图使任意整族低图同时向上一层初等

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 ZF，有

$$
               p:V_{d+1}\prec V_{L+1},\qquad
                       \operatorname{crit}(p)=d,\qquad p(d)=L .
$$

令 $X=V_{d+1}$，$U=\{Y\subseteq d:d\in p(Y)\}$。d 和 L 均封闭，见[原稿 63 第一节](../../2026-12-25/main/63-countable-test.zh-CN.md)。

**定理。** 对任意一族 $V_d$ 的初等自图 $\mathcal F$，以及任意有限多个 $\beta_i<L$，存在 $\mathcal F$ 中成员的有限普通复合 w，允许恒等图，使对每个 $t\in\mathcal F$，令 $r_t=w\cdot t$，则

$$
 \begin{gathered}
           p(r_t):V_L\prec V_L,\qquad
           p(r_t)(d)=d,\qquad p(r_t)(\beta_i)=\beta_i,\\
           F_{r_t}\in U,\qquad
                  r_t^+=p(r_t)\restriction X:X\prec X.
 \end{gathered}
\tag{1}
$$

其中 $\cdot$ 为按有界截段取像再求并的应用，$r^+(Y)=\bigcup_{\alpha<d}r(Y\cap V_\alpha)$。还可要求所有 $p(r_t)$ 同时固定指定的有限多个 d 上超滤 B，只须各 $({}^dd/B,<_{B})$ 为良序。

特别是 $\mathcal F$ 可以是 **全部** $V_d$ 自图。没有对它的大小或任一成员原先能否向上延长作额外假设。

## 一　把全部低图放到高处一起处理

把 t 的图视作 X 的元素。对每一条固定公式分别在 X 中把初等性相对化到 $V_d$，沿 p 搬运可知 $p(t):V_L\prec V_L$。它延长 t，因为所有低于 d 的图序偶都被 p 固定。普通复合和应用均可在 X 中从输入的图定义，因而

$$
      p(s\circ t)=p(s)\circ p(t),\qquad
                        p(s\cdot t)=p(s)\cdot p(t).
$$

第二式所需截段的秩低于 d，成立是因为 d 正则且任何 $V_\alpha$，$\alpha<d$，上的图像秩有界于 d。高端同理。

现在取 **逐点像** $\{p(t):t\in\mathcal F\}$。它可由 $V_{d+1}$ 的一个子集编号，而 $d+1<L$。即使 $\mathcal F$ 本身没有资格作为 p 的输入，这个逐点像仍可合法使用。对它使用[固定方程路线 131 第二节](../stronger-ranks/131-finite-left-application-stabilizes-the-entire-family.md)，共同固定 d 和所给 $\beta_i$。有限前缀的每个字母都是 $p(t)$，故该前缀就是某个 $p(w)$。由应用的保留，得到 (1) 第一行。

由 $p(F_{r_t})=F_{p(r_t)}$ 得第二行前半。又 $p(r_t)$ 固定 d，故在 X 上的限制初等。它在 d 以下与 $r_t$ 相同，且 $r_t[d]$ 在 d 中共尾，故限制正是所写的 $r_t^+$。

要额外固定超滤 B，只需把各自[原稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 的关系秩 $\rho_d(B)$ 加入欲固定的有限序数表。因为 $p(r_t)$ 固定 d，若它移动 B 就会把 B 的秩严格提高。整个比较结构和秩都在 $V_L$ 内。

## 二　运算、有限批外图及全部应用尾项

映射 $t\mapsto w\cdot t$ 为单射，因为 $(w\cdot t)\circ w=w\circ t$。它保持普通复合和应用，这些是逐段直接验证的应用公式。因而只要 $\mathcal F$ 对这两种运算封闭，就把整个运算结构嵌进满足 (1) 的部分。若原族共同保持某个 $A\subseteq V_d$ 作谓词，所有 $r_t$ 仍然如此。可逐条搬运保持 A 的公式，见[07](../stronger-ranks/07-stationary-equations.md)。

若有有限多张短外图，临界点同为 d，目标可不同，则可对每张图分别指定有限序数表，并用同一个 w 达到 (1)。先对第一张作变换，再在已变换的族上对下一张操作。先前的高端作用全部固定先前指定的序数，所以在它们之中作有限复合和左应用仍保留这些固定点。若第二次的前缀为 v，则

$$
                   v\cdot(w\cdot t)=(v\circ w)\cdot t .
$$

v 是若干 $w\cdot s$ 的普通复合，故由 $(w\cdot s)\circ w=w\circ s$ 可知 $v\circ w$ 仍是原族的有限普通复合。归纳即可。

对指定的单张低图 t，所有充分晚的

$$
                              t_n=t^n\cdot t
$$

都满足 (1)。这里 $t^n$ 是普通复合幂。因对单元素族所得前缀必为 $t^m$，且 $t_{n+1}=t_n\cdot t_n$，已稳定的各固定点一直保留。

## 三　边界

同一张 p 保证的高端作用是 $V_L$ 上的图。由于 $r_t^+$ 已初等，逐条沿 p 搬运还可得 $p(r_t)^+$ 在 $V_{L+1}$ 上初等。并没有给出对一切 $D\subseteq X$ 都可用的整个族。若要求对每个 D 都有非平凡的 $X$ 自图保持 D，则[142](142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) 已从 p 本身给出反证。下一篇说明换到同一目标的指定传递模型时，哪些额外谓词确实可以全部接受。
