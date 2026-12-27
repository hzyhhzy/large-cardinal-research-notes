# 75　把良基直极限和完整 ZF 模型放在同一套转移图里

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[64 第三节](64-virtual-targets-and-actual-bounded-maps.md) 的有界编号使某些子结构的直极限良基。这里先把编号目标本身做成一座传递 ZF 模型。再取平稳多的正规支撑，其作用模型都有一个子模型初等地通向这同一目标。下一篇将这些作用同时组织起来。

## 一　统一目标

在 [28](28-bounded-sequences.md) 的 $W'$ 中取 $d,X,H,K$ 如前。存在传递 ZF 模型 $A$ 和满射

$$
                      g:K\times X\twoheadrightarrow A
$$

满足

$$
   d,K,H\in A,\qquad V_{d+1}^A=X,\qquad
                 \Theta^A(X)=K,\qquad H^A=H .
                                                               \tag{1}
$$

还可要求 $A$ 满足 [69](69-condensation-with-a-single-action.md)、[70](70-iterated-model-lower-bound.md) 的 $\mathsf{CondAct}(d),\mathsf{SegAct}(d)$，并满足同一处没有短外图。以下取一对在 $V_L$ 中只用 $d$ 唯一定义的 $A,g$。

在 $W'$ 内取首个 $\Delta>K+\omega$ 使 $V_\Delta^{W'}$ 满足 ZF 和上述三项要求。集合模型的真值可统一检验。这样的 $\Delta$ 存在，由 69、70 对足够高封闭截段的结论。$V_\Delta^{W'}$ 正确计算 (1) 所列对象，特别是小传递集的秩小于 $K$，相应的满射检验在给定截段内已完整。

写 $V_\Delta^{W'}=B$。从

$$
                           H\cup\{H,K,d,X\}
$$

开始，在 $B$ 中取初等子结构。具体用 [30 第一节](30-hereditary-small-model.md) 的部分满射 $e:\mathrm{Ord}\times X\rightharpoonup W'$。对已纳入的有限参数和每个有见证的存在公式，取最小序数 $\alpha$，使某个 $e(\alpha,x)$ 在 $B$ 中见证该公式，把这一标签的全部合格输出都纳入。每一步单值，做 $\omega$ 步。这个过程的各集合和编号都在 $W'$ 内，$e$ 不必是 $B$ 内的一项。

具体编号从 [35](35-condensation.md) 的 $E:K\times X\twoheadrightarrow H$ 起。每次新增的值只用已有有限多个编码、公式号及一个 $X$ 输入。$K$ 内用序数配对，$X$ 内用低秩标签，任何有限步编码都可还原为一对 $(\beta,x)\in K\times X$。可把无效输入都给空集。所得子结构初等，取其传递坍缩 $A$，把编号一同坍缩为 $g$。因 $H$ 传递且每个 $\xi<K$ 都在 $H$，坍缩逐点固定 $H$ 中的对象，也固定 $H,K$ 本身，故 (1) 成立。

以上 $e,E$ 和起始参数均按固定规则取，在 $V_L$ 中由 $d$ 定义。故 $A,g$ 也有此性质。这一点使稍后的作用可以覆盖整个 $I_C$，不必对每个输入更换目标。

## 二　每个截段及其唯一转移

记 $H_\gamma=E[\gamma\times X]$，$A[\gamma]=g[\gamma\times X]$。称 $d<\gamma<K$ 可用，若它正则且

$$
     A[\gamma]\prec A,\quad d,K,H,X\in A[\gamma],\quad
     A[\gamma]\cap H=H_\gamma,\qquad
       H_\gamma\text{ 传递},\quad H_\gamma\cap\mathrm{Ord}=\gamma .
$$

令 $M_\gamma$ 为 $A[\gamma]$ 的传递坍缩，写

$$
           \mu_\gamma:M_\gamma\prec A,\qquad
           g_\gamma(\beta,x)=\mu_\gamma^{-1}(g(\beta,x))
                                   \quad(\beta<\gamma).
$$

这里 $X\subseteq A[\gamma]$，因为 $X\in H_\gamma$。由 (1) 有

$$
 \begin{gathered}
   H^{M_\gamma}=H_\gamma,\quad
      V_{d+1}^{M_\gamma}=X,\quad \Theta^{M_\gamma}(X)=\gamma,\\
          \mu_\gamma\restriction H_\gamma=\mathrm{id},\qquad
          \operatorname{crit}(\mu_\gamma)=\gamma,\qquad
          \mu_\gamma(\gamma)=K .
 \end{gathered}                                                 \tag{2}
$$

$M_\gamma$ 与 $g_\gamma$ 都属于 $H$，因为 $\gamma$ 小且 $g_\gamma$ 满射。没有把整张 $\mu_\gamma$ 算作 $H$ 成员。

对可用的 $\eta<\gamma$，由 $A[\eta]\subseteq A[\gamma]$ 得唯一满足 $\mu_\gamma l_{\eta\gamma}=\mu_\eta$ 的初等图

$$
       l_{\eta\gamma}:M_\eta\prec M_\gamma,\qquad
       l_{\eta\gamma}(g_\eta(\beta,x))=g_\gamma(\beta,x)
                                         \quad(\beta<\eta).
                                                               \tag{3}
$$

其临界点为 $\eta$，把 $\eta$ 送到 $\gamma$，在 $H_\eta$ 上恒等。各三角形交换。任取可用点的无界子集 $S\subseteq K$，均有

$$
                    \varinjlim_{\gamma\in S}(M_\gamma,l_{\eta\gamma})
                               \ \cong\ A ,
$$

因为全部 $\mu_\gamma$ 的值域之并是 $A$。因此这个初等直极限良基且满足 ZF。

## 三　真实第一种子上的正规作用

取 [63](63-full-transitive-model-towers.md) 的表码 $Z$，按 [74 末段](74-one-normal-support-for-many-actions.md) 取无参数定义的版本。对正规的第一种子 $D$，记 $\sigma=R(D),\ N_D=N,\ \iota_0=\iota$。在 $V_L$ 中

$$
                          A,g,H,K,d,X\in T_d\cap W'.
$$

这里 $T_d$ 是种子 $d$ 的生成集。用 (1) 和 $g$，得到

$$
                  A\cap T_d=g[\sigma\times X]=A[\sigma] .
$$

从左至右，对任一已在生成集中的对象取最小可用的序数标签，这个标签属于 $T_d\cap K=\sigma$。另一方向用 $X\subseteq T_d$。故 $\sigma$ 可用，并且

$$
             M_\sigma=\iota^{-1}(A),\quad
             g_\sigma=\iota^{-1}(g),\quad
             \mu_\sigma=\iota\restriction M_\sigma .
$$

注意前两式是单个对象的原像，故 $M_\sigma,g_\sigma\in N$。末式因有第二节的统一编号，整张图在 $W'$ 内也能恢复。

由 [69](69-condensation-with-a-single-action.md)，有规范作用 $\rho_D:I_D\to\mathrm{Emb}(N,N)$ 和 $\operatorname{Act}(d,N,D,\rho_D)$。任一 $a\in I_D$，$p(a)$ 固定 $d$，从而固定 $A,g$。故 $\rho_D(a)$ 固定 $M_\sigma,g_\sigma$，且

$$
         \widehat\rho_D(a)=\rho_D(a)\restriction M_\sigma
$$

给出 $\operatorname{Act}(d,M_\sigma,D,\widehat\rho_D)$。对 $M_\sigma$ 的任一标记，只需在 $N$ 中保留它。这里 $g_\sigma$ 属于 $N$，没有要求它属于自己的值域 $M_\sigma$。

## 四　平稳多点

把第三节的内部可检验要求列出。对可用 $\gamma$，要求有非主正规 $d$ 完备超滤 $C$，$R(C)=\gamma$，且

* 63 的规范商 $N_C$ 存在，$\Theta^{N_C}(X)=\gamma,\ H^{N_C}=H_\gamma$，并有 73 的代表求值 $\tau_C$ 和完整作用 $\rho_C$，满足 $\operatorname{Act}(d,N_C,C,\rho_C)$。
* $M_\gamma,g_\gamma\in N_C$，每个 $\rho_C(a)$ 都固定这两项。因此限制给出 $\operatorname{Act}(d,M_\gamma,C,\widehat\rho_C)$。

这些都是 $W'$ 中的一阶检验。第三节说明在 $\sigma$ 上有 $D$ 通过检验。由 [61 第二节](61-stationary-branching-and-avoidance.md) 满足检验的点集平稳，因为点集在 $T_d\cap W'$ 中。对每个单独指定的 $Y\in D$，加上 $Y\in C$ 后仍平稳。

下一篇在检验中加入较低各点的整套资料。借此可以对不同点的规范作用作一致的比较，且把较早的传递模型作为集合放入每个较晚的传递模型中。
