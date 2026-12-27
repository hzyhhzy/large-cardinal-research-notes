# 89　高低两张超滤在模型中同时反射到带超滤的样本

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[88](88-regularity-and-a-weakly-normal-ultrafilter-in-the-stable-model.zh-CN.md) 的条件，要求 $c<k$。本篇把其中的驻集反射加强为对有超滤见证的样本的精确求和。用 W 内的函数给每个样本预先指定一张局部超滤会导致矛盾，所以这里保留样本本身携带的超滤。

## 一　序数种子给出的每一张局部表都在 W

先记一个通用事实。设 $r:V_d\prec V_d$，$\lambda<d$ 为无限序数，$\gamma<r(\lambda)$。则

$$
          B=\{X\subseteq\lambda:\gamma\in r(X)\}
                  \quad\text{属于 }E=\bigcup_i\operatorname{Fix}(q_i).
\tag{1}
$$

因此 $B\cap W\in W$。这里 r 无须是给出 W 的 q 或任一尾图。

使用[旧稿 93 第二节](../../2026-12-25/main/93-product-rank.zh-CN.md) 的变宽乘积。为说明任意 $\lambda$ 处的适用性，写

$$
       P_\xi=\prod_{\eta<\xi}\theta_\eta,\qquad
       \theta_\xi=\Theta(P_\xi),
$$

其中 $\Theta(Y)$ 是不能成为 Y 子集的满射像的最小序数。在 $V_d$ 内递归至 $\lambda$ 即可，所有所需对象都在其中。此处不要求乘积宽度低于 $\lambda$，只需整个计算在 d 内完成。$P_\lambda/B$ 的逐点商序由 $[f]\mapsto r(f)(\gamma)$ 保序嵌入序数，故可取其序型 R。

若 $s:V_d\prec V_d$ 固定 $\lambda$ 且 $s(B)\ne B$，则 $T=\{\xi<\lambda:s(\xi)>\xi\}\in s(B)$。在 T 上令

$$
   C_\xi=\{s(g)(\xi):g\in P_\xi\},\qquad
   \ell(\xi)=\operatorname{otp}(C_\xi)<\theta_\xi,\qquad
   F_f(\xi)=\operatorname{otp}(C_\xi\cap s(f)(\xi)).
$$

在别处填零。由于 $s(f)(\xi)=s(f\restriction\xi)(\xi)\in C_\xi$，此变换把前一个商序保序嵌入 $P_\lambda/s(B)$，所有像严格低于 $[\ell]$。因此 $R<s(R)$。取 $s=q_i$ 充分晚使其固定 $\lambda,R$，便得 (1)。最后 $q_i$ 保持 W 作谓词，而 $B\cap W$ 的每个元素都在 W，故该限制本身也在 W。有限个序数坐标的乘积可用规范的序数良序编号，所以同一结论适用。

## 二　局部的联合分布

对每个 i 取

$$
     H_i=\{Z\in\mathcal P^W(c_i\times k_i):
                               (c_i,k_i)\in q_i(Z)\}.
\tag{2}
$$

由第一节 $H_i\in W$。令 $U_i,D_i$ 为其两个投影。于是 W 认为

* $H_i$ 是 $c_i$ 完备超滤，$U_i$ 是 $c_i$ 上正规测度，$D_i$ 是 $k_i$ 上均匀弱正规超滤。$D_i$ 包含 W 的所有 club。
* $H_i$ 在第一坐标处具有下述更强的正规性。若 W 表 $B(x,y)$ 在 $H_i$ 几乎处处给出 $V_x^W$ 的非空子集，则存在 $z\in V_{c_i}^W$，使 $z\in B(x,y)$ 在 $H_i$ 几乎处处成立。
* 对 W 中在 $H_i$ 几乎处处取值小于 y 的序数函数，有一个小于 $k_i$ 的固定界在 $H_i$ 几乎处处严格超过其值。

这些结论直接在种子上检验。例如第二条在 $q_i(B)(c_i,k_i)$ 中任取 z，由临界点知 $q_i(z)=z$。第三条在种子所给值和 $k_i$ 之间取 $q_i$ 固定点。对任一 W 中的 $k_i$ 上 club C，$q_i[C]$ 共尾于 $k_i$，所以 $k_i\in q_i(C)$。完备性只用 $q_i$ 逐点固定 $c_i$ 以下的序数。

各 $H_i$ 由同一个搬运关系联系起来，

$$
                    q_j(H_i)=H_{i+1}\qquad(j\le i).
\tag{3}
$$

因为 $q_j$ 保持 W，送 $q_i$ 的所需有界图段到下一项，且同时送 $c_i,k_i$ 到下一项。

## 三　整张带见证的样本超滤

在 W 中取样本空间

$$
\mathcal S=\{(x,y,H): x<\delta,\ y<K,\ x<y,\ x,y\text{ 不可数正则},
       \ H\text{ 是 }x\times y\text{ 上满足第二节各项的超滤}\}.
$$

取超滤

$$
         \widehat M=\{A\in\mathcal P^W(\mathcal S):
                        (c_i,k_i,H_i)\in A\text{ 对充分大的 i 成立}\}.
$$

由 (3)，它被每个 $q_j$ 固定，故属于 W。和 88 一样，$\widehat M$ 是 $\delta$ 完备的，向前两个坐标投影正是 M，且具有以 x 为界的多值正规性和以 y 为界的弱正规性。多值情形只要先固定整个 W 表，在第 i 个样本取一项 $z\in V_{c_i}$，再沿 $q_i$ 搬运。不必对各样本同时选择。

在 W 内有精确等式

$$
 \boxed{\quad
   Z\in M\quad\Longleftrightarrow\quad
     \{(x,y,H):Z\cap(x\times y)\in H\}\in\widehat M .
 \quad}
\tag{4}
$$

对固定的 $Z\in\mathcal P^W(\delta\times K)$，取 i 充分晚令 $q_i(Z)=Z$。此时

$$
 (c_i,k_i)\in Z
    \quad\Longleftrightarrow\quad
 (c_i,k_i)\in q_i(Z\cap(c_i\times k_i))
    \quad\Longleftrightarrow\quad
 Z\cap(c_i\times k_i)\in H_i .
$$

这就给出 (4)。取投影便有

$$
 U=\widehat M\text{-}\sum_{(x,y,H)}\operatorname{pr}_0(H),\qquad
 D=\widehat M\text{-}\sum_{(x,y,H)}\operatorname{pr}_1(H).
\tag{5}
$$

式中局部超滤检验全局集合时总是先与其本身的底集相交。

所以 U 几乎所有点都是承载正规测度的基数。D 几乎所有点都承载一张均匀弱正规且含所有 club 的超滤。对任意 $A\in D$，甚至可要求局部超滤含 $A\cap y$。其完备度下界在 $\delta$ 内任意给高，每次仍是 D 几乎处处。所有这些同时成立的精确表达是 (4)、(5)，不用选择一张以各 y 为下标的超滤表。

## 四　不可由坐标预先指定局部见证

若 W 内有按 $x,y$ 预先给定的局部超滤 $F(x,y)$，使得将 (4) 右边换成

$$
        \{(x,y):Z\cap(x\times y)\in F(x,y)\}\in M
$$

仍对所有 Z 等价，则按第一坐标递归定义

$$
             (x,y)\in A\quad\Longleftrightarrow\quad
                     A\cap(x\times y)\notin F(x,y).
$$

每步只用此前各行，因此给出 W 中的集合 A。代入即得 $A\in M\iff A\notin M$。故连用任意预定判定表替换见证的办法都不行。对两个单独投影也有相应的一元结论。

更强地，在 W 中任给一张表 $F(x,y,z)$，在 $\widehat M$ 几乎处处都有

$$
                        H\notin\{F(x,y,z):z\in V_x^W\}.
\tag{6}
$$

否则多值正规性给出同一个 z，在 $\widehat M$ 几乎处处 $F(x,y,z)=H$，于是按此前的办法把 (4) 写成二坐标的预定表，矛盾。表只部分定义时把无效输入另作标记即可。第一投影的局部见证也不能由 $x,z$ 预报，第二投影的局部见证不能由 $y,z$ 预报，均限于 $z\in V_x^W$。

这是在一座传递模型内得到的带局部超滤的反射。它没有把 $\widehat M$ 投影成以坐标为底、每处配一张固定局部超滤的迭代。比较[76](76-one-measure-on-all-responding-families.zh-CN.md)和[77](77-every-prefix-splits-and-forbids-disintegration.zh-CN.md)的支撑族取样，那里由一族实际入射给出样本，这里只用同一张 q 的两列序数和真种子的比较秩。
