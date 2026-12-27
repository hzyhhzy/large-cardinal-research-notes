# 正规 Prikry 子列的模有限类与任意交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [78](78-normal-intermediate.md) 的假设，记 $K=G[\vec u]$。可取 [79](79-critical-intersections.md) 中的 $\vec u=\vec\rho_{\mathcal A}$。固定一个 $G$ 中含所有有限集的 $\omega$ 上理想 $\mathcal I$，允许整个幂集。令

$$
 \begin{split}
        O_{\mathcal I}
           &=\big\langle [\vec u|J]_{=^*}:J\in\mathcal I\big\rangle,\\
        T_{\mathcal I}
           &=L(X_*,k|\Theta,O_{\mathcal I}).
 \end{split}                                                       \tag{1}
$$

这里取域为 $J$ 的函数，模有限类中的每个函数在 $i\in J$ 的值小于 $\lambda_{d_i}$。允许的有限改动全在地面模型中。$O_{\mathcal I}$ 是按 $J$ 索引的函数。取限制和按原序枚举的子列可以相互恢复。构造与 [迭代 70](../iterations/70-projection-classes.md)、[74](../iterations/74-arbitrary-intersections.md) 中的模有限表有关。本稿利用正规测度的齐次化，处理任意理想及任意秩成员。

**定理。** 对任意 $G$ 中的非空理想族 $\mathcal D$，有

$$
 \begin{aligned}
   \vec u|J\in T_{\mathcal I}
            &\iff J\in\mathcal I\qquad (J\in\mathcal P(\omega)^G),\\
   T_{\mathcal I}\subseteq T_{\mathcal J}
            &\iff \mathcal I\subseteq\mathcal J,\\
   \bigcap_{\mathcal I\in\mathcal D}T_{\mathcal I}
            &=T_{\bigcap\mathcal D},\\
   T_{\mathcal I}\vee T_{\mathcal J}
            &=T_{\langle\mathcal I\cup\mathcal J\rangle}.
 \end{aligned}                                                      \tag{2}
$$

末行左侧取同时包含两者的最小传递 ZF 内模型，右侧尖括号取所生成的理想。尤其对任意 $G$ 中的非空下标族 $\mathcal F$，

$$
 \boxed{\qquad
    \bigcap_{J\in\mathcal F}G[\vec u_J]=T_{\mathcal I},
       \qquad
    \mathcal I=\{B\subseteq\omega:(\forall J\in\mathcal F)\ B\subseteq^*J\}.
 \qquad}                                                           \tag{3}
$$

式 (3) 结合 79 式 (1)，给出至少涉及一列临界点的 $K,L$ 模型族的任意交。所得模型满足 ZF。下标族若在原始 $M$ 内，也已在 $G$ 内，因为这些数据属于共同的 $V_\lambda$。

## 1　比较同一个尾强迫中的剩余名字

取任意 $z=\tau[\vec u]\in K$，其中 $\tau$ 为地面名字。以下固定一棵以有限列 $a$ 为根的条件。对每个合法的尾前缀 $s$ 记 $\tau_s$ 为把 $a^\frown s$ 拼接在尾泛型以前时 $\tau$ 的值所对应的尾名字。树强迫在固定前缀的完全树下与剩余各位置的树强迫同构，故该名字可直接取出。两个等长前缀使用同一个尾强迫。

对等长 $s,t$，以

$$
          s\sim t\quad\Longleftrightarrow\quad
            \text{有空根尾条件强迫 }\tau_s=\tau_t                 \tag{4}
$$

定义等价关系。同根条件可交，故传递性成立。由 78 §2 的同根决定，不等价时有空根尾条件强迫不等。再按 78 的次序型齐次化，取一组 $H_h\in U_h$，使各个长度的 (4) 仅依赖合并次序型。同时令条件中任何按这些集合取的合法递增尾列都留在原树上。对任意原条件可作这个加强，故以下取实际泛型经过的一个这种条件和相应名字、根、齐次集合。

用 78 式 (4) 同一论证，存在 $I_n\subseteq n$ 使在长度 $n$ 上有

$$
                        s\sim t\iff s|I_n=t|I_n .
$$

事实上有更强的相容性

$$
                           I_{n+1}\cap n=I_n .                    \tag{5}
$$

对只改动第 $i<n$ 项的两个前缀，取决定其等价或不等价的空根尾条件。在该条件的第一个后继集内取一个共同合法且属于相应 $H_h$ 的值，接入两边后该决定继续成立。用长度 $n+1$ 的刻画就得 (5)。

令

$$
                  S=\{|a|+i:i\in\bigcup_n I_n\}.
$$

此集合在 $G$ 中，称为这一次表示所给的支撑。对同一 $z$ 暂不预设支撑的唯一性。以下两条判据针对任一上述表示及支撑成立。

## 2　必要性

若 $z\in T_{\mathcal I}$，则

$$
                              S\in\mathcal I.                    \tag{6}
$$

说明表示参数的范围。对任意 $z\in T_{\mathcal I}$，有一个序数定义码、有限个地面参数及有限个 $v_j\in[\vec u|J_j]_{=^*}$，$J_j\in\mathcal I$，使得 $z$ 可从这些参数和 $O_{\mathcal I}$ 由此码唯一解出。事实上在相对可构造层用满足关系作有限定义，把各层和公式记入码。固定参数 $X_*,k|\Theta$ 及其传递闭包都属于 $G$。$O_{\mathcal I}$ 的传递闭包中，只需另用各个 $J_j$、相应的模有限类及类中个别函数，更低的有序对和序数都在 $G$。把取第 $J_j$ 类的操作纳入解码即可。可固定全定义的统一解码关系，不成功时取空集。

每个给定的 $v_j$ 可表示成相应泛型子列的固定有限改动。取经过实际泛型的一个加强，强迫 $\tau$ 的值等于用这些名字解码的对象。若充分晚的 $i\in S$ 不在 $\bigcup_j J_j$，则在这个加强中取一个长 $i$ 的前缀，再取它的两个不同合法后继。两个新前缀的尾树可交。共同的尾泛型接在它们后面时，两边的 $O_{\mathcal I}$ 完全相同，因全列只差一个位置。各个 $v_j$ 的名字也给出相同值。故两前缀按 (4) 等价，违背 $i\in S$ 及 (5)。因此 $S\subseteq^*\bigcup_j J_j$，得 (6)。

## 3　充分性需要成员也在模型内

反过来有

$$
             S\in\mathcal I,\quad z\subseteq T_{\mathcal I}
                        \quad\Longrightarrow\quad z\in T_{\mathcal I}.
                                                                    \tag{7}
$$

因 $S\in\mathcal I$，实际 $\vec u|S$ 属于 $T_{\mathcal I}$。对 $w\in T_{\mathcal I}$，取第 2 节中一套实际解码参数，记其中有限个函数为 $v_j$，域为 $J_j$。下面在 $T_{\mathcal I}$ 内检验 $w\in z$，无需知道各个 $v_j$ 与实际泛型在哪些位置不同。

对 $n<\omega$，令 $m=|a|+n$，取任意长 $n$ 的合法前缀 $s$，满足 $a^\frown s$ 在 $S\cap m$ 上与 $\vec u|S$ 一致。这样的前缀存在，因为实际前缀本身在地面中。以 $a^\frown s$ 及尾泛型拼出临时整列，在这个尾强迫中构造以下名字。

* 模有限表按临时整列计算。
* 每个 $v_j$ 在 $J_j\cap m$ 上取给定 $v_j$ 的实际有限截段，往后在 $J_j$ 上取尾泛型的值。
* 用同一解码关系和其余固定地面参数计算对象 $w_{s,n}$。

所有有限截段都属于 $G$。在 $G$ 中的尾强迫关系里检查

$$
               \text{有空根条件强迫 }w_{s,n}\in\tau_s .          \tag{8}
$$

这一真值与可选的 $s$ 无关。事实上另一个 $t$ 在相应支撑位置相同，故有空根条件强迫 $\tau_s=\tau_t$。而同一尾泛型下，两个模有限表相同，解码所用的各函数也相同。所以把空根条件求交，就得两个检验相符。

用实际前缀验证 (8) 的最终真值。外部固定足够大的 $m_0$，使给定的有限多个 $v_j$ 从此以后都与实际子列相同。考虑一个固定的全列名字，它用这些 $v_j$ 到 $m_0$ 为止的有限修改和全列其余部分解码。这个名字在实际泛型上的值就是 $w$。当 $m\ge m_0$ 且 $s$ 是实际前缀时，$w_{s,n}$ 与此固定名字限制到该前缀后完全相符。实际泛型通过一个决定该固定名字是否属于 $\tau$ 的条件，所以所有充分长的实际前缀都能在空根尾条件下作同一决定。由此 (8) 最终为真当且仅当 $w\in z$。

取一个足够高的 $V_\alpha^{T_{\mathcal I}}$ 容纳 $z$ 的所有成员。在其中按存在上述解码及最终肯定检验作分离，得到 $z$。检验只用 $T_{\mathcal I}$ 的参数及在其中由 $X_*,k|\Theta$ 定义的 $G$ 的集合强迫关系。对同一个 $w$ 的任一解码，刚证明的最终值都相同，故无需统一选择解码。得 (7)。

## 4　格公式

对 $\vec u|J$ 的自然名字，(4) 等价于前缀在 $J$ 上相同，故所得支撑等于 $J$ 略去有限开头。用 (6) 得 (2) 首行的必要性，反向由模有限类的成员关系。第二行随即由首行和表的限制得到。

再对 $z\in\bigcap_{\mathcal I\in\mathcal D}T_{\mathcal I}$ 作秩归纳。固定第 1 节的一次表示及支撑 $S$。按 (6) 对每个 $\mathcal I$ 有 $S\in\mathcal I$，故 $S\in\bigcap\mathcal D$。各成员由归纳假设属于 $T_{\bigcap\mathcal D}$，故由 (7) 得 $z$ 本身也在其中。这证明第三行。

若有两张表，则对 $B\in\langle\mathcal I\cup\mathcal J\rangle$，可在地面里找 $C\in\mathcal I,\ D\in\mathcal J$，$B\subseteq C\cup D$。用两张表中相应类的任意成员，按 $B\cap C$ 和 $B\setminus C$ 各取其相应部分，拼接后取模有限类。结果与选择无关，故由替代公理可得整表。反向由第二行，得第四行。

若 $\mathcal I_J=\{B:B\subseteq^*J\}$，整张 $O_{\mathcal I_J}$ 可由 $\vec u|J$ 计算，因其外的有限值可任填合法默认值后取类。故 $T_{\mathcal I_J}=G[\vec u_J]$。把 (2) 第三行用于这些理想，即得 (3)。

## 5　支撑自身的唯一性

即使不要求 (7) 中成员的条件，第 1 节不同表示给出的支撑也相同模有限。事实上给同一对象的两个名字，取经过实际泛型的一个共同加强，强迫它们相等且位于两套齐次条件以下。对充分晚的任意位置，在此加强内取只在这一位置不同的两个等长前缀。每个前缀所给的两个剩余名字在其相应的空根尾条件下被强迫相等。把各个空根条件相交，知两套表示在这对前缀上的 (4) 真假一致。即该位置的活动性一致。

因此 (6)、(7) 也可表为

$$
       z\in T_{\mathcal I}\iff
       \text{对每个 }w\in\operatorname{tc}(\{z\})
                  \text{，其支撑都在 }\mathcal I\text{ 内}.
$$

此判据逐个用秩归纳，不要求先为传递闭包中的所有成员统一选一张名字表。
