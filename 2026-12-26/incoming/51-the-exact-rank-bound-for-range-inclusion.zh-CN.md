# 51　像域包含时，保留一族序数读数的准确界限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[50](50-three-persistent-directions.zh-CN.md) 的第三种分歧可在选定 z 后再要求保留一个任意的低谓词，以及一族额外序数的像。对后者有充要条件。负向只需在 $V_d$ 上包含像域，不假设更高处存在右因子。

## 一　定理

仍在第一条方程和首跳集无界下。取 50 的 $\beta<b<d<C<T<\Gamma<\Lambda$、J 和 $\mathcal Z$，固定 $z\in\mathcal Z$。给定 $I\in V_d$ 和一组 $\eta_x<K_d$，$x\in I$。下列三项等价。

1. $\sup_{x\in I}\eta_x<K_d$。
2. 对任意 $B\subseteq V_d$，有任意高的 $a<d$，使下列图 $z'\in\mathcal Z$ 的 $z'(a)$ 共尾于 d。要求 $z'=z\circ u$，$u\in J$，$u|V_a=\mathrm{id}$，且

$$
                    z'(B)=z(B),\qquad z'(\eta_x)=z(\eta_x)
                                      \quad(x\in I).
\tag{1}
$$

3. 对任意 $B\subseteq V_d$，有一张 $V_\Gamma$ 初等自图 $z'$ 满足 (1)，固定 d，且

$$
             z'[V_d]\subseteq z[V_d],\qquad z'|V_d\ne z|V_d .
\tag{2}
$$

第二项可加强如下。任给有限组 $E_j\in\mathcal W_d$，可要求每张 u 都有 $F_u\cap d\in E_j$。成功的 a 组成的集合同时属于所有下列正规测度

$$
 \mathscr D=\{p(U):p:V_\Lambda\prec V_\Lambda,\
       \operatorname{crit}(p)=\beta,\ p(\beta)=d,\ p(T)=T,\ p(\Gamma)=\Gamma\}.
\tag{3}
$$

这些测度的比较秩在 $K_d$ 共尾。第二项还保留 50 的全部数据，包括整张 $p_z$ 和 $z(\lambda_d)$。

## 二　正向的高图

写 $a_C=i\cdot c$，$R=r\cdot a_C$。由第一条方程，

$$
       \operatorname{crit}(R)=d,\qquad R(d)=C,\qquad
       R(P_d)=P_C,\qquad R(T)=T,\quad R(\Gamma)=\Gamma.
$$

例如 $P_d=r(P_b)$，故 $R(P_d)=r(a_C(P_b))=r(P_C)=P_C$。在 d 处用 R 导出标准种子 $s_n$ 和测度 $D_n$。

若第一项成立，取 n 使所有 $\eta_x<s_{n+1}$。按 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，每个 x 都有 $f:d\to d$ 满足 $R(f)(s_n)=\eta_x$。对这批非空的代表集作小收集，得到一个 $L\in V_d$ 编号的函数族，对每个 x 至少标出一个合格的 f。小收集用 R 将 I 逐点固定，在 C 处用所有函数的逐点像同时命中，再拉回。详见 [39 第二节](39-rank-criterion-for-simultaneous-support.zh-CN.md)。把这张带标签的表、B 和 $P_d$ 的图一起编码为 $V_d$ 的一个子集。

对任一 $p(U)\in\mathscr D$，沿 p 搬运 [36 第三节](36-normalizing-the-family.zh-CN.md) 的结论，要求图定义在 $V_\Gamma$ 上并固定 T。这一低处结论可在 $V_\Lambda$ 内表述，实际证明可在更高处作。由此对 $p(U)$ 几乎所有 $a<d$，有一族临界点 a、首跳共尾于 d 的 $V_\Gamma$ 初等自图 t，固定 d、T 和上述低码，且

$$
              F_t\cap d\in E_j\quad(\text{每个 }j),\qquad
              F_t\cap d\in D_i\quad(i\le n).
$$

另要求 $a>b$ 且 $I,L\in V_a$，故 t 逐项固定被标出的全部 f。

置 $u=R(t)$。它固定每个 $s_i$，$i\le n$，特别固定 d，且在 $V_{d+1}$ 上与 t 相同。它固定 $P_C=R(P_d)$，也固定 $P_d$ 和 B。由

$$
                   u(R(f)(s_n))=R(t(f))(s_n)=R(f)(s_n)
$$

得全部指定序数都被固定。又 u 固定 C、T，故属 J。用 [50 第一节](50-three-persistent-directions.zh-CN.md) 得第二项及所述加强。第二项蕴涵第三项取 $z'(a)>z(a)$ 即可。

最后，(3) 中的比较秩共尾来自 [49 第一节](49-persistent-high-forks.zh-CN.md) 在高度 $\Lambda$ 上的结论，另把 $\Gamma$ 也列入固定的首跳高度。取该处所得的高图 w，$p=w\circ(k|V_\Lambda)$ 即合格，而 $p(U)=w(k(U))$ 的比较秩共尾于 $K_d$。

## 三　共尾序数读数决定一整列测度的像

设 $\{\eta_x:x\in I\}$ 在 $K_d$ 共尾。对每个自然数 m 令 $\delta_m$ 为其中超过 $s_{m+1}$ 的最小序数，令 $\mu_m$ 为不低于 $\delta_m$ 的第一个已实现的 d 完备超滤比较秩。以下只需存在某张该秩的超滤。

对每个 m 取所有三元组 $(A,f,H)$，满足

* $A\subseteq d$ 在比较秩 $\mu_m$ 的 d 完备超滤层内隔离一张超滤 E，即该层恰有 E 含有 A。
* $f:d\to d$ 在 E 的有序函数商中的序号为 $s_{m+1}$。
* $H\subseteq d$ 在比较秩 $s_{m+1}$ 的 d 完备超滤层内隔离 $D_m$。

每组非空。层隔离和 $\rho(E)\le\operatorname{otp}({}^dd/E)$ 见旧稿 25 第一节。三元组可用 $V_d$ 的子集编码。按第二节的小收集，对每个 m 标出非空的一批三元组，用同一个 $B\subseteq V_d$ 编码。还把每个 m 的有效标签作为独立的一行记录，空的集合截面也能恢复。

若 z 和 $z'$ 满足 (1) 并固定 d，则

$$
                  z(\delta_m)=z'(\delta_m),\qquad
                  z(\mu_m)=z'(\mu_m).
$$

由 $z(B)=z'(B)$，对同一个 m，在像中任选一个被标出的三元组。它的 A 和共同的像秩唯一给出同一张超滤。其 f 在该超滤商中的序号既等于 $z(s_{m+1})$，又等于 $z'(s_{m+1})$。因此这两个序号相同。再用其中的 H 隔离相应秩层，得到

$$
                               z(D_m)=z'(D_m) \qquad(m<\omega).
\tag{4}
$$

并未假设两图在原来的每个低标签上取值相同。两图对带有全部标签的整个 B 给出相同的像，且 m 固定，就足以在像中使用同一项。

## 四　只在低处取右因子就已矛盾

若 (2) 也成立，则

$$
                      t=(z|V_d)^{-1}\circ(z'|V_d)
$$

是非平凡的 $V_d$ 初等自图。它在序数上共尾。对任一 $Y\subseteq V_d$，

$$
                             z'(Y)=z(t^+(Y)).
\tag{5}
$$

这是因为两边在 $V_{z'(\xi)}$ 上的截段都是 $z'(Y\cap V_\xi)$，且这些秩段共尾于 d。无需将 t 作为自图延伸到 $V_{d+2}$。

由 (4)、(5)，对每个 $Y\subseteq d$ 和每个 m 都有

$$
              Y\in D_m\iff z'(Y)\in z'(D_m)
                         \iff z(t^+(Y))\in z(D_m)
                         \iff t^+(Y)\in D_m .
$$

按 39 第五节的对角论证，$F_t\cap d\in D_m$ 对全部 m 成立。这正是 [旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 排除的情形。因此第三项必推出第一项。

本篇没有在缺少像域包含时把两图分解成右因子。第三节的等式 (4) 在那种情形仍然成立，第四节则需要 (2)。

## 五　附带的支撑检验

正向还能同时保留 z 在任给有限组 $\mathcal W_d$ 超滤下的全部逆像。对其中每张 E，在第二节的有限要求中同时加入 E 和

$$
                          E_z=\{Y\subseteq d:z(Y)\in E\}.
$$

由 36 第一节，$E_z\in\mathcal W_d$。于是 $(E)_{z\circ u}=(E_z)_u=E_z$。而 $F_{z\circ u}\cap d=F_z\cap F_u\cap d$，故 $F_z\cap d$ 是否属于 E 也保持原值。
