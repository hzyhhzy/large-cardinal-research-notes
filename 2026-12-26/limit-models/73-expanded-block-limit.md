# 全扩张上的块映射与变高度的直极限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [71](71-shifted-measures.md)、[72](72-block-embeddings.md)。仍用非降的 $d_i$，$\delta=\sup_i d_i\le\omega$。本稿不需要任意新底板上的提升唯一性。

**定理。** [72 式 (1)](72-block-embeddings.md) 的 $H:M\to R$ 能扩为

$$
               \widehat H:N\longrightarrow
                         L(X^{\vec S},\langle w_i:i<\omega\rangle)
                              \ \subseteq N,
            \qquad \widehat H(v_i)=w_i .
                                                                    \tag{1}
$$

这里 $w_i$ 是 $H_*^{(\delta)}=L_\Theta(X_*^{(\delta)})^{P_\delta}$ 的真图，低码正是 $y_i$，$w_i\cdot w_i=k_\delta$。该目标由自己的适当见证 $\widehat H(J)$ 在 $R$ 上生成。因此 $R=L(X^{\vec S})$ 在 $\lambda_\delta$ 处带有一张 $N$ 内可取的真见证，且其首次极限的纯底模和扩张底模正是 $P_\delta,G_\delta$。特别在 $\delta=\omega$ 时，整条临界列 $\langle\rho_i:i<\omega\rangle$ 共尾于 $\lambda_*$，底集为 $(V_{\lambda_*+1})^R$。

## 1　一段有限普通复合的作用

沿用 [63](63-finite-range-division.md) 在原始 $J$ 生成的代数中的记号。固定 $a,d<\omega,\ s=a+d+1$，令

$$
                      T=C_{[a,s-1)}^s .
$$

空积取恒等。它在 $\vec x$ 上的坐标作用为

$$
 T(x_h)=
 \begin{cases}
 x_h & h<a,\\
 x_{s+h-a} & a\le h<s-1,\\
 \displaystyle
 \big((x_s\circ\cdots\circ x_{s+d-1})^+\big)^{-1}
                    f_d(x_a,\ldots,x_{s-1}) & h=s-1,\\
 x_{h+d} & h\ge s .
 \end{cases}                                                       \tag{2}
$$

所有逆像都是单个低图的唯一逆像。这里 $x_s,\ldots$ 的普通复合按从小到大列出，首项在最外层。

为证此式，$x_h=I_s(E_h^s|V_\lambda)$ 对 $h<s$ 成立。每个因子对 $J_s$ 的应用都是 $J_{s+1}$，且对更晚的项也作一次移位，所以 $T I_s=I_{s+d}T$，用 [26 式 (3)](26-different-grounds.md)。这同样给出 $h\ge s$ 的末行。$h<a$ 时，每个因子 $E_i^s$ 都固定 $x_h$，因 $x_h\in I_i[X]\subseteq v_i[X_*]$，在 $I_s[X]$ 上的值域检验见 [65 式 (7)](65-noncrossing-partitions.md) 的同一证明及 [70 §1](70-base-patterns.md)。

若 $a\le h<s-1$，有

$$
                         T\cdot E_h^s=E_{s+h-a}^{s+d}.
$$

从最内层开始，对于 $h<i<s$，有 $E_i^s\cdot E_h^s=J_s\cdot E_h^s$，用 $I_s$ 搬运后即为 $v_i\cdot v_h=k\cdot v_h$，或直接取低图用值域检验。处理到 $i=h$ 时，$E_h^s\cdot E_h^s=J_s$。在这之前已经积累的连续后继移位每次再升一格，在这之后其余 $h-a$ 个因子则将所有 $\ge s$ 的后继移位各升一格。这给出上式，故得第二行。

最后 $T(x_{s-1})=I_{s+d}((T\cdot J_{s-1})|V_\lambda)$。令 $L=J_s^{\circ d}$。则 $L\cdot E_i^s=E_i^{s+d}$ 对 $i<s$，且 $L$ 是 $E_i^{s+d}$ 在 $s\le i<s+d$ 的升序普通复合。因为 $T\cdot J_{s-1}$ 正是
$f_d(E_a^s,\ldots,E_{s-1}^s)$ 的低图所对应的项，取 $L$ 的应用像，再沿 $I_{s+d}$ 取像，即得 (2) 的第三行。

这里 $T$ 作为整个 $M$ 上的映射用各个纯因子的适当延拓作普通复合；它及有限跳号的各因子都逐点固定 $\mathscr R_0=\widehat I_0[N]$。见 [24 式 (9)](24-finite-factorization.md)、[26 §1](26-different-grounds.md)。这最后一条对所有序数和扩张参数都使用，而非只在 $\Theta$ 以下使用。

## 2　加入有限多个标准种子

对 $r<\omega$，把下列三段顺序连接为 $\vec z^{\,r}$：

$$
   \big(q_{0,\delta}(x_i):i<b_r\big),\qquad
   \big(t_h^\delta:h<d_r\big),\qquad
   \big(y_i:i\ge r\big).                                        \tag{3}
$$

它与 72 的 $\vec y$ 一样，给出

$$
                      H_r:M\longrightarrow R
$$

初等，$H_r(\vec x)=\vec z^{\,r}$，并在 $\mathscr R_0$ 上按 $q_{0,\delta}$ 作用。

事实上它与 $\vec y$ 只改动有限开头，故仍是同一树强迫的泛型，所得扩张仍是 $R$。还需逐项核对 72 式 (4) 中的精确类型。第一段由 71 式 (1) 取 $q_{0,\delta}$ 像。第二段逐个加入标准种子，每到 $h$，所有更早变量及参数都在 $q_{h,\delta}[G_h]$ 中，所以对 $t_h^\delta$ 正是第 $h$ 步的种子判据。第三段中，前两段全在 $\mathscr C_r$ 里，故照用 72 式 (3)。从最后变量起回读即得完整精确类型，遂可照 72 式 (5) 构造 $H_r$。

## 3　过渡映射

在 $\vec z^{\,r+1}$ 的头两段中，保留最初 $b_r$ 个低图，接着只保留 $S_r$ 各位置的低图，再保留最初 $d_r$ 个标准种子。后面的第三段全部保留。令 $D_r$ 为在原始 $M$ 上进行这次有限删项的普通复合，故 $H_{r+1}D_r(\vec x)$ 正读出所说的子列。

取第 1 节中 $a=b_r,\ d=d_r$ 的 $T_r$，令

$$
                   U_r=D_r\circ T_r .
$$

则

$$
                             H_r=H_{r+1}\circ U_r.                \tag{4}
$$

在 $\mathscr R_0$ 上两边一致。对 $\vec x$，将 (2) 用在刚刚保留的列上，结果最初 $b_r$ 项不动，之后 $d_r$ 项为所保留的标准种子。下一项是 $y_r$，因为

$$
    \left(\bigcirc_{h<d_r} t_h^\delta\right)^+(y_r)
              =q_{0,\delta}(p_r)
              = f_{d_r}\big((q_{0,\delta}(x_i))_{i\in S_r}\big).
$$

等式左边的普通复合按升序，正是 $q_{d_r,\delta}$ 对 $q_{0,d_r}$ 在低秩上作用图的像。最后由 (2) 的末行，其余各项正好是 $y_{r+1},y_{r+2},\ldots$。于是得到 (3)。这两个相符性检验已经够用，因 71 式 (2) 生成 $G$，随后在泛型列上求值生成 $M$。

又有

$$
                             R=\bigcup_r H_r[M].                 \tag{5}
$$

$G_\delta$ 每个元素都由 $q_{0,\delta}[G]$ 和有限多个标准种子生成，见 71 §1。所用的 $G$ 参数也都是由 $\mathscr R_0$ 和有限多个 $x_i$ 生成。故取 $r$ 足够大，(3) 的头两段即保证给定的 $G_\delta$ 元素在 $H_r[M]$ 内。整个 $\vec y$ 在 $\vec z^{\,0}$ 上删去最初 $b_0+d_0$ 项即得，故属于 $H_0[M]$，再由 (4) 属于每个 $H_r[M]$。对任一 $R$ 中的值，在足够大的一个值域中同时取得它的名字和泛型列，便得此值。这证明了 (5)。

## 4　扩张部分

(4)、(5) 说明 $R$ 是沿 $U_r:M\to M$ 的传递直极限。把每个 $U_r$ 分解为有限个纯项的普通复合，按 [主 25](../main/25-mixed-ultrapowers.md) 对每个纯项作整个 $N$ 上的混合超幂，依次复合。每个步骤都可在原始 $N$ 中计算，输入取当前子模型的成员。具体地，若当前子模型为 $L(X,V)$，混合映射 $h:N\to T\subseteq N$ 限制在该子模型后，目标取 $L(X,h(V))$，由相对化得初等性。这里未要求下一步的纯项属于前一步生成的子模型。起点取 $N=L(X,\langle v_i:i<\omega\rangle)$。各步在 $M$ 上恰给出所需的映射。

取所得扩张系统的直极限。序数直极限是 (4)、(5) 给出的同一良基系统，故由秩函数整个极限良基。对任一代表的所有前驱可在各后继时刻的像的传递闭包中取代表，所以它也是集合状的，且按 [主 27 §2](../main/27-expanded-sparse.md) 的限制构造，集合上的极限映射及坍缩均可在 $N$ 内求出。纯模型部分向下封闭，故其传递坍缩仍是 $R$，第一张极限图限制到 $M$ 正是 $H_0$。

设 $p=b_0+d_0$。在起点先用 $\widehat I_{0,p}:N\to N_p$ 跳过最初 $p$ 项，再将第一张扩张极限图限制到 $N_p$ 并以 $N_p$ 的定义像为目标。此复合的纯部分在 $\mathscr R_0$ 及 $\vec x$ 上与 72 的 $H$ 一致，因为正好从 $\vec z^{\,0}$ 中跳过了前两段。故它是所求的 $\widehat H$。将原始 $N$ 的生成式及主 26 对 $v_i$ 的所有断言沿 $\widehat H$ 搬运，就得到 (1)。由 $X_*,k|\Theta$ 和原始见证各参数的像，首次极限的相应计算也如定理所述。

## 5　有限高度时识别具体的高根

若 $\delta$ 有限，则 $X_*^{(\delta)}=X_*$。每个 $w_i$ 可在 $N$ 内直接识别为

$$
          w_i=
       (k_{d_i,\delta}\cdot
           (g_{S_i\setminus\{\max S_i\}}\cdot v_{\max S_i})),
   \qquad k_{d_i,\delta}=k_{\delta-1}\circ\cdots\circ k_{d_i}.
                                                                    \tag{6}
$$

空积的应用为原项。右侧确为真提升，先用 [迭代 23](../iterations/23-iterated-root-support.md)，再用逐次有界图搬运。低码等于 $q_{d_i,\delta}(p_i)=y_i$，由主 26 §1 的唯一性即为 $w_i$。这里 $\delta=\omega$ 时没有使用 (6)，因为此时底板已经改变。

当 $d_i=1,\ S_i=\{2i,2i+1\}$ 时，过渡图尤其简单，就是 $U_i=E_{2i}^{2i+2}$。起点的 $\vec z^{\,0}$ 比 $\vec y$ 多一个标准种子 $k|V_{\lambda_*}^P$，所以预先跳过一步。此例的 $H$ 将 $\lambda$ 送到 $\lambda_1$，把 $\kappa_i$ 送到 $v_{2i}(\kappa_{2i+1})$，同时保留 $X_*$ 并把 $k$ 送到 $k_1$。
