# 两种有界支撑的联合检验

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [58](58-exact-bounded-intersection.md)、[90](90-coordinate-bases.md)、[93](93-first-missing-coordinate.md)。以下支撑不同于 [极限模型 60](../limit-models/60-paired-supports.md) 的普通初等值域检验。给 $z\in X_*$，定义

$$
    F(z)=\{i:z\notin K[\omega\setminus\{i\}]\},\qquad
    V(z)=\{i:z\notin B(x_i)\}.
$$

于是

$$
      z\in K[A]\iff F(z)\subseteq A,\qquad
      z\in R_D\iff V(z)\cap D=\varnothing.                         \tag{1}
$$

两种支撑都有限。记 $r(z)$ 为使 $F(z)\subseteq[0,r)$ 的最小 $r$。

**结论。** 若 $r=r(z)>0$，则

$$
           F(z)\cup V(z)=[0,r),\qquad
                \max F(z)=\max V(z)=r-1 .                         \tag{2}
$$

若 $r=0$，两种支撑都空，等价于 $z\in R_\omega$。所有满足这些条件的有限对都能实现。又对严格递增 $f:\omega\to\omega$，

$$
 \begin{aligned}
     F(\Pi_f z)&=f[F(z)],\\
     V(\Pi_f z)&=f[V(z)]\cup\big([0,r(\Pi_f z))\setminus f[\omega]\big).
 \end{aligned}                                                       \tag{3}
$$

与普通值域判据相比，任意 $y\in Y$ 在这里的两种支撑均空，包括 $\kappa_j$ 等会被若干移位移动的点。

## 1. 组合限制

$K[[0,r)]=R_{[r,\infty)}$ 由 90 §2，故 $r$ 同样是 $V(z)$ 的最小严格上界。若 $i$ 同时不在两种支撑，则由 93 式 (3)，$z\in K[[0,i)]$，故 $r\le i$。这给 (2)。两种支撑在平坦有限元组上按各自的并计算，因为所有用于检验的结构都初等于 $X_*$，编解码唯一。

对于 $i\notin D$，置 $h_i=g_{D\cap i}(x_i)$，有

$$
           F(h_i)=(D\cap i)\cup\{i\},\qquad
           V(h_i)=[0,i]\setminus D .                              \tag{4}
$$

确实 $h_i$ 由这些 $x$ 低图算出，故 $F(h_i)\subseteq(D\cap i)\cup\{i\}$。反读唯一原像说明 $i\in F(h_i)$，因为 $x_i$ 的 $F$ 支撑为单点，而所有此前所用的低图都在 $K[\omega\setminus\{i\}]$ 里。又 $h_i\in R_{D\cap i}$，由它在 $g_{D\cap i}$ 的值域内。因此 (2) 迫使每个 $j\in D\cap i$ 都在 $F(h_i)$，其余 $j<i$ 都在 $V(h_i)$。这就给出 (4)。

给任意合法对 $(F,V)$，$r>0$，在 (4) 取 $i=r-1$，$D=[0,i]\setminus V$。对每个 $j\in(F\cap V)\setminus\{i\}$ 再加一个 (4) 的分量，末位为 $j$，同一个 $D$。这些分量的支撑并正是 $(F,V)$。空对取空集即可。

## 2. 一次删除

先对 $y\in X$ 检验 $B(i_j)$，$i_j=J_j|V_\lambda$。用 $\sigma_l$ 跳过 $l$。有

$$
       J_l(y)\in B(i_{\sigma_l(j)})\iff y\in B(i_j).
                                                                    \tag{5}
$$

当 $l\le j$，$J_l(i_j)=i_{j+1}$，直接用初等性。若 $j<l$，则由 [89 式 (4)](89-sparse-bounded-bases.md) 和 [57 式 (4)](57-i1-bounded-ultrapower.md)，

$$
      B(i_l)\cap B(i_j)=B(i_l\circ i_j)
                       =B(i_l)\cap B(i_l\cdot i_j).
$$

$J_l(y)$ 在 $B(i_l)$ 中，对 $i_l\cdot i_j=J_l(i_j)$ 的检验仍可沿 $J_l$ 反映，得 (5)。另有 $J_l(y)\in B(i_l)$。

现在给定 $z\in X_*$，取 $s>j,l$ 足够大使 $z=I_s(y)$。则

$$
              J_l(z)=I_{s+1}(J_l(y))
$$

由 [极限模型 26 式 (3)](../limit-models/26-different-grounds.md)。用 93 §3 的首个原像检验在两个高度读回 (5)，就得到 $F(J_l z)=\sigma_l[F(z)]$，其中 $l$ 处另用 $J_l(y)\in B(i_l)$。对 $V$，$J_l$ 把 $x_j$ 送到 $x_{\sigma_l(j)}$，故被命中的位置按 $\sigma_l$ 重排。未命中的 $l$ 由 (2) 的并及上界判定。合并即得 (3) 的单次删除情形。

对有限删除复合重复上述证明。一般 $f$ 在每个 $z\in X_*$ 的作用是充分长有限前缀的稳定值，见 [05 §2](05-sparse-iteration.md)。所需 $F,V$ 的源支撑也都有限，前缀取到足够大即可得 (3)。

## 3. 任意两类约束

给 $A,D\subseteq\omega$，记 $e=\min(D\setminus A)$，若差为空则取 $e=\omega$。由 (2)，

$$
             K[A]\cap R_D=K[A\cap e]\cap R_{D\cap e}.             \tag{6}
$$

若 $e<\omega$，一方面 $e$ 不在两种支撑，另一方面凡 $r(z)\le e$ 时全部 $\ge e$ 的检验自动成立。故只须分析 $D\subseteq A$。

令 $\langle U\rangle$ 表示把 $U\subseteq X_*$ 与全部 $Y$ 参数放入 $X_*$，在各个一阶可定义单值运算下取闭包，约定同 [79](79-hull-support.md)。则

$$
         K[A]\cap R_D=
            \left\langle R_\omega\cup
                \{g_{D\cap i}(x_i):i\in A\setminus D\}\right\rangle
                                 \quad(D\subseteq A).              \tag{7}
$$

先注意

$$
                      K[A]=\langle R_\omega\cup\{x_i:i\in A\}\rangle .
$$

向右用 90 式 (5)，每个元素可从 $R_\omega$ 的一个成员沿某个 $g_F$ 反读，$F\subseteq A$ 有限。向左由初等性。又 (4) 已给 (7) 右边的每个生成元通过两项检验。

先设 $D\subseteq A$ 都有限。$p=g_D$ 的低图在 $K[A]$ 里，而 $B(p)=R_D$，故 57 式 (3) 给出

$$
                  K[A]\cap R_D=[p^+[K[A]]]_Y .
$$

令 $k$ 在低图计算中表示 $k|Y$。有 $p^+[R_\omega]\subseteq R_\omega$。事实上每一 $x_j$ 对 $I_0[X]$ 的作用与 $k$ 相同，且 $k[I_0[X]]\subseteq I_0[X]$，因为 $k I_0=I_0 J$。对有界参数的求值只须再用 $x_j[Y]\subseteq Y$。

对 $i\in A$，写 $d=|D\cap i|$，$s=|D\setminus(i+1)|$，$k_0=k$、$k_{l+1}=k_l\cdot k_l$。则

$$
             p^+(x_i)=
             \begin{cases}
              k_d^{\circ s}(g_{D\cap i}(x_i))& i\notin D,\\
              k_{d+1}^{\circ s}(k_d)& i\in D .
             \end{cases}                                         \tag{8}
$$

每个较晚的 $x_j$ 在 $x_i$ 上与 $k$ 一致，连续作用 $s$ 次得 $k^{\circ s}(x_i)$，用 $x_j\cdot k=k\cdot k$。若 $i\in D$，再作用 $x_i$，用 $x_i\cdot x_i=k$ 及 $x_i\cdot k=k_1$。最后作用 $g_{D\cap i}$，将 $k_l$ 变为 $k_{d+l}$。这给 (8)。$k$ 在 $R_\omega$ 中，因为它是 $I_0(i_0)$。故 $p^+$ 对全部生成元的像都在 (7) 右侧，因 $p^+$ 初等，它对由生成元作单值定义的元素的像也都在其中。最后对 $Y$ 取值仍在右侧。这就给出有限情形。

一般 $z\in K[A]\cap R_D$ 只须取足够大 $n$ 使 $F(z)\subset n$。对 $A\cap n,D\cap n$ 作有限计算，所有所用的生成元也在 (7) 右侧。故得 (7)。
