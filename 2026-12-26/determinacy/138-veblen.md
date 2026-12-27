# 正规测度有限支持商的 Veblen 型精确公式

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

假设 ZF、DC 和 [137](137-finite-lifts.md) 的条件，即 $D$ 为 $\kappa$ 的正规一致测度，$J(\lambda)=\operatorname{otp}({}^\kappa\lambda/D)$ 的有限迭代满足

$$
      J^n(\kappa)=\kappa^{+n},\qquad
      \operatorname{cf}(J^{n+1}(\kappa))=\kappa^+,\qquad n<\omega.
$$

这里 $\kappa^{+0}=\kappa$。例如取 AD 下的 $\kappa=\omega_1$ 和闭无界测度。下文的 $\gamma$ 先是有限支持商，下一稿再把真正可数积的整个商与它对应。

## 1. 有限支持商

对任意序数 $\theta$ 取所有形如 $(A,h)$ 的项，其中 $A\subseteq\theta$ 有限，$h:{}^{|A|}\kappa\to\kappa$。两项比较时把位置扩张到 $A\cup B$，各自按原顺序取所用位置，按 $D$ 的相应有限次有序 Fubini 积比较。有限积的抽列等式保证可以进一步扩大位置集而不改变比较。取模相等后得线序，令

$$
                   \gamma(\theta)=\text{此商的序型}.
$$

特别地

$$
                        \gamma(0)=\kappa,\qquad
                        \gamma(n)=J^n(\kappa)\quad(n<\omega).        \tag{1}
$$

空位置时仍有每个小于 $\kappa$ 的序数作为零元函数的值。有限位置时全部项都可视为同一个有限积上的函数，所以后一个等式由 137 第 3 节给出。

这是良序。若有无穷下降列，用可数选择取其项。每次相邻严格比较只涉及有限个位置。由正规测度的有限齐次化，可取一份 $D$ 大集使该比较对来自这份集合的所有严格递增元组成立。对可数多个比较取共同的大集。在所用位置的可数并上按先后填入来自该大集的严格递增值，便得到无穷下降的实际序数列。这里用的有限齐次化见 [106 第 1 节](106-visible-normal.md)，本处只有一种标签。由 DC，排除无穷下降列便得到良序。

每个点 $\xi<\gamma(\theta)$ 有唯一最小有限支持 $\operatorname{supp}_\theta(\xi)$。可以在任一给出它的项上使用 [131 第 2 节](131-initial-types.md) 的必要分量。将两种表示放到共同的有限位置集后，必要分量不因加入虚变量而改变，所以所得位置集与表示无关。对每个严格保序映射 $a:\theta\to\delta$，把项的各位置送到其像而保留函数不变，诱导一张序嵌入。它把支持精确送到该支持的像。其值域恰为支持落在 $a[\theta]$ 内的点。

特别记

$$
                  K_{\zeta,\theta}:\gamma(\theta)\to\gamma(\zeta+\theta)
$$

为由位置平移 $i\mapsto\zeta+i$ 诱导的嵌入。这样使用的是通常序数加法，左面插入一段完整的新位置。

## 2. 基例，左添一个位置

**引理。** 对任意 $\theta<\kappa$，

$$
          \gamma(1+\theta)=J(\gamma(\theta)),\qquad
          K_{1,\theta}(\xi)=J(\xi)\quad(\xi<\gamma(\theta)).          \tag{2}
$$

两个等式都要证明。仅有序型等式不会自动决定嵌入的作用。

从 $\gamma(1+\theta)$ 的一个项开始，把第一个位置补为自变量，即使函数本来不用它。令此位置取 $y<\kappa$，其余所用位置由 $1+i$ 改回 $i$，得到 $\gamma(\theta)$ 中的一个点 $p(y)$。送到 $[p]_D$。由有限积的 Fubini 等式，在每对项的共同有限位置集上，这一过程既保持又反映严格比较，故给出序嵌入。

给右边任意一点，取代表 $p:\kappa\to\gamma(\theta)$。由第 1 节，$y\mapsto\operatorname{supp}_\theta(p(y))$ 是明确定义的函数。因为 $\theta<\kappa$，所有有限位置集组成的集合可良序且基数小于 $\kappa$。故 $D$ 几乎处处这份支持是同一个有限集 $A$。在例外集上改为零即可。对每个 $y$，$p(y)$ 现由只用 $A$ 的项给出，在相应有限积商中的序号唯一。用 [137 第 3 节](137-finite-lifts.md) 同时为这 $\kappa$ 列序号选取真实的有限元函数。将 $y$ 添作第一个自变量，就得到了左边的原像。由满射性得第一个等式。

若在开头只插入一个不用的位置，则截面 $p(y)$ 恒为原来的 $\xi$。由 137 式 (4)，其在右边的序号恰为 $J(\xi)$。两个良序之间的满序同构在取序型后为恒等，故这也正是左边的序号。第二个等式得证。$\theta=0$ 时此论证就是 $Q_0=\kappa$ 和单步常值计算，不涉及任何空支持的例外约定。

## 3. 枚举共同不动点的约定

定义 $F_0=J$。对每个 $0<\nu<\kappa$，$F_\nu$ 是所有较早函数共同不动点的严格递增枚举，**从零开始编号**。即

$$
 \begin{split}
     B_\nu&=\{\delta:\forall\rho<\nu\quad F_\rho(\delta)=\delta\},\\
     F_\nu(\eta)&=\text{满足 }\lambda\in B_\nu
                   \text{ 及 }\operatorname{otp}(B_\nu\cap\lambda)=\eta
                   \text{ 的唯一 }\lambda .
 \end{split}                                                       \tag{3}
$$

这是 Veblen 型的枚举。底层 $J$ 不要求在每个极限处连续，例如 $J(\kappa)>\kappa$，故不把它称作通常意义下的正规函数。

为说明定义处处有意义，$J$ 由 137 第 4 节严格递增，在可数共尾极限处连续。已知所有较早 $F_\rho$ 有此性质时，$B_\nu$ 对严格递增 $\omega$ 列的上确界封闭。它还无界。由任意起点反复取 $\sup_{\rho<\nu}F_\rho$ 的值，每一步不减。若有一步不增加，即已同时固定。否则取 $\omega$ 步的上确界，逐个利用较早函数在此处连续，也同时固定。于是枚举 $F_\nu$ 存在，严格递增且在可数共尾的极限处连续。

这一定义可以在 ZF 内用有界表作出。给定序数界 $b$，在 $\nu<\kappa$ 的递归中，记录每个 $F_\nu$ 的图与 $b\times b$ 的交。先用较早各图确定 $B_\nu\cap b$，再在它自己的良序下从零编号。各界所得表向下相容，因为要决定 $F_\nu(\eta)=\lambda<b$，只需知道到 $\lambda$ 为止的共同不动点。这样有一份统一的公式，以上逐层无界性证明可作普通的序数归纳，无需使用真类长度的递归公理。

## 4. 精确公式

**定理。** 对所有 $\nu,\beta<\kappa$，有

$$
 \boxed{\quad
     \gamma(\omega^\nu+\beta)=F_\nu(\gamma(\beta)),\qquad
     K_{\omega^\nu,\beta}(\xi)=F_\nu(\xi)\quad(\xi<\gamma(\beta)).
        \quad}                                                      \tag{4}
$$

所有这些位置序型均小于 $\kappa$。确实，$\omega^\nu$ 以下的序数可按 Cantor 标准形用 $\nu$ 上的有限列和自然数编码。

按 $\nu$ 归纳，零步恰为 (2)。设 $\nu>0$，固定 $\beta<\kappa$，记 $\theta=\omega^\nu+\beta$。对每个 $\rho<\nu$ 有 $\omega^\rho+\theta=\theta$。由归纳假设，$\gamma(\theta)$ 自身是 $F_\rho$ 的不动点，并且在该序数以下，$F_\rho$ 的作用恰是把有限支持中的每个位置 $i$ 送到 $\omega^\rho+i$，项所用的函数不变。

于是对 $\xi<\gamma(\theta)$，

$$
       F_\rho(\xi)=\xi
        \quad\Longleftrightarrow\quad
       \forall i\in\operatorname{supp}_\theta(\xi)\quad
                                      \omega^\rho+i=i.
$$

一方面，若点被固定，最小支持也被保序地送回自身，必然逐点不动。另一方面，若全部位置不动，取只用最小支持的项即可见该点不动。由序数加法，

$$
                 \omega^\rho+i=i
                         \quad\Longleftrightarrow\quad
                              i\ge\omega^{\rho+1}.
$$

同时对所有 $\rho<\nu$ 使用这条判据，由
$\sup_{\rho<\nu}\omega^{\rho+1}=\omega^\nu$，得到

$$
        B_\nu\cap\gamma(\theta)=
          \{\xi<\gamma(\theta):
                     \operatorname{supp}_\theta(\xi)\subseteq
                                         [\omega^\nu,\theta)\}
                  =\operatorname{ran}(K_{\omega^\nu,\beta}).        \tag{5}
$$

最后一个等式由第 1 节，位置平移保序地把 $\beta$ 映到全部指定尾段。

故 $\gamma(\theta)$ 自身属于 $B_\nu$，而严格低于它的共同不动点序型正好是 $\gamma(\beta)$。按 (3) 得 (4) 的第一个等式。再由 (5)，到此初段的保序枚举正是 $K_{\omega^\nu,\beta}$，所以第二个等式也成立。归纳完成。

**直接算法。** 对 $\theta<\kappa$，以重复项展开其 Cantor 标准形

$$
            \theta=\omega^{\nu_0}+\cdots+\omega^{\nu_{m-1}},
                        \qquad \nu_0\ge\cdots\ge\nu_{m-1}.
$$

从 (4) 和 $\gamma(0)=\kappa$ 得

$$
                   \gamma(\theta)=
                     F_{\nu_0}\bigl(F_{\nu_1}(\cdots
                                  F_{\nu_{m-1}}(\kappa)\cdots)\bigr).
$$

空和给出 $\kappa$。特别地 $\gamma(\omega)=F_1(\kappa)$，$\gamma(\omega+1)=F_1(\kappa^+)$。二者不等，哪一个才对应真正的 $\omega$ 长有序积，要看上端点是否也进入支持。这是下一稿单独核对的内容。
