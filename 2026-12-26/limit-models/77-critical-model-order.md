# 只加入临界点列时的精确包含关系

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿用 [75](75-shared-coordinates.md)、[76](76-block-model-order.md) 的记号。设 $\mathcal A$ 是 75 §3 的分组，$\mathcal B=(T_i:i<\omega)$ 只要求每项非空有限且 $\min T_i\to\infty$。记

$$
              K_{\mathcal A}=G[\vec\rho_{\mathcal A}],
          \qquad L_{\mathcal A}=G[\vec p_{\mathcal A}],
$$

$\mathcal B$ 同理。则

$$
 \begin{aligned}
       K_{\mathcal B}\subseteq L_{\mathcal A}
                &\iff L_{\mathcal B}\subseteq L_{\mathcal A}
                 \iff\mathcal B\le\mathcal A,\\
       K_{\mathcal B}\subseteq K_{\mathcal A}
                &\iff \mathcal B\sqsubseteq\mathcal A,\\
       L_{\mathcal B}&\not\subseteq K_{\mathcal A}.
 \end{aligned}                                                      \tag{1}
$$

首行就是 76 式 (2)。第二行要求每个充分晚的 $T_i$ 恰为 $\mathcal A$ 的某个实际输出块。

## 1　树强迫的逐坐标恢复判据

在 $G$ 中给定一列超滤子 $V_i$，其载集为 $Y_i$。按 [18 §1](18-projected-generics.md) 取树 Prikry 强迫，但长 $i$ 的节点须有 $V_i$ 大的后继集。记实际泛型为 $\vec u$。令 $f_i,g_i$ 是两列地面函数，定义在 $Y_i$ 上。则

$$
   (f_i(u_i):i<\omega)\in G[(g_i(u_i):i<\omega)]
   \quad\Longleftrightarrow\quad
   \text{充分晚的每个 }i\text{ 都有 }D_i\in V_i
   \text{ 使 }
   \left.
     \begin{array}{l}
        v,w\in D_i\\
        g_i(v)=g_i(w)
     \end{array}
   \right\}\Rightarrow f_i(v)=f_i(w).                              \tag{2}
$$

其中右侧逐坐标的存在性在 $G$ 中断言。目标参数生成模型按 76 的方式取。

逐坐标投影 $(g_i(u_i))_i$ 是对 $((g_i)_*V_i)_i$ 的树泛型。原条件的逐层投影仍是条件，因为每一投影节点的后继至少包含某个原节点的所有后继像。对任一稠密集，先在投影树下加强，选出新根的一个原像，继而将投影要求拉回并同原树求交即可。故投影生成模型正是树强迫扩张。

若左侧成立，则有一个名字 $\tau$，以及某个原条件，强迫投影列上 $\tau$ 的值为 $(f_i(u_i))_i$。在原条件中任取根以上长 $i$ 的节点 $s$，用它的后继集作 $D_i$。若 $v,w\in D_i$ 的 $g_i$ 值相同，则两棵从 $s^\frown v,s^\frown w$ 起的尾树可相交，每一位置用同一个后继滤子。相交所得的尾强迫泛型接在这两个前缀后都是原条件下的泛型，投影列完全相同。故两个 $f_i$ 值必须相同。这里可直接使用尾强迫的强迫关系。

反向由 $G$ 的可数选择取得整列 $D_i$。原泛型最终进入每个相应的 $D_i$，因为从任何根起可把全部未来后继与这些集合求交。在这些集合上 $f_i$ 由 $g_i$ 唯一确定。有限例外值均在 $G$，从而得 (2)。

## 2　有限整组和变高度的测度

由 75 式 (1)，$\vec p_{\mathcal A}$ 在 $G$ 上是

$$
                    (Q_{d_i}:i<\omega)                             \tag{3}
$$

的树泛型。这一步使用各组尚未作 $q_{d_i,\delta_{\mathcal A}}$ 映射的原输出。对 $\mathscr R_{b_n}$ 中的关系，第 $n$ 组具有 (3) 中相应的有限有序积规律，且先前各组的实际坐标均在 $\mathscr R_{b_n}$。这些子类穷尽 $G$，照 75 §3 的整组降秩论证即得。取临界点后，$\vec\rho_{\mathcal A}$ 为 $(U_{d_i}:i<\omega)$ 的树泛型，其中 $U_d=\operatorname{crit}_*Q_d$ 是 $\lambda_d$ 上的正规测度，由 71 §3。

还可以任取一个分成连续非空有限区间的划分，把 (3) 在每一区间按原有顺序取有限有序积，把实际泛型也改为相应的元组列。这仍是相应树泛型。给任意原条件先把根加长到某个区间边界，再把树按区间合并，所得后继集有有序积测度一。给合并树的加强，先把其根还原为原树中一条路径，再对每处测度一的元组后继集保留所有截面仍有余下有序积测度一的前缀，最后一层要求实际属于该集合。这样得到原树的加强，强迫合并列通过指定条件。这证出所需的稠密性。

## 3　临界点不能代替复合因子

设 $\vec\rho_{\mathcal B}\in K_{\mathcal A}$。由 76，每个充分晚的 $T=T_i$ 均按 76 式 (6) 由有限多个 $\mathcal A$ 的输出计算。若 $\delta_{\mathcal A}=0$，就将 $T$ 的所有位置视作这些输出。写所用输出的列下标为 $j_0<\cdots<j_{l-1}=j$。这里

$$
            d=d_j,\qquad e=|T|-1=d+l-1 .
$$

若无穷多次 $l>1$，则因 $\min T_i\to\infty$，可取这样的一个子列，使所用的下标集合依次严格分开。把 (3) 按这些 $j+1$ 作区间的右端切开。每个区间的所选 $T$ 只用本区间的输出。

在一个这样的区间中，令 $f$ 为用 76 式 (6) 算出的低图的临界点，$g$ 为本区间全部输出的临界点元组。对坏的低图输入补默认值。若 $V$ 为该区间的有序积，则

$$
                        f_*V=U_e .                               \tag{4}
$$

事实上当全部 $d_i=0$ 时，这就是 71 式 (3)。其余情形下，所选的全部输出属于同一个原组。由 75 式 (1)，可先从这一个原组的 $Q$ 乘积取出相应输出。76 式 (6) 在实际 $x$ 处对相应低图成立，且该等式的真值集属于 $\mathscr R_0$。所以由 71 式 (1)，等式在原组的 $Q$ 乘积下几乎处处成立。再用 71 式 (3) 计算单块 $T$ 的测度，即得 (4)。无关变量按投影删去。

因 $d_i$ 非降，$g$ 的各项都小于 $\lambda_d$，故其值域大小至多 $\lambda_d$。而 $\lambda_d<\lambda_e$，$U_e$ 在任何这样的集合上都是零。故 $f$ 在任何 $V$ 大集上都不能通过 $g$ 唯一恢复，由 (2) 矛盾。这就证明了第二行的必要性。反向按已知下标选择相应临界点即可。

## 4　没有整列完整低图

若 $\vec p_{\mathcal B}\in K_{\mathcal A}$，由第二行和 $\min T_i\to\infty$，可取一个无限子列，其每一项都是 $\vec p_{\mathcal A}$ 的某个坐标，下标严格递增。对 (3) 取 $g_i=\operatorname{crit}$，在这些下标处取 $f_i$ 为恒等，其余处为常值。按 (2)，充分晚的每个相应 $d=d_i$ 都有 $D\in Q_d$，其上取临界点为单射。

这不可能。否则 $D$ 在 $G$ 中大小至多 $\lambda_d$。每个 $u\in D\subseteq Z_d$ 满足 $u(\lambda_d)=\lambda_{d+1}$，故

$$
                  \operatorname{ran}u\cap\lambda_{d+1}
                                        =u[\lambda_d].
$$

可是对任意 $\beta<\lambda_{d+1}$，有 $Q_d$ 几乎所有 $u$ 的值域包含 $\beta$，只须在种子 $a_d=k_d|V_{\lambda_*}^P$ 处检查 $k_d(\beta)$。因此 $\lambda_{d+1}$ 被这些 $u[\lambda_d]$ 覆盖，得到由 $\lambda_d\times\lambda_d$ 到 $\lambda_{d+1}$ 的满射，与 $V_{\lambda_*}^G\models\mathrm{ZFC}$ 及其中相应基数性矛盾。这里每个像集的枚举就是 $u$ 本身的限制，不需要另用选择。证毕。
