# 60　新增的参数可以全留在同一座有界秩段内

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[59](59-fixed-parameter-actual-rank-splitting.zh-CN.md) 中每次增加一个参数，都要取它高于此前的失败高度。本篇用首个幂集方程将所有临时高点预先固定为同一列，实际新增的参数总是来自同一张图在首个幂集上的像。用来检验新增条件的图只须各自满足任意指定的有限段，不要求一张图固定整列。

## 一　预先固定所有高点

设 $d<b<\Lambda$ 封闭，$R(d)$ 如 [56](56-decreasing-real-supports-and-regular-gaps.zh-CN.md)。给定 $j:V_\Lambda\prec V_\Lambda$，临界点 d，及

$$
       k:V_{d+1}\prec V_{b+1},\qquad
       \operatorname{crit}(k)=d,\qquad
                  j(k(Y))=k(Y)\quad(Y\subseteq V_d).
\tag{1}
$$

特别地 $j(b)=b$。首跳族下取充分晚的固定首跳 $\Lambda$ 及其中两张适当的更早图即可。

取 $\chi=b+\omega$。递归选一列严格递增的 j 固定序数 $\eta_n<\Lambda$，全部超过 $\chi$，使得对**所有** $z\in V_\chi$ 同时有

$$
              \eta_n>b((z,\langle\eta_i:i<n\rangle)).
\tag{2}
$$

这里 $b(\cdot)$ 是 59 中的失败高度界，与本篇的常数 b 不同。取最小可行界再用 $\Lambda$ 封闭和 j 固定点无界就能选定整列。写 $z_n=(z,\langle\eta_i:i<n\rangle)$。

沿用 59 的 $\mathcal R_a$，并记

$$
                     \mathcal M_a(z)=\bigcap_{n<\omega}\mathcal R_a(z_n).
$$

每张 $W\in\mathcal M_a(z)$ 在每个 n 都由任意高的图直接导出。不同 n 的图可以不同，除了首项 W，不预定共同的后续记录。在 $a=d$ 且 $j(z)=z$ 时，$U_j\in\mathcal M_d(z)$。

## 二　同一张低处表既控制搬运又给出下界

给定 $z\in V_\chi$ 且 $j(z)=z$，编成低处表

$$
           Q_z(a,n)=\mathcal R_a(z_n)\quad(a<d,\ n<\omega),
           \qquad Q_z\subseteq V_d .
$$

使用固定的关系码，非相应封闭点或不满足 $R(a)$ 处填空。令

$$
        z'=(z,k(Q_z)),\qquad D_z=\bigcap_{n<\omega}j(Q_z)(d,n).
$$

于是 $z'\in V_\chi$ 且 $j(z')=z'$。

**定理。** 有

$$
               \boxed{\quad
                  \mathcal M_d(z')\subseteq D_z\subseteq\mathcal M_d(z).
                         \quad}
\tag{3}
$$

对任意 $W\in\mathcal M_d(z')$、$X\in W$ 及 $\sigma=\rho_d(W)$，集合

$$
                       Z=\{\rho_d(B):B\in D_z,\ X\in B\}
$$

满足

$$
               \operatorname{otp} Z=K_d,\qquad
               \operatorname{otp}(Z\cap\sigma)=\sigma .
\tag{4}
$$

特别是

$$
       m(z)=\min\{\rho_d(B):B\in\mathcal M_d(z)\}
                  \quad\text{满足}\quad m(z)<m(z')<\rho_d(U_j).
\tag{5}
$$

证明 (3) 的第一项。固定 n，取任意高 F，首项 W，固定 $z,k(Q_z)$ 及 $\eta_i$ 对每个 $i\le n$。先取一张较低的同类图 $F_*$，仍使高度超过 $\eta_n$。按 59 第二节的反射，若 $W\notin F(Q_z)(d,n)$，就由 $F_*$ 拉回在应当失败的一组中超过 $\eta_n$ 的见证，违反 (2)。这里仅按首项测度分组即可，因为未按整条记录出现的任何高度界也可统一越过。若要明确，可在 (2) 同时加入按首项分组未成功者的最小高度界。

又因 $k(Q_z)\cap V_d=Q_z$，有

$$
          F(Q_z)=k(Q_z)\cap V_{F(d)},\qquad
          j(Q_z)=k(Q_z)\cap V_{j(d)} .
$$

两处在 d 的整行相同，所以 $W\in j(Q_z)(d,n)$。所有 n 均成立，得到第一项。

后一包含用 59 第三节的反向搬运。固定 n，对于每个 $\gamma<\Lambda$，在 $a<d$ 及 $B\in Q_z(a,n)$ 的全部下标上，可同时保证有高度超过 $\gamma$ 的图固定 $z_n$ 并导出 B。取各处见证的最小高度的共同上界。将 j 限制到高于该界的固定极限高度，搬运这个有界断言。在 d 处得到 $j(Q_z)(d,n)$ 中的每张测度都在 $\mathcal R_d(z_n)$。对每个 n 这样做就得第二项。此处用到了 $j(z_n)=z_n$。

证明 (4) 时只取一张足够高的 F，首项 W，固定 $z'$，不必同时固定整列高点。它仍有

$$
                         D_z=\bigcap_n F(Q_z)(d,n).
$$

所以 $D_z,Z$ 都在 F 的首个种子包 $H_0$，并有 $H_0\cap K_d=\sigma\in Z$。若 $\operatorname{otp} Z<K_d$，这个序型就是 $H_0$ 中小于 $\sigma$ 的序数，各序号也都在 $H_0$，于是 Z 每一项都低于 $\sigma$，矛盾。同理 $\sigma$ 在 Z 中的序号不可能小于 $\sigma$。这证明 (4)。取最低秩的 W 得第一个严格不等式，再把 z 换成 $z'$ 一次得到 (5) 的第二个。

## 三　确实有低处表项发生改变

令 $U=U_j$。有

$$
               \{a<d:\mathcal M_a(z')\subsetneq\mathcal M_a(z)\}
                            \in U .
\tag{6}
$$

逐点包含由 $z'=(z,k(Q_z))$ 直接给出，低临界点可以从有序对中读出 z。若两表在 U 下相同，则在 j 的种子 d 处 $D_z=D_{z'}$。取 $D_z$ 中一张最低秩测度 B。由 (3) 有 $B\in D_{z'}\subseteq\mathcal M_d(z')$。将 (4) 用于 $W=B$ 即得到 $D_z$ 中更低秩的测度，矛盾。

所得 (6) 的严格性发生在 U 大集上，且这里的单个继承步有处处包含。此后若把很长的一族参数合为一个关系码，不能自动沿用最后这项处处包含。

## 四　可用一个低参数合并任意给定的低标签族

若 $J\subseteq V_d$，已给 $(X_i\subseteq V_d:i\in J)$，则可把全部关系和有效下标编为 $X\subseteq V_d$。任何临界点 d 的图固定 $k(X)$ 时，都逐项固定 $k(X_i)$。因为 $i\in V_d$，在 k 及该图下都固定，取相应截面即可。因而在 d 处可同时保留以 $V_d$ 为下标的上述要求，甚至 $J$ 无界于 $V_d$ 也可以。固定任意 $z$ 后把它与 $k(X)$ 配对亦可。

低处临界点 a 只能由这条理由保证指标准确到 $i\in V_a$。故对任一固定 i 可以得到尾段包含，不能据此把所有合并过的低处表作成一条处处下降链。若误作后一推理，就会把每次 (6) 中删去的低处元素当作互不复用的标签，并由此错误得到对 (1) 的反证。

## 五　有界参数所能逼近的准确秩范围

取 $z=k(Y)$ 遍历全部 $Y\subseteq V_d$，则

$$
                   \sup_{Y\subseteq V_d}m(k(Y))=\rho_d(U).
\tag{7}
$$

上界由 (5)。给定 $\gamma<\rho_d(U)$，选 $f:d\to d$ 使 $j(f)(d)=\gamma$。将其函数图记为 Y。每张临界点 d、固定 $k(Y)$ 的图 F 都有 $F(f)(d)=\gamma$，因为两图在 d 处读到同一个截段。故 $\gamma$ 在 F 的首个种子包中，又小于 $K_d$，于是 $\rho_d(U_F)>\gamma$。这证明 (7)。

式 (7) 解释了为何在有界的参数秩内已经可以出现很长的升高过程。(5)、(6) 进一步给出了只用实际游戏前后的测度表即可作的继承步骤，未从这些步骤推出真正超出 $\rho_d(U)$ 的上升列。
