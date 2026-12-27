# 147　同一族图在多座真实传递模型及其完整幂集上的两种相容性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍设 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的 $\mathsf{RowU}_m(d,D)$。目标是让 [138](138-a-true-elementary-map-between-two-full-action-models.md) 中两座模型的作用在整张行空间同时出现。下面的幂集一律取外部全幂集，不假定一座小模型知道自己的全部外部子集。

## 一　每一行给同一个高模型的两种嵌入关系

对每个 $A=(a,B,G,Q)\in\mathcal A_m(d,D)$，其二层截段给
$\mathsf{Row}_2(a,d,G,Q\restriction V_{a+2})$。按 138 以 $B,D$ 分别构造

$$
     N_B,\ N_D,\quad \rho_B:I_B\to\operatorname{Elem}(N_B),\qquad
                      \rho_D:I_D\to\operatorname{Elem}(N_D).
$$

各模型均为传递 ZF 模型，商的定义只用相应高度与相应测度，不依赖所选行。$N_B\in V_d$，$V_{d+1}\subseteq N_D$。同时有真实包含和初等图

$$
       N_B\subseteq N_D,\qquad
       i_A:N_B\prec N_D,\qquad i_A([f]_B)=[Q(f)]_D .                    \tag{1}
$$

前者不预设初等。后者临界点 $a$，把 $a$ 送到 $d$，并在整个 $V_{a+1}$ 上等于 $Q$。每个 $h\in G$ 诱导的 $\rho_D(h)$ 都逐点固定 $i_A[N_B]$。

除了各行共同的 $N_D\models\mathrm{ZF}+\mathsf{PairSeg}(d)+$“没有 $d$ 处短外图”，还对每个给定的 $A$ 有 $G\in N_D$ 且

$$
                         N_D\models\mathsf{Span}(a,d,G).
$$

这是 138 式 (8)。没有把 $\mathcal G$ 自身放进 $N_D$。

## 二　把幂集也放进行间图

记 $S_0(C)=N_C$，$S_{r+1}(C)=\mathcal P(S_r(C))$。考虑这些集合构成的多类一阶结构，保留 $S_0$ 自身的成员关系、各相邻类之间的成员关系，并在第零类指明底高度、完整的第一幂集，以及 $I_C$ 和作用求值关系 $(u,x,y)\mapsto \rho_C(u)(x)=y$。也可在第一类指明 $C$。记取到 $S_r$ 的结构为 $\mathcal N_C^{\le r}$。

当 $r<m$，每个 $i_A$ 都有延长

$$
                        i_A^{\le r}:
                  \mathcal N_B^{\le r}\prec\mathcal N_D^{\le r}.         \tag{2}
$$

在 (2) 中每一层的像指该层作为对象的像，通常不同于逐点像。

核对如下。第零类用 138 的合法代表，码在 $V_{a+1}$。第一类用所有表示成员的合法代表所成的饱和集，码在 $V_{a+2}$，每个对象有唯一的这种码。往后逐次取全体成员码的集合，第 $r$ 类的码在 $V_{a+r+1}$。合法性、判等、成员关系、作用求值均由固定公式在 $V_{a+m}$ 中读取。第零类只需按代表判定，不必求整个高模型的真值。将任一指定的多类公式逐个量词限制在合法码上，再沿 $Q$ 搬运，得到 (2)。第零类的不同代表给同一值，其余类直接用 $Q$ 作用在唯一码上。

若 $A\triangleleft C$ 如 [143](143-all-actual-predecessors-and-an-interleaved-model-hierarchy.md)，则中间行给出的 $i_{A,C}^{\le r}$ 也按码作用，故有

$$
                      i_A^{\le r}=i_C^{\le r}\circ i_{A,C}^{\le r}.
                                                                        \tag{3}
$$

特别，对任意固定的有限组真实行，几乎每个共同上行都使所有这些三角形在每个 $r<m$ 上同时成立。所有实际模型也按底高度包含，因为在较大底高度 $b$ 上的 $N_{B'}$ 包含着 $V_b$。

## 三　又一层的真值由整张超滤读取

虽然 (2) 只到 $m-1$，有

$$
        \boxed{\qquad
           \mathcal N_D^{\le m}\ \cong\
                 \prod_A\mathcal N_{B_A}^{\le m}/\mathcal G .
                \qquad}                                               \tag{4}
$$

右边是使用全部函数的多类商，逐式满足 Łoś 等价。

确实，第 $m$ 类的码属于 $V_{d+m+1}$。整个 $\mathcal N_D^{\le m}$ 的解释在 142 式 (5)、(6) 的范围内，用 $D$ 的表示元 $B_A$ 和 $d$ 的表示元 $a_A$。因此每个全局码的拉回在几乎处处合法，且保持所给任意公式。若给的是局部对象的函数，在第零类每处可能有多个合法代表。把这些代表全体写成 142 式 (1) 的非空表，给出一张统一的码表。高类有唯一码。这样任一函数类都由一个全局码表示，且存在量词也可对**所有表示局部见证的合法码**使用同一选择性质。得到 (4)。

对所有较低类的每个固定对象 $x$，几乎每张相应 $i_A^{\le m-1}$ 的值域都包含 $x$，而 (4) 使用它的唯一原像作表示。在第 $m$ 类，对 $Y\subseteq S_{m-1}(D)$，(4) 的表示元为

$$
                    Y_A=(i_A^{m-1})^{-1}[Y].
$$

这里 $i_A^{m-1}$ 专指第 $m-1$ 类上的分量。由 142 式 (5) 取码的原像正好是这个定义。故逐张图、整张超滤这两种读取在重叠部分吻合。

## 四　同一份作用同时保持真实包含和行间初等图

按 [145](145-all-low-maps-lift-through-the-same-row-ultrafilter.md) 取一个 $w$，使

$$
           J=\{w\cdot t:t\in I_D\},\qquad
                         \widehat v(D)=D\quad(v\in J).
$$

$J$ 是 $I_D$ 的同构副本。对每个 $v\in J$，用 $\widehat v$ 作用在上述全部码上，得到

$$
          \sigma_D(v):\mathcal N_D^{\le m}\prec\mathcal N_D^{\le m},
          \qquad \sigma_D(v)\restriction N_D=\rho_D(v).                \tag{5}
$$

这给出保普通复合的作用。第零类的公式为
$[f]_D\mapsto[v^+(f)]_D$，即 138 中的 $\rho_D(v)$。

对每个固定的 $v\in J$，在 $\mathcal G$ 几乎每个 $A$ 上，同时有

$$
  v(a_A)=a_A,\qquad v(B_A)=B_A.
$$

第二式由 $\widehat v(D)=D$ 及 145 式 (3)。因为 $N_{B_A}$ 和所有有限次的 $S_r(B_A)$ 都位于 $V_d$，它们的定义及作用关系被 $v$ 保持。因而 $v$ 自己在全部这些类上给出初等自图。并有两个方块

$$
 \begin{aligned}
      \sigma_D(v)\restriction S_r(B_A)
                  &=v\restriction S_r(B_A)
                                     &&(0\le r\le m),\\
      \sigma_D(v)\circ i_A^{r}
                  &= i_A^{r}\circ(v\restriction S_r(B_A))
                                     &&(0\le r<m).                    \tag{6}
 \end{aligned}
$$

第一个方块是对真实包含。要核实高类，注意每个 $y\in N_D$ 由传递性也属于每个 $S_r(D)$，作为另一类中的同一个集合可以在多类结构中唯一定义出来。对 $r=1$，要求第零类中的每个成员判定相同。对下一层，要求成员恰好是前一层中按此方式读出的各成员原件。逐层归纳即可。于是 (5) 保证 $\sigma_D(v)$ 在各类都与 $\rho_D(v)$ 对这些元素的值相同，而每个 $S_r(B_A)\subseteq V_d$，在 $V_d$ 上又有 $\rho_D(v)=v$。

第二个方块对码使用 145 式 (2) 即得。在第 $m$ 类虽然未指定逐样本的向上图，但 (4) 把 $\sigma_D(v)$ 识别为局部 $v$ 作用的函数商，正是 145 式 (3)。

量词还可再加强一层。取上述 $w$ 时按 145 的证明保留局部的全称条件。对几乎每行 $A$，局部 $u\in I_{B_A}$ 的全部图

$$
                          v=w\cdot Q_A(u)
$$

都固定 $a_A,B_A$，故 (6) 的第一式对它们全部成立。第二式也可同时要求。若有大集上的失败者，因为在选好的大集上 $w,Q_A(u)\in M_A$，$v$ 也在 $M_A$ 中，应用 142 的多值正规性来取一个固定的失败 $v$，与已经逐个 $v$ 证明的 (6) 冲突。这个统一不表示一张固定行能让全部外部 $I_D$ 同时进入自身值域。

由此，高模型 $N_D$ 内部保留同一处的 $\mathsf{PairSeg}(d)$ 与短外图缺失，外部同一份幺半群作用却能同时贯穿真实包含、互相分解的初等图、完整幂集和上一层函数商。按 [146](146-commuting-pointwise-but-the-pushforward-loses-both-properties.md)，即使保留这些兼容式，也不能要求非平凡的同一作用固定整行超滤。
