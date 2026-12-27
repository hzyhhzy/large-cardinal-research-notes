# 58　低处各层的成功见证在每个种子位置都可反复取得全序型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [54](54-one-more-seed-coordinate.zh-CN.md) 至 [56](56-decreasing-real-supports-and-regular-gaps.zh-CN.md) 的固定 $\Lambda$、位置游戏及精确测度族 $\mathcal M_{a,\xi}$。这里在每张图上指定整条可数种子列。得到两个加强。第一，游戏的见证图能把低处精确成功的记录表送回它**自己的完整记录**。第二，在 56 的低处高度，单独每层的真图尽管没有共同的正规极限，却能在一族真图中反复保留任一有限前缀，并使下一项的秩有整个 $K_a$ 的序型。

## 一　指定整条记录

对封闭 $a<\Lambda$ 加 56 第四节的 $R(a)$。在低临界点图所需高度以上及所有关系表所需高度以上计算。若 F 是游戏所用的自图，临界点 a、目标 $F(a)$，定义

$$
       s_0^F=a,\qquad
       D_i^F=\{X\subseteq a:s_i^F\in F(X)\},\qquad
       s_{i+1}^F=\rho_a(D_i^F),\qquad
       t_F=\langle D_i^F:i<\omega\rangle .
$$

有 $D_0^F=U_F$。对足够高的 F，所需性质都来自 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。具体地，限制 F 到 $V_{a+\omega\cdot3}$ 即可用。原图的定义域高度可再要求超过 $a+\omega\cdot4$ 以及计算 $R(a)$ 的高度，因为见证须任意高。目标 $F(a)$ 封闭，可从这个限制上的初等性和 a 封闭推出。$R(a)$ 只用来提供上引文中的低图，参见 [40 第一节](40-seed-position-and-support.zh-CN.md)。

记 $\mathcal T_{a,\xi}$ 为所有 t，使得要求终局见证图的 $t_F=t$ 后，提问方仍无制胜策略。对不满足前提的 a 填空。则

$$
                   \mathcal M_{a,\xi}
                    =\{t(0):t\in\mathcal T_{a,\xi}\}
\tag{1}
$$

对满足前提的 a 成立。证明逐字采用 56 第一节的小收集，将分组的测度 W 换成完整的 t，并只对首项等于指定 W 的组操作即可。每一条 t 的秩小于 $a+\omega$。

## 二　一张见证图会在它自己的记录处读回成功

令 $d<\Lambda$ 满足 $R(d)$，$0<\rho<d$，$t\in\mathcal T_{d,\rho}$，$W=t(0)$。令 $\mathcal T$ 为编码在 $V_d$ 的子集中的低处表，记录 $a<d,\xi<a,u\in\mathcal T_{a,\xi}$。计算这张表要用 $\Lambda$，读表只需成员关系。

**回读断言。** 存在任意高的见证图 F，$t_F=t$，且

$$
                  (\forall \xi<\rho)\quad
                         t\in F(\mathcal T)_{d,\xi}.
\tag{2}
$$

这些图可以取成同一次成功回答的见证。

对每个满足 $R(a)$ 的封闭 $a<d$、$\xi<\min(a,\rho)$ 以及不属于 $\mathcal T_{a,\xi}$ 的可能记录 u，收集在要求记录 u 的游戏中必胜的提问策略。所有下标都属 $V_\Lambda$ 中的一个集合。按 54 第二节同时模拟，逐轮把全部问题的上确界以及过去的回答都越过。在 $a+\xi+1$ 处登记对应该长度和位置的共同失败高度界 $B^\xi_a$，用于最后一个读数小于 $b_{a+\xi}$ 的情形。无关位置填零。

以 t 指定的策略无制胜取一次成功回答，仍记问题、回答列为 $a^*,b$，最后的统一界为 $\zeta$。若 (2) 对某一固定 $\xi<\rho$ 在任意高的见证图上失败，只留这些反例。按 54 第三节取 $F_*,F$，其中 $F_*$ 使 $F_*(b)(d+\xi)$ 最小，F 高于 $F_*$ 足够多，且二者在 $\sup b$ 以下的序数上相同。仍有

$$
               F(B^\xi)(d)\le F(a^*)(d+\xi+1)<\zeta .
$$

在 54 第四节的拉回断言中，另要求较低图 G 的临界点 e 满足 $R(e)$，并要求

$$
                              t_G\notin\mathcal T_{e,\xi}.
$$

这可以在足够高的定义域中使用所给表作参数表述。搬运后取 $e=d$、$G=F_*$，由 $t_{F_*}=t\notin F(\mathcal T)_{d,\xi}$ 通过新要求。其余不等式与 54 相同。拉回的 G 超过相应 $B^\xi_e$，却给出击败所收集的该组策略的回答，矛盾。

每个 $\xi<\rho$ 的反例因此都有界。合并这些界仍低于 $\Lambda$，证得 (2)。这里没有从 $U_F=W$ 单独推出 (2)，所用的是两张图具有同一条完整记录。

## 三　同一族中的全部有限前缀

给定 $Y\subseteq a$，称 $\mathcal C\subseteq\mathcal T_{a,\xi}$ 满足以下条件，若它非空、每条记录的首项都含 Y，且对每个 $u\in\mathcal C$、$n<\omega$ 都有

$$
 \operatorname{otp}
 \{\rho_a(v(n)):v\in\mathcal C,\ v|n=u|n\}=K_a .
\tag{3}
$$

这里取的是秩值集合的序型。并未给每个值选择一张图。

**定理。** 设 d、t、W、$\rho$ 如第二节。对每个 $X\in W$，在 W 几乎所有 $a<d$，对每个 $\xi<\rho$ 取 $Y=X\cap a$ 都存在满足 (3) 的族。

取 (2) 中一张足够高的 F。固定 $\xi<\rho$，在目标处以 $F(\mathcal T)_{d,\xi}$ 内首项含 X 的全部记录为 $C_0$。此处 $F(X)\cap d=X$，且 $t\in C_0$。逐次从当前集合中删去违反 (3) 的记录，极限取交，直至稳定。全部计算可在封闭的 $V_{F(d)}$ 中作。

对每个 n 置

$$
    H_n=\{F(f)(s_n^F): f:d\to V_d\},\qquad
                 H_n\cap K_d=s_{n+1}^F .
$$

旧稿 25 给出 $V_{d+1}\subseteq H_n$。低处表中每个 $(a,\xi)$ 的整组记录都是 $V_d$ 成员，故 $F(\mathcal T)_{d,\xi}\in H_0\subseteq H_n$。由前面各秩和同层隔离，$t|n\in H_n$。又 $X\in H_n$。

若 t 首次因位置 n 被删，取第一次使这一固定前缀的当前投影序型低于 $K_d$ 的阶段。该投影及其序型均属于 $H_n$，因为只用上段参数唯一指定。于是序型严格小于 $s_{n+1}^F$。它的每个序号都在 $H_n$，故投影中的每个序数也都在 $H_n$。但该阶段 t 仍在投影所用的集合内，且 $\rho_d(t(n))=s_{n+1}^F\notin H_n$，矛盾。这个论证是 [44](44-normalized-kernel-at-all-steps.zh-CN.md) 与 [固定方程分支 95](../stronger-ranks/95-full-order-type-at-crossings.md) 两个计算的合用。

所以稳定集包含 t。把存在这样的稳定集沿 F 在 d 处读回即可。所有 $\xi<\rho$ 可同时进行，甚至在目标处对每个 $\xi$ 都是同一条 t 留下。

## 四　首项还给出一整段比较前驱

沿用第三节的 $X,\xi,F$。取目标中的最大稳定集 C。令

$$
         Z=\{\rho_d(v(0)):v\in C\},\qquad \sigma=\rho_d(W).
$$

有 $\sigma\in Z$，$\operatorname{otp}Z=K_d$。此外

$$
                       \operatorname{otp}(Z\cap\sigma)=\sigma .
\tag{4}
$$

因为 $Z\in H_0$，若 $\sigma$ 在 Z 中的序号低于 $\sigma$，就能在 $H_0$ 中用该序号读出 $\sigma$，不可能。

对任意 $B=v(0)$、$v\in C$、$\rho_d(B)<\sigma$，由同层隔离有 $B\in H_0$，可写成 $B=F(w)(d)$。于是

$$
             A\in B\iff\{a<d:A\cap a\in w(a)\}\in W .
$$

又在 W 几乎所有 a，$w(a)\in\mathcal M_{a,\xi}$，且它是第三节最大稳定集中的某条记录的首项。因每张这样的测度都由任意高的实际图给出，特别可以在高度大于 d 的一张图上求值，将所有 $a\to d$ 的函数商保序嵌入序数。故 $w(a)$ 属于 [旧稿 63 第二节](../../2026-12-25/main/63-countable-test.zh-CN.md) 中值域上界为 d 的 $\mathcal W_a$。这就证明 $B\lhd W$。这个附加核验是必要的，单有局部秩定义所用的 $a\to a$ 函数商还不够。

因而对任意 $X\in W$，不仅有上述表示的严格比较前驱含 X，它们的秩还在 $\sigma$ 以下具有整个 $\sigma$ 的序型。

## 五　最小合格 d 以下的后果

取 [56 第四节](56-decreasing-real-supports-and-regular-gaps.zh-CN.md) 的最小 d 和合格测度 E。则对每个 $X\in E$，在 E 几乎所有 $a<d$，对每个 $\xi<a$ 都有以 $Y=X\cap a$ 满足 (3) 的族。

若对一个固定 $\xi<d$ 失败于某个 $D\in E$，按 56 第一节取 $W\in\mathcal M_{d,\xi+1}$ 含 $X\cap D$，再用 (1) 取得精确记录。第三节与 $D\in W$ 冲突。最后对 $\xi$ 用 E 的正规性作对角交。

在这些低处 a，仍然没有一张正规测度能同时避开 56 的全部 $\mathcal I_{a,\xi}$。所以每一层内能反复分歧、所有位置各有一族成功图、以及与一张指定 E 的低处截面相容，这三点合在一起仍不足以保证共同的正规极限。此处低处各记录的实际见证图均属于原来的 $\Lambda$ 以下，不是搬运后才定义的一批抽象超滤。
