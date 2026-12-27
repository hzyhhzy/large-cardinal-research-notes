# 51　内模型中的平稳多层有完整的前驱集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍取 [20](20-virtual-support-at-the-first-target.md) 的 $p,d,L,D$，及 [28](28-bounded-sequences.md) 的 $W',X=V_{d+1},K=K_d$。本篇的 $K$ 上平稳性一律在 $W'$ 中计算。在 $V_L$ 中 $K$ 的共尾度是 $\omega$，两个模型的闭无界集不能混用。

## 一　首漏点遇到每个由低处参数定义的检验

记

$$
               T_p=\{p(f)(d):f:d\to V_d\},\qquad
               \sigma=\rho_d(D)=T_p\cap K .
$$

最后等式见 [23](23-common-predecessors.md)。这里 $\sigma$ 是序数，$T_p$ 包含 $X$ 的每个成员，并在 $V_L$ 内对任意有限参数的一阶唯一定义封闭。不预设 $T_p$ 初等。

**命题。** 若 $S\in W'$ 是 $K$ 的子集，在 $V_L$ 中仅用 $d$ 及有限个 $X$ 参数定义，且 $\sigma\in S$，则 $S$ 在 $W'$ 中平稳。

反设有 $W'$ 中的闭无界集 $E$ 避开 $S$。在 $V_L$ 中，$E$ 可由 $d$、一个 $X$ 参数及有限个序数定义。固定这一个定义公式和参数个数，不使用 $V_L$ 的真值谓词。取能配上某个 $X$ 输入而定义出避开 $S$ 的闭无界集的字典序最小序数元组。该元组在 $T_p$ 中。取任意合适的 $X$ 输入，读出的闭无界集 $E'$ 也在 $T_p$ 中。对每个 $\beta<\sigma$，$E'$ 中大于 $\beta$ 的首点属于 $T_p\cap K$。因此 $E'\cap\sigma$ 无界于 $\sigma$，由闭性 $\sigma\in E'$，矛盾。

该证明甚至无需在取最小元组时再要求 $E'\in W'$，只需 $V_L$ 算得它在 $K$ 闭无界且避开 $S$。原来的 $E$ 在 $V_L$ 中仍闭无界。

## 二　完整前驱层

在 $W'$ 内取 $\mathcal A=\mathcal A_d(d)$，即 [50](50-an-exact-rank-for-supporting-measures.md) 的全体支撑测度，采用该篇的关系 $\triangleleft$ 和秩 $r$。称一张 $C\in\mathcal A$ 有完整前驱集，若

$$
            \forall B\in\mathcal A\quad
                B\triangleleft C\ \longleftrightarrow\ r(B)<r(C).
$$

不要求同一秩层只有一个成员。

**定理。** 任给 $Y\in D$，在 $W'$ 中有平稳多的正则基数 $\gamma<K$，使得存在 $C\in\mathcal A$ 满足

$$
           Y\in C,\qquad R(C)=r(C)=\gamma,\qquad
                           C\text{ 有完整前驱集}.          \tag{1}
$$

只要验证 $D$ 在 $\sigma$ 给出这样的例子。先记 $k_\alpha=k_\alpha(d)$ 是 50 的低处秩高。该定义只用 $\alpha$ 自身，在 $V_d$ 对低处、$V_L$ 对 $d$ 一致计算。令 $f(\alpha)=k_\alpha$，由 50 第五节

$$
                              p(f)(d)=k_d=K .
$$

沿 $D$ 的函数商用 $[g]_D\mapsto p(g)(d)$ 保序识别为 $T_p$ 中的序数。故

$$
                        r(D)=[f]_D=\operatorname{otp}(T_p\cap K)
                                      =\sigma=R(D).
$$

$\sigma$ 在 $V_L$ 中是正则基数，按[旧稿 24 第四节](../../2026-12-25/obstructions/24-first-gap.zh-CN.md) 的论证即可。该处所用的固定 $d$ 的低临界点自图可取 $p(t)$，其中 $t$ 来自 10 的任一次响应，余量同 20 第三节。因而在 $W'$ 中也正则。

若 $B\in\mathcal A$ 且 $r(B)<\sigma$，它的秩属于 $T_p$，由 50 第四节的同层隔离及一个 $X$ 参数读出 $B\in T_p$。取 $B=p(w)(d)$。在 $D$ 几乎处处 $w_\xi\in\mathcal A_\xi(d)$，因为 $V_L$ 中 $B\in\mathcal A$。对每个 $Z\subseteq d$，用 $p(\xi\mapsto Z\cap\xi)(d)=Z$ 即得 $B$ 由 $w$ 经 $D$ 求和。于是 $B\triangleleft D$。反向直接由秩得到。这验证了 (1)。

最后，满足 (1) 的正则基数集是 $W'$ 的集合，在 $V_L$ 中仅用 $d,Y$ 即可定义。若正则性按 $W'$ 判断，在 $V_L$ 中把该量词相对化到由 $d$ 定义的 $W'$ 即可。用第一节得到结论。

其他低处检验只要相应序数集仍在 $W'$，在 $V_L$ 中由 $d,X$ 参数定义，且 $D$ 实际通过，也可同时加入。例如，对任何 $Z\in D$，用 50 中限制到含 $Z$ 的族所得的秩 $r_Z$，在 $D$ 上同样有

$$
                                  r_Z(D)=\sigma .
$$

故可一并要求对候选 $C$ 的每个 $Z\in C$，都有 $r_Z(C)=\gamma$。在 $D$ 处这对所有 $Z$ 同时成立。本节没有把 $D$ 本身作为定义平稳集的参数。

## 三　这里可用按压引理

在 $W'$ 中，$K$ 上的闭无界滤对 $X$ 编号的交封闭。给定这样一族闭无界集，每次从给定点开始，对各闭无界集取更大的首点，再取这些点的上确界。它小于 $K$，因为没有 $X$ 的子集共尾到 $K$ 的函数。迭代可数次取上确界便得到一个共同点。空族的情形直接成立。

还有一个在 $W'$ 中的部分满射

$$
                        \pi:\theta\times X\rightharpoonup\mathcal P(K)
$$

其中 $\theta$ 是某个序数。这可从 [26](26-inner-feedback-model.md) 的逐层构造直接看出。初始传递闭包由序数和 $X$ 输入覆盖，每张 $d$ 完备超滤用保留的 $R$ 及单个隔离集读出，$\vec Z$ 的各项用序数下标读出。之后各层由公式编号、层序数和有限个先前参数定义。每个这样的定义都可用有限树状的公式与初始标签编码，有限个 $X$ 输入合成一个。取足够高的层覆盖 $\mathcal P(K)$ 的每个成员，给树中序数一个共同上界，即得所需的集合表。

因此给任意一列分别非平稳的集合 $(S_\nu:\nu<K)$，可以同时取出避开它们的闭无界集。对每个 $\nu$ 取最小的 $\beta<\theta$，使某个 $\pi(\beta,x)$ 是避开 $S_\nu$ 的闭无界集，再将该 $\beta$ 下所有合格输出相交。上段保证交仍闭无界。由此对整列可作对角交，在 $K$ 的平稳集上每个退缩函数都有平稳的常值子集。

这一论证使用 $W'$ 内的表和 $K$ 的具体大小性质，没有把一般 ZF 中的按压引理当作无条件事实。
