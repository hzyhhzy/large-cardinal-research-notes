# 99　同一批 07 自图在各座传递模型上逐图交换

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇证明 [97](97-many-models-one-well-founded-height.md) 的 **所有**模型可放在同一实际包含系统中行动。每一批事先指定的小族模型和箭头，都有同一个 07 响应同时作用。高处的应用等式也有一个具体解释，它使用同一系统内稍大的模型存放图的截段。

## 一　任意小批模型的共同上界

记 $\mathcal W$ 为 97 的全部 $W$，即 $W\subseteq V_L$ 传递、满足 ZF、序数高度 $L$，且外部有一张部分满射 $h:L\times I\rightharpoonup W$，$I\in V_L$。对任意两个 $W,W'\in\mathcal W$ 都有一个实际包含它们的共同上界。以下证明也处理带有编号的任意小批模型。

对 $W$ 及其给定的 $h$，把编号是否有效、两编号的值是否相等、一个值是否属于另一个，编码成 $V_L$ 的子集 $A$。取 $\rho<L$ 使 $I\in V_\rho$，用相对层次 $W^+=L_L(V_\rho,A)$。对每个 $y\in W$，其传递闭包连同 $y$ 构成 $V_L$ 里的一个集合。逐项取最小的可用序数标签，所有这些标签在 $L$ 中有共同严格上界 $\xi$。因此 $W^+$ 内从 $\xi\times I$ 上的关系和一个 $y$ 的编号就能恢复 $y$。具体做法是按有效编号取相等商，在指定编号以下取沿成员关系向下的闭包并作传递坍缩。上界保证该子结构对真实成员关系封闭。由此 $W\subseteq W^+$。

可同时把额外的有限元谓词在这些编号上的关系也列入 $A$，因而 $W^+$ 含有它们在 $W$ 的既有集合上的截段。对于给定多个 $W$ 及各自编号，统一编码并取足够大的共同 $\rho$ 即可。两个模型时只需分别取一张编号，不涉及无穷选择。

因此 [98](98-one-regular-cardinal-and-a-missing-power-set.md) 的并

$$
                              N=\bigcup_{W\in\mathcal W}N_W
$$

可直接认作 [96](96-well-founded-extender-from-cover.md) 全部项的商中一个按成员关系向下封闭的部分。每个小商本身向下封闭，用 97 第二节的代表修改即可。两个商的坍缩值若相同，则在共同上界内同属一项类。反向同样成立。以下用实际集合与相应项类两种记法。

## 二　统一的延长

对 $i:V_L\prec V_L$ 及谓词 $A\subseteq V_L$，写

$$
                          i^+(A)=\bigcup_{\xi<L}i(A\cap V_\xi).
$$

则 $i:(V_L,\in,A)\prec(V_L,\in,i^+(A))$，也允许有限个谓词。为核对带参数的量词步，对任一固定参数秩段，存在量词的真值集是逐个增大见证秩界所得投影的并。在源侧该递增并最终稳定，因为按有界参数元组取最小见证秩，它们在 $L$ 中有界。目标侧取 $i(\xi)$ 作见证秩界已共尾。于是归纳假设给出整个投影并的像仍为目标侧的真值集。原子情形由截段定义，布尔情形直接得到。

将 $W$ 及 $h$ 同时视为谓词，$W'=i^+(W)$ 仍是 $\mathcal W$ 的成员，编号可用 $i^+(h)$。各条 ZF 公理逐条相对化即可。且 $i\restriction W:W\prec W'$。故定义

$$
                      \bar i([f,x])=[i\circ f,x]\qquad([f,x]\in N).
                                                               \tag{1}
$$

这是 $N$ 到自身的一张函数。它在每个 $N_W$ 上给出到 $N_{i^+(W)}$ 的初等图。表示无关可由第一节共同上界和 97 第三节得到，也可直接用 $i$ 的单射性与项等价验证。这些图在重合部分一致，且保持复合。此处没有主张 $\bar i:N\prec N$。

若 $i\in I_U$，即 $F_i\in U$，则

$$
                       \bar i(L)=L,\qquad \bar i(K_L)=K_L .
                                                               \tag{2}
$$

事实上 $L$ 是以 $L$ 为种子、以序数上的恒等函数作代表的项，固定点集条件即得第一式。第二式用 98 式 (2) 的 $k$，因 $i$ 在 $V_L$ 内保持 $b\mapsto K_b$ 的定义，在其固定的每个适用 $b$ 处也固定 $K_b$。

它与 [88](88-coherent-cover.md) 的高处作用也相容。仍对 $i\in I_U$，记 $R(i):M_L\prec M_L$ 为由 89 谓词表给出的同一延长。由 $E(i)$ 就是 $R(i)$ 的图，有

$$
           [i,x]=[\operatorname{id},R(i)(x)]\qquad(x\in M_L).
$$

这里用 96 式 (2)，把图的成员关系看成两参数关系即可。若 $x\in N_W\cap M_L$，它在大商中确实是相应种子项。为见此点，任取代表 $[f,y]$ 坍缩成 $x$，其秩项 $[\operatorname{rank}\circ f,y]$ 在序数商中的位置是 $\operatorname{rank}(x)<L+\theta$，由 97 的真值定理和 $N_W$ 的传递性。96 源端的实际求值说明，秩项若是序数种子，则原项本身等于某个集合种子。这一断言只用第一类量词，可沿 $t^*$ 搬运。因种子部分与小商都向下封闭，坍缩值相同即知该种子恰为 $x$。故

$$
                            \bar i\restriction (N\cap M_L)
                              =R(i)\restriction (N\cap M_L).
                                                               \tag{3}
$$

## 三　实际图的应用

若 $i,j:V_L\prec V_L$ 均保持 $W$ 谓词，则 $i\cdot j=i^+(j)$ 也保持它，将第二节用于谓词 $W,j$ 即可。现在对每个 $\alpha<\delta$，有

$$
 \begin{split}
       &\bar j\restriction V_\alpha^{N_W}\in N,\\
       &\bar i\big(\bar j\restriction V_\alpha^{N_W}\big)
                  =\overline{i\cdot j}\restriction
                                         V_{\bar i(\alpha)}^{N_W}.
 \end{split}                                                     \tag{4}
$$

证明。用第一节的 $W^+$ 额外编码 $j\restriction W$。对每个 $\beta<L$，图

$$
               h_j(\beta)=j\restriction V_\beta^W
$$

都在 $W^+$ 内，因为它是 $V_\beta^W\times V_{j(\beta)}^W$ 上相应关系的截段。若 $\alpha=[g,y]$ 由一张全处取序数值的函数表示，则

$$
                    [h_j\circ g,y]\in N_{W^+}
$$

正是第一行的限制。事实上通过 97 式 (2)，其输入域是 $[(\beta\mapsto V_\beta^W)\circ g,y]$ 所代表的集合，即 $V_\alpha^{N_W}$。这个计算可先在 $N_W$ 中用秩段的定义，再按实际包含看成 $N_{W^+}$ 的元素。逐项求值正好按 (1) 作用。

在源端对每个 $\beta$ 有

$$
                   i(h_j(\beta))=h_{i\cdot j}(i(\beta)).
$$

这是第二节对 $W,j$ 的谓词初等性。对刚才的代表逐项应用 (1)，即得 (4)，此时可用 $i^+(W^+)$ 存放目标截段。由于 $\bar i$ 在 $\delta$ 中的序数像共尾，取并得

$$
             \bigcup_{\alpha<\delta}
                    \bar i\big(\bar j\restriction V_\alpha^{N_W}\big)
                       =\overline{i\cdot j}\restriction N_W .
                                                               \tag{5}
$$

这说明为什么保留较大的模型有用。所需的图截段是 $N$ 的真实元素，但不预设已属于原先单座 $N_W$。

## 四　一批响应同时作用于一批模型

任给 $I\in V_L$ 编号的 $W\in\mathcal W$ 及其间给定的箭头 $p$，另指定任一 $A\subseteq V_L$。将模型与箭头视为 $V_L$ 上的谓词，加上 $A$ 及足够大的序数标记，一并作为 $P(L,U)$ 的一次输入。取响应 $K$。标记可令共同临界点高于 $\operatorname{rank}(I)$，因为每个成员固定标记而首跳无界。于是每个 $i\in K$ 同时保持每个模型与箭头，且 $F_i\in U$。由 (1) 至 (5) 得

* 同一张 $\bar i$ 在每个 $N_W$ 上给出初等自图，全部具有原来的临界点与首跳，且都固定 $L,K_L$。首跳集仍在 $U$ 内。
* 原有箭头的延长与这些作用逐图交换，即 $\bar i\,\widehat p=\widehat p\,\bar i$ 在相应的源模型上成立。实际包含也相容。
* 原第一式 $i(j(X))=j(X)$ 在每座模型含有的相应低段参数上成立。在全部低段参数上则可直接看 $N\supseteq V_L$。原第二式 $(j\cdot k)\cdot i=i$ 对每座模型在 (5) 的实际截段应用下成立，可先在全部模型上得到 $\overline{j\cdot k}$，再作第二次应用。

这既给出多座 ZF 模型上的共同作用，又保留 98 的限制，即这些模型的并在 $L$ 处没有幂集。以上未把每座模型上的外部作用偷换成其内部集合。
