# 全部高参数的单点检验等价于排除一种交换投影

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $H_*=L_\Theta(X_*)^P$，$H=L_\Theta(X)^M$，其余符号如 [57](57-one-coordinate-test.md)。本稿给出一个精确的二择。线性可排情形已由 57 排除。这里的 $G$ 未使用选择公理，特别不能默认任意商集可线性排序。

**定理。** 以下三件事等价。

1. 对某个 $c<\omega$，有

$$
          v_c[H_*]\cap\operatorname{ran}J_c
                   \ \supsetneq\ I_c[H] .
$$

2. 在 $G$ 中，存在一个正整数 $m$ 和一个集合函数 $f:Z^m\to Y$，使 $U=f_*Q^m$ 非主且与 $Q$ 交换。
3. 对每个充分大的 $c$，都存在某个 $u\subseteq X_*$，$u\in P$，满足

$$
             u\in v_c[H_*]\cap\operatorname{ran}J_c,\qquad
                               J_c(u)\ne u .
$$

若这些条件成立，则存在一个传递 ZF 强迫中间模型 $G\subsetneq R\subseteq M$，不添加**任何**序数集，且不满足可数选择。可以把失败见证取成 $X_*$ 的非空子集的可数序列。最后一个结论只作为条件推论，不断言已排除或实际构造了第 2 项。

## 1　不动点与值域

先有不涉及商集的等式

$$
                   \operatorname{Fix}J_c\cap H_*=I_c[H].          \tag{1}
$$

向左由首次极限迭代的固定性。向右，若 $J_c(u)=u$，则由 $J_{i+1}J_i=J_iJ_i$，所有 $i\ge c$ 都固定 $u$。从而

$$
                        I_c(u)=I_r(u)=s(u)
$$

对充分大的 $r$ 成立，$s$ 为从 $k$ 开始的下一次首次极限。末式因可取 $u=I_r(b)$，在扩张首次极限 $\widehat I_r:M[J_r]\to G$ 下，内部迭代 $I_r$ 送到 $s$。具体地，取在 $H$ 上的集合限制并对 $I_r(b)$ 这次求值施 $\widehat I_r$。相关扩张和内部迭代见 [Schlutzenberg，定理 4.2、4.4 和引理 6.4](https://arxiv.org/pdf/2006.01077)。

现在 $s|H_*=\widehat I_c(I_c|H)$，且 $I_c(u)\in\operatorname{ran}\widehat I_c$。在 $G$ 中对这两个参数求 $s|H_*$ 的唯一原像，即知 $u$ 属于 $\widehat I_c$ 值域，原像在 $H$ 中。这里 $u$ 可作 $I_c$ 的输入，因为 $P\subseteq M$。若使用的初始集合限制只取到某个足够大的共同层，直接用 $I_c(u)$ 所在的相应像层即可。

## 2　从高参数读出交换投影

设第 1 项成立，取严格差中的一个 $u$。如 57，取 $r>c$ 和 $b\in H$ 使 $u=I_r(b)$，令 $w=I_c(b)$。选 $\delta<\Theta$ 使 $b\in L_\delta(X)$，置

$$
                 \beta=I_c(\delta),\qquad T=L_\beta(X_*).
$$

取一个 $I_c$ 值域内的满射 $\varphi:X_*\to T$，用 $\delta<\Theta$ 及相对构造层的定义码。$w,u$ 和 $I_j(b)$（$c\le j\le r$）都在 $T$ 中，因 $I_j(\delta)\le\beta$。并且

$$
        v_i(\varphi)=k(\varphi),\qquad v_i(T)=k(T)\supseteq T
                                                   \quad(i\ge c).
$$

上式用 $v_i I_i=k I_i$ 及 $\varphi,T\in\operatorname{ran}I_i$。

依 57 §3 的图

$$
            \{(\varphi(t),\,k(\varphi)(z^+(t))):t\in X_*\}
$$

经单射检验并限到 $T\times T$，给出 $l_z$ 及其值域 $H_T(z)$。仍有

$$
                H_T(x_i)=v_i[H_*]\cap T,\qquad
                        q(H_T)(a)=q[T].                          \tag{2}
$$

首式因为原像若在 $H_*\setminus T$，则像不在 $v_i(T)\supseteq T$。次式因为在种子处未截断图是 $k|k(T)$，而 $k^{-1}[k(T)]=T$，又 $T\subseteq k(T)$。

令 $m=r-c$，以 $f:Z^m\to T$ 记录 $w$ 在相应 $m$ 个 $l_z$ 的升序复合下的唯一原像，失败用 $w$。$u\in\operatorname{ran}J_c$ 给 $J_c(u)=J_{c+1}(u)$。重复 57 §4 到使用线性次序之前，即得

$$
 \begin{aligned}
        f(x_i,\ldots,x_{i+m-1})&=J_c^{\circ(i-c)}u \quad(i\ge c),\\
           (Qz)\ H_T(z)&\in U,\qquad U=f_*Q^m.
 \end{aligned}
$$

故 (2) 及 [14 §2](14-prikry-commutation.md) 给 $U$ 与 $Q$ 交换。若 $U$ 主，则 57 式 (5) 使前一行最终常值，进而 $J_c(u)=u$，违 (1)。故第 2 项成立。

## 3　反向只需底集的子集

给定第 2 项。先把 $Z^m$ 平坦编码进 $X_*$，用函数值相等所给的等价类替换每个函数值。该等价关系属于 $P$，因为它可编码为 $X_*$ 的子集且 $P,G$ 对这些集合一致。类本身为 $X_*$ 的子集，可取成 $H_*$ 的成员，见 [Schlutzenberg，命题 3.1](https://arxiv.org/pdf/2006.01077#page=8)。整张关系也在 $H_*$ 内，故可取一个 $\beta<\Theta$，使全体这些类在 $T=L_\beta(X_*)$ 内。改写后的 $f$ 是 $P$ 内的函数。新推前与原推前在各自值域上同构，非主性和交换性不变。

在 $P$ 中选一张满射 $\varphi:X_*\to T$。取 $c_0$ 使 $\varphi,T,f$ 均在 $I_{c_0}$ 值域。则 (2) 对每个 $i\ge c_0$ 仍成立，因 $T\subseteq k(T)$。将 $U$ 视为 $T$ 上的超滤子。由交换性，

$$
                  q(H_T)(a)=q[T]\in q(U).
$$

故 $(Qz)\ H_T(z)\in U$。用 57 式 (5)，对每个充分晚的 $c$，

$$
                 u_c=f(x_{c+1},\ldots,x_{c+m})\in H_T(x_c).
$$

所以 $u_c\in v_c[H_*]$。它也是
$f(x_c,\ldots,x_{c+m-1})$ 在 $J_c$ 下的像。非主性给出两个相继的不交 $m$ 项块在 $Q^{2m}$ 下几乎处处有不同 $f$ 值。再由 57 式 (5)，对每个充分晚的 $c$ 有

$$
                      J_c^{\circ m}(u_c)=u_{c+m}\ne u_c .
$$

这就给出第 3 项。第 3 项由 (1) 直接给第 1 项，等价证毕。

同一论证还表明，第 1 项中的单个严格差一旦出现，就有充分晚的每个 $c$ 都在**仅由等价类组成的同一族**中出现差异。

## 4　非主投影给出强迫中间模型

用第 3 节的 $f$，令

$$
             y_j=f(x_{mj},\ldots,x_{mj+m-1}),\qquad
                             Y_0=\operatorname{ran}f .
$$

对 $Y_0$ 上的 $U$ 取 [18 §1](18-projected-generics.md) 的树 Prikry 强迫 $\mathbb T(U)$。则 $\vec y$ 是 $G$-泛型。

以下给出从一项到 $m$ 项的改动。若在 $G$ 内给定
$E:Y_0^{<\omega}\to U$，则实际列有

$$
         (\forall^\infty j)\qquad y_j\in E(\vec y|j).             \tag{3}
$$

事实上在每个 $Z$ 上的块边界前缀 $s$ 处，将下一项要求拉回为 $Q^m$ 大的块集合。对任一块内前缀，把下一点的要求取为“延长后仍有相应剩余长度的 $Q$ 积多个成功续段”。只在当前前缀已有足够多成功续段时要求这一点，失败前缀取全域。如此得到 $Z^{<\omega}\to Q$ 的一张表。一次对角交和实际序列的尾判据便得 (3)，因为每个充分晚的完整块都从合格的空块前缀出发。

为给定稠密集 $D$ 命中一棵树，依 18 的删除秩，在原 $Y_0$ 的有限列上把能作 $D$ 中条件根的点标零。只要有 $U$ 多个后继已标，便在下一阶段标上该点，直到稳定。未标点会产生整棵未标的条件树，与稠密性矛盾。把 (3) 应用于降秩要求，得任意晚的零秩前缀。取这样的长度 $j$，使 $D,f,U$ 都属于 $\operatorname{ran}\widehat I_{mj}$，在同一值域选一棵以该前缀为根的 $D$ 中的树。之后每一步树和全部先前块已在 $\operatorname{ran}\widehat I_{mk}$（$k\ge j$）。把所需后继集拉到 $Q^m$，逐项对块内剩余成功续段使用 [迭代 03 §1](../iterations/03-prikry-presentation.md) 的准确尾判据。每次下一点的要求是 $Q$ 大集，属于该位置的扩张阶段值域，因为此前用到的 $x_i$ 都在该值域内。这证明实际列通过所选的树，得泛型性。

令 $R=G[\vec y]$。它是 $M$ 内的传递 ZF 强迫扩张。由于 $U$ 非主，$\vec y\notin G$。例如对任何地面序列 $\vec t$，随时可用一个不同于对应 $t_j$ 的新点加长树根，从而稠密地保证 $\vec y\ne\vec t$。

## 5　没有任何新的序数集

$U$ 与 $Q$ 交换，故与自身交换，也有每个有限积 $U^n$ 与自身交换。由 57 的严格次序论证，在 $G$ 中对任意序数 $\gamma$，

$$
   F:Y_0^n\to\mathcal P(\gamma)
       \quad\Longrightarrow\quad F\text{ 对 }U^n\text{ 几乎处处常值}.
                                                                    \tag{4}
$$

这里按最小差异位置给 $\mathcal P(\gamma)$ 线性排序。

取 $\mathbb T(U)$ 的一个名字 $\dot B$，在所虑条件下强迫它是 $\gamma$ 的子集。对每个有限前缀 $t$，在 $G$ 定义

$$
          F(t)=\{\xi<\gamma:\text{有根为 }t\text{ 的条件强迫 }
                                         \check\xi\in\dot B\}.
$$

若一条泛型支经过某个决定 $\xi$ 的条件，那么对该条件根后的每个前缀 $t$，$F(t)$ 在 $\xi$ 处都与所决定的值一致。因为同根条件相容，且可沿所经树把根延长到 $t$。特别沿实际泛型支，$F$ 的逐点最终值为 $B$。

从任一条件的根 $s$ 出发。对每个 $n$，用 (4) 取唯一 $E_n\subseteq\gamma$ 使 $F(s^\frown t)=E_n$ 对 $U^n$ 几乎所有 $t$ 成立。此列在 $G$。可缩小原树，使每个节点 $s^\frown t$ 都满足相应等式。具体地，在长度 $j$ 的续段处，对于所有 $n>j$，同时要求下一点保留剩余 $n-j-1$ 步的成功积大性。这些要求可数个，$U$ 可数完备，故只保留相应后继仍是一棵条件树。此法给出稠密加强，不需要预设每个语句都可由原根直接决定。

于是实际支经过这样的加强。其 $B$ 是某个 $G$ 中序列 $\langle E_n:n<\omega\rangle$ 的逐点最终值，故 $B\in G$。这对所有 $\gamma$ 成立。特别 $R\ne M$，因为 $M$ 有新的可数列共尾于 $\lambda$。

在 $R$ 中考虑

$$
           \langle f^{-1}[\{y_j\}]:j<\omega\rangle .
$$

每项非空且可看作 $X_*$ 的子集。任意一列代表都可用 $G$ 内 $W$ 的良序编码为一张序数集，故若在 $R$ 内选到代表，整列必属于 $G$，这会把 $\vec y$ 送回 $G$，矛盾。可数选择因而失败。

以上二择把可能的高参数反例限制到一类投影。普通强迫扩张在无选择时未必保持可数选择，所以第 5 节本身尚不能排除第 2 项。
