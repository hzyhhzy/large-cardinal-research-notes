# 37　只有首个幂集方程也能反复作联合响应

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇把 [36](36-normalizing-the-family.zh-CN.md) 用在中间高度，得到 [固定方程分支 03](../stronger-ranks/03-joint-lifts.md) 的带共同支撑加强。可指定任意有限组上层超滤，且有同一张真正外图的测度控制几乎所有可取的中间高度。依旧只要一次无界首跳族和第一条方程。

## 一　局部递归断言

对封闭的 d 及其上的非主正规 d 完备测度 B，定义 $\Phi_\xi(d,B)$，$\xi$ 为序数。$\Phi_0$ 只要求这里的基本条件。$\Phi_\xi$ 要求对每个 $\nu<\xi$、每个 $A\subseteq V_d$ 及每个有限组 $D_j\in\mathcal W_d$，在 B 几乎所有 $a<d$ 处有以下见证。

* 有初等图 $p:V_{a+\omega\cdot2}\to V_{d+\omega\cdot2}$，临界点 a，$p(a)=d$，$p(A\cap V_a)=A$。写 $B_p=\{X\subseteq a:a\in p(X)\}$。
* 对每个 $\eta<d$，有初等自图 $k:V_{d+\omega}\to V_{d+\omega}$，临界点 a，$\eta<k(a)<d$，$k(d)=d$，且 $k(p(X))=p(X)$ 对所有 $X\subseteq V_a$ 同时成立。每个 $F_k=\{\gamma<d:k(\gamma)=\gamma\}$ 都属于所给全部 $D_j$。对其中 d 完备的 $D_j$，还要求 $k(D_j)=D_j$。
* $\Phi_\nu(a,B_p)$ 成立。

此递归只引用较小的级数。在给定 d 及 $\xi\le d$ 时，全部较低级数与较低高度的真假表是集合，可用通常集合递归构造。对 $\mathcal W_d$ 的判断仅涉及低秩函数商的良序性，递归断言本身不必放入那些比较秩的实际序数值。高于 d 的任一足够大的封闭秩段均能正确判断。

## 二　可达级数

**定理。** 在 [29](29-true-cofinal-forks.zh-CN.md) 记号下有

$$
                           \Phi_\beta(\beta,U).
\tag{1}
$$

归纳设 $\nu<\beta$ 且 $\Phi_\nu(\beta,U)$ 已知。固定低处 A 及有限组 $D_j$。取 S 中足够高的 $b=i(\beta)<d'<C=c(\beta)<T<\Gamma$，使 36 的各项操作有足够余量。先对全部 $i(D_j)$ 作 36 的共同平移。对其中 $\beta$ 完备的 $D_j$，预先取 n 使 $\rho_\beta(D_j)<s_{n+1}^\beta$，在同一次平移中再指定 $D^b_0,\ldots,D^b_n$。取 36 第四节的 $q_h$，并写

$$
             g=\ell(\beta),\qquad p'=\ell(i|V_{\beta+\omega\cdot2}).
$$

这些 $q_h$ 固定每个 $p'(X)$，因为它们和 $t_h$ 在 $V_{b+1}$ 上相同。还固定 b，首跳从 g 共尾于 b，且 $F_{q_h}\cap b$ 属于全部 $i(D_j)$。对所指完备超滤，$q_h$ 固定相应的 $i(\rho_\beta(D_j))$，故逐项固定 $i(D_j)$。限制到 $V_{b+\omega}$ 即可。

又 $p'(\ell(A))=\ell(i(A))=i(A)$。因 $p'$ 逐点固定 $V_g$，有 $\ell(A)=i(A)\cap V_g$。并且 $B_{p'}=\ell(U)$，故由 $\ell(\nu)=\nu$ 及归纳假设，有 $\Phi_\nu(g,B_{p'})$。所有这些见证证明 g 在低处成功点集合 L 的 i 像中。用 $i(\nu)=\nu$ 及 36 的式 (3)，得 $L\in U$。这对所有 $\nu<\beta$ 都成立，证明 (1)。

即使取 $\xi=\beta$，要求仍然是对每个 $\nu<\beta$ 分别回答。若一概要求下一点继续满足以自身高度为级数的整个同一断言，就会有最小高度问题。

## 三　联合响应及支撑

设 $\Phi_2(d,B)$。给定 $A\subseteq V_d$ 和有限组 $D_j\in\mathcal W_d$，对 B 几乎所有 a 取第一节的 $p$，使 $\Phi_1(a,B_p)$。在 a 上定义

$$
                    E_j=\{Y\subseteq a:p(Y)\in D_j\}.
$$

每个 $E_j\in\mathcal W_a$，因为 $[f]\mapsto[p(f)]_{D_j}$ 保序。这里可能丢掉完备性，第一节允许整个 $\mathcal W_a$ 正是为了这一步。

在 a 处取所有临界点小于 a、固定 a 及 $A\cap V_a$ 的 $V_{a+\omega}$ 初等自图 t，要求 $F_t\cap a$ 属于 $B_p$ 和所有 $E_j$。令

$$
                 \mathcal J=\{p(t|V_a): t\text{ 满足上述要求}\}.
$$

该族中每个 $j=p(t|V_a)$ 固定 a，因 $F_t\cap a\in B_p$。它在 $V_a$ 上等于 t，并保持 A 为谓词。由

$$
                        F_j=p(F_t\cap a)
$$

又有 $F_j\in D_j$ 对所给的每张测度成立，这里等式右侧的结果同时属于给定的整个有限组。

对任给 $Y\subseteq V_a$，在 $\Phi_1(a,B_p)$ 中把 $A\cap V_a,Y$ 编为一项，指定上述 $B_p$ 和全部 $E_j$。因此对 $B_p$ 几乎所有 $\kappa<a$，可取临界点均为 $\kappa$、首跳共尾于 a 的这类 t，且 $t(Y)=Y$。其对应的 j 也固定 Y，因为固定 a 并在 $V_a$ 上等于 t。

第一节的每张高图 k 逐项固定 $\mathcal J$ 的图，因为 $t|V_a\subseteq V_a$。于是

$$
                   (k|V_d)\cdot j=j\qquad(j\in\mathcal J).
$$

这就是 03 的整个联合响应。高、低图都由同一批 $D_j$ 支撑。特别地可指定 $D_0=B=U$。中间点 a 的合格性为 B 大，下一临界点的合格性为 $B_p$ 大。对于有限个更低层次可继续取上一节的更高 $\nu$，逐级加入刚才的拉回超滤，沿复合回到顶层时保留全部已指定的支撑。

## 四　与一张外图的精确要求

第一节让上方的 $D_j$ 在 p 确定前给出。虽可指定 $D_0=B$，却未证明 $B=p(B_p)$，也没有把依赖于最终 p 的 $p(B_p)$ 添加进这次响应的有限组。这一点正是与 [固定方程分支 04](../stronger-ranks/04-one-power-set.md) 的差别。
