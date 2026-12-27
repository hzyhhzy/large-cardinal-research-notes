# 141　同一张正规超滤测量整行，任意有限次有序取样都能同时延长到闭秩

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> 关于单行测度的较弱前提，参见 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md)、[143](143-all-actual-predecessors-and-an-interleaved-model-hierarchy.md)。

在 [140](140-a-common-limit-with-all-finite-successors-and-shift-actions.md) 的传递模型 $W$ 中，固定

$$
        \delta=d_\omega,\qquad U=D_\omega,\qquad
                       \theta_r=d_{\omega+r}\quad(r<\omega).
$$

以下断言都在 $W$ 中成立。外部证明使用 140 的整张图，但所得超滤乃至全部有限阶超滤的序列都在 $W$。这把诸项分开的实际存在改成了**同一个测度下的联合存在**。

## 一　测量的对象和相容关系

记 $\mathcal A$ 为一切

$$
       A=(a,B,G,Q),\qquad
       \mathsf{Row}(a,\delta,G,Q),\quad
                    U_Q=B,\quad Q(B)=U .
$$

用 $a_A,B_A,G_A,Q_A$ 读出分量。写 $A\triangleleft A'$，若 $a_A<a_{A'}$ 且可以在中间插入一行

$$
 \begin{aligned}
      &\mathsf{Row}(a_A,a_{A'},G_{A,A'},Q_{A,A'}),\qquad
                          Q_{A,A'}(B_A)=B_{A'},\\
      & Q_A=Q_{A'}\circ Q_{A,A'},\qquad
                       G_A=Q_{A'}(G_{A,A'}).                          \tag{1}
 \end{aligned}
$$

这里 $Q_{A'}$ 单射，所以中间两项唯一。依 139 的三角形检验，$a_{A'}$ 是 $G_A$ 的首跳，$G_{A'}$ 每张图保持 $G_A$ 中首跳低于 $a_{A'}$ 的每张整图。

对每个 $r>0$，令 $\mathcal T_r$ 底下有一个长 $r+1$ 的元组
$A_0\triangleleft A_1\triangleleft\cdots\triangleleft A_r$，要求每对下标都满足 (1)。简记 $a_s=a_{A_s}$。再附上一张图

$$
       P:V_{a_r}\prec V_{\theta_r},\qquad
       \operatorname{crit}(P)=a_0,\qquad
       P\restriction V_{a_0+2}=Q_{A_0},
$$

要求

$$
 \begin{aligned}
       P(a_s)&=\theta_s,\qquad P(B_{A_s})=D_{\omega+s} &&(s<r),\\
       P(G_{A_s,A_t})&=H_{\omega+s,\omega+t},\qquad
       P(Q_{A_s,A_t})=q_{\omega+s,\omega+t} &&(s<t<r).                 \tag{2}
 \end{aligned}
$$

两端都是完整的封闭秩。再置 $\mathcal T_0=\mathcal A$。有自然投影 $\mathcal T_r\to\mathcal T_s$，截到前 $s+1$ 行并把图限制在 $V_{a_s}$ 上，$s=0$ 时只保留第一行。

## 二　同一序列的所有有限阶测度

在外部令

$$
       A_i^*=(d_i,D_i,H_{i,\omega},q_{i,\omega}),\qquad
       T_i^r=(A_i^*,\ldots,A_{i+r}^*,P_i^r)
$$

其中 $P_i^r=p_i\restriction V_{d_{i+r}}$ 如 140 式 (8)，置 $T_i^0=A_i^*$。按 140，所有 $T_i^r\in\mathcal T_r$。定义

$$
       \mathcal G_r=\{Y\in\mathcal P^W(\mathcal T_r):
                           \text{充分大的 }i\text{ 都有 }T_i^r\in Y\}.
                                                                        \tag{3}
$$

记 $\mathcal G=\mathcal G_0$。

**定理一。** $(\mathcal G_r:r<\omega)\in W$，其中每项都是 $\delta$ 完备超滤，甚至对由 $V_\delta$ 中任意集合编号的族都封闭于交。自然投影把 $\mathcal G_r$ 送到 $\mathcal G_s$。每个行坐标的分布都是 $\mathcal G$，而 $A\mapsto a_A$ 把 $\mathcal G$ 送到 $U$。

证明。140 给出

$$
       j_k(T_i^r)=T_{i+1}^r\quad(k\le i),\qquad
       j_k(T_i^r)=T_i^r\quad(k>i+r).                                   \tag{4}
$$

前式对长图用有界直极限图在 $j_k$ 下的搬运，后式用定义域逐点固定。所有 $\mathcal T_r$ 及其在 $W$ 的幂集均被每个 $j_k$ 固定，因定义参数来自 $p_0$ 的值域，且 $j_k$ 在 $W$ 上初等。给 $Y\in\mathcal P^W(\mathcal T_r)$，取 $m$ 使以后各 $j_i$ 固定 $Y$。于是从 $m$ 起

$$
                    T_i^r\in Y\quad\Longleftrightarrow\quad
                    T_{i+1}^r\in Y .
$$

这证明超滤性。若有整张属于 $W$ 的表，其下标集属于 $V_\delta$，可取同一个 $m$ 使各 $j_i$ 固定该表并逐点固定下标。上式便对每个表项从同一个 $m$ 起成立，证明所述完备性。

(3) 是 $V_\Lambda$ 中由外部序列和内部幂集定义的集合。依 (4)，对每个 $j_k$ 其序列参数的像在尾部恰好平移一项，因此 $j_k(\mathcal G_r)=\mathcal G_r$。各成员都在 $W$，用 140 式 (4) 便知 $\mathcal G_r\in W$。序列本身亦被所有 $j_k$ 固定且其项都在 $W$，故整列在 $W$ 中。

自然投影和各坐标分布由 (3) 直接得到。最后，任一 $Y\in\mathcal P^W(\delta)$ 在某个阶段 $n$ 为 $p_n(Z_n)$，其中 $Z_n\subseteq d_n$。写 $Z_i=p_{n,i}(Z_n)$ 对 $i\ge n$。则

$$
        d_i\in Y\ \Longleftrightarrow\
        d_i\in j_i(Z_i)\ \Longleftrightarrow\
        Z_i\in D_i\ \Longleftrightarrow\
        Y\in U .
$$

第一等价用 $p_i=p_{i+1}j_i$ 且 $p_{i+1}$ 固定 $d_i$。故 $\mathcal G$ 的临界点投影为 $U$。

## 三　任意有限次有序 Fubini 取样都已相容

以左端坐标在外的约定记 $\mathcal G^{[n]}$ 为 $n$ 次 Fubini 积。这里的次序很重要。

**定理二。** 对每个 $r>0$，忘掉 $P$ 后有

$$
                    \operatorname{pr}_*\mathcal G_r
                              =\mathcal G^{[r+1]}.                     \tag{5}
$$

特别，同一张 $\mathcal G$ 的任意有限次有序迭代取样，几乎处处两两可插入唯一的中间行，同时有一张真实 $P$ 满足 (2)，以第一张行图为低截段。

给 $Y\in\mathcal P^W(\mathcal A^n)$，取 $m$ 使所有 $j_k$ 在 $k\ge m$ 固定 $Y$。由 140 式 (9)，这些图在 $(A_i^*:i<\omega)$ 的下标作用正是依次漏掉 $k$。所以 $Y$ 对从 $m$ 起所有严格递增下标元组的真值相同。具体地，对于任意两组下标，可以取目标下标的各间距不小于两组相应间距，并取首项足够大。两组到目标的映射各可补成固定 $m$ 以下的有限遗漏增映射，按 140 第四节分别搬运即可。

由 (3) 逐坐标读，$\mathcal G^{[n]}$ 的取值就是这个共同真值。用连续的下标元组 $i,\ldots,i+r$ 读给出同一个真值，即 (5)。全过程没有为每个元组选取 $P$。

这一计算还适用于固定 $r$ 的多个 $\mathcal T_r$ 元组，只需使各起点间距严格大于 $r$。补成有限遗漏增映射时保持每个长度 $r+1$ 的块内部连续，等价于只用 (4) 的两种情形。于是 $\mathcal G_r$ 的任意有限 Fubini 积也能这样读取。

## 四　第二幂集和所有更高目标秩上的正规细测度

对 $r=0$，置

$$
        X_0=V_{\delta+2}^W,\qquad R(A)=\operatorname{ran}Q_A .
$$

对 $r>0$，置 $X_r=V_{\theta_r}^W$，$R(T)=\operatorname{ran}P$。在各自的 $W$ 内部幂集上有

$$
                        \mu_r=R_*\mathcal G_r.
$$

每个样本都是 $X_r$ 的初等子结构，传递坍缩在 $V_\delta$，且样本与 $\delta$ 的交恰为第一行的临界点。

**定理三。** 上述 $\mu_r$ 是 $\delta$ 完备的正规细测度。更强地，不必把关系限制为仅依赖 $R(T)$。若一张表在 $\mathcal G_r$ 几乎每个 $T$ 上给出

$$
                   \varnothing\ne F(T)\subseteq R(T),
$$

则有单个 $x\in X_r$，使 $x\in F(T)$ 在 $\mathcal G_r$ 几乎处处成立。

细性由直接极限的覆盖给出。任一 $x\in X_r$ 都在某阶段 $i$ 有表示 $p_i(y)$，其中 $r=0$ 时 $y\in V_{d_i+2}$，$r>0$ 时 $y\in V_{d_{i+r}}$。以后所有阶段由 140 式 (2) 的直极限相容性继续表示它。故 $x\in R(T_i^r)$ 最终成立。

对上述关系 $F$，取足够大的 $i$，使以后各 $j_k$ 固定 $F$，且 $F(T_i^r)$ 非空。从此次的非空集取一个 $x$。因为 $x\in\operatorname{ran}p_i$，140 式 (3) 保证所有 $j_k$ 在 $k\ge i$ 固定 $x$。又 $j_k(T_k^r)=T_{k+1}^r$。逐步搬运，即得 $x\in F(T_k^r)$ 对 $k\ge i$ 都成立。特别得到单值正规性。这个证明不需要把一张多值关系变成一张选择函数。

还有一个关于 $V_{\delta+2}^W$ 的精确一致性结论。若在 $\mathcal G$ 几乎每个 $A$ 上给定 $f(A)\in V_{a_A+2}$，则存在唯一 $x\in V_{\delta+2}^W$，使

$$
                        Q_A(f(A))=x
                     \quad\text{在 }\mathcal G\text{ 几乎处处}.         \tag{6}
$$

反过来，对每个 $x\in V_{\delta+2}^W$，由细性及 $Q_A$ 单射可在几乎每行唯一地解出 $f(A)$。在任意有限阶上把 $Q_A$ 改成 $P$，把源换成 $V_{a_r}$，也有同样的结论。于是各低处分量的函数商，在成员关系下直接同构于对应的 $X_r$。用 (6) 搬运任意固定公式后，商的初等性逐式成立，无须为无选择情形下的一般超积另作 Łoś 假设。

## 五　不能把多个样本的值域直接并起来

(5) 是行元组的有序乘积公式。它没有给并样本的正规性。事实上对两行 $A\triangleleft A'$，有

$$
          R(A)\subseteq R(A'),\qquad
          a_A\in R(A')\setminus R(A).
$$

所以在两行元组的测度上，若要求对 $R(A')$ 中的取值也具有定理三的结论，取 $f(A,A')=a_A$ 就违反正规性。这里说的是允许依赖完整元组的关系。若只看末端样本本身的推前，其分布仍是正规的 $\mu_0$，并没有矛盾。

更直接地，即使找到了某个可数元组测度，具有上面的所有有限边缘分布，若仍允许读取元组全体，针对其各 $R(A_i)$ 的并要求定理三也不可能。只取前两项即可。以上给出完整有限层的统一，未断言存在任何指定形式的可数联合测度。

综上，单个 $\mathsf{Row}^j$ 给出了传递模型 $W$，其中有一张测量整行的 $\mathcal G$，把首跳测度、行间分解、第二幂集上的正规细测度、任意固定有限个闭秩的真正延长合在一起。其相对上界仍为 139 式 (2)。这里的高测度借助的是环境自图。尚未从 [137](137-one-extra-type-and-a-transitive-model-hierarchy.md) 的单对象类型条件推出。
