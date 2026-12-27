# 110　计入单个第一幂集图的真值，最小高度出现有限阶与全体的分离

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [109](109-positive-jumps-already-at-isolated-targets.md)。本篇不再提高自图 $v:V_b\prec V_b$ 的实际定义域，只检查它对**一个指定谓词**的有限阶向下反射。由此在 $\mathsf{Span}$ 与 $\mathsf W_0$ 之间得到任意多步的传递模型下界。在最小高度还可精确指出，任意一张候选图会在哪里失去反射性。

## 一　单个谓词的检验

在 $(V_b,\in,a,C_P)$ 上使用二类语言，类变量跑遍 $\mathcal P(V_b)$，$\Sigma^1_m$ 用 $m$ 个从存在开始的交替类变项块，之后是第一类公式。允许空置的量词。对 $m\ge1$，令

$$
   B_m(b,a,C_P)=\{\langle\ell,\vec x\rangle\in V_b:
       (V_b,\in,a,C_P)\models\varphi_\ell(\vec x),
                 \quad\varphi_\ell\text{ 为 }\Sigma^1_m\text{ 公式}\}.
$$

自由参数 $\vec x$ 是集合变量，不含另给的任意类参数。

$T_m(b,a,P)$ 采用 109 的 $T_0$ 条件，并对同一张 $v$ 再要求

$$
 (V_b,\in,v(a),v^+C_P)\models\varphi_\ell(v(\vec x))
         \ \Longrightarrow\
              \langle\ell,\vec x\rangle\in B_m(b,a,C_P).
                                                               \tag{1}
$$

记 $\mathsf W_m(a,b,p)$ 为把 109 式 (2) 的 $T_0$ 改成 $T_m$。$\mathsf W_{<\omega}$ 要求对所有 $m<\omega$ 使用同一张 $p$。这些都是通常的集合论断言。若一张 $v$ 能延长为 $V_{b+1}$ 上固定 $b$ 的初等自图，那么延长在 $C_P$ 上的值正是 $v^+C_P$，故自动通过 (1) 的全部阶数。

## 二　在高处复制第一幂集图

取任一 109 的 $v$，记 $\gamma=v(a)$，$P_v=v\restriction V_{a+1}$。以 $v^+C_P$ 为截面码确定

$$
                E:V_{\gamma+1}\longrightarrow V_{b+1}.
$$

以下三个恒等式不需 (1)：

$$
 \begin{gathered}
      E(v(X))=P(X)\quad(X\subseteq V_a),\qquad
      E(C_{P_v})=C_P,\\
      Y\in v(D)\quad\Longleftrightarrow\quad
                         \gamma\in E(Y)\quad(Y\subseteq\gamma).
 \end{gathered}                                                       \tag{2}
$$

第一条来自 $E(v(X))=v^+(P(X))$。第三条只在某个 $\eta>a+\omega$ 的有界段上，对 $Y\in D\iff a\in P(Y)$ 施用 $v$。

为核对第二条，给任意 $\delta<a$ 和 $R\subseteq V_a$，若 $R$ 是只在 $V_{\delta+1}$ 上有截面的配对码，则 $P(R)$ 也满足相同限制，且

$$
                   P(R)_X=P(R_X)\quad(X\in V_{\delta+1}).
$$

这是 $p$ 逐点固定 $V_{\delta+1}$ 所致。对输出端每个足够高的有界截段施用 $v$，再沿这些段取并，得到 $E$ 对所有 $\delta<\gamma$、$R\subseteq V_\gamma$ 的相同等式。取 $\delta=a,R=C_{P_v}$，其 $X$ 截面为 $v(X)$，代入第一条即可。整个计算未假设 $E$ 在任意高阶公式上初等。

## 三　一次反射恰好降低一级

**定理。** 只假定跨越首跳的 $p$ 和 $P(a,D)$ 如 109。若 $\gamma\in T_{m+1}(b,a,P)$，取见证 $v$，则

$$
              V_b\models\mathsf W_m
                  (a,\gamma,v\restriction V_{\gamma+\nu+1}).             \tag{3}
$$

甚至只需 $v$ 按 (1) 反射下文指定的至多两个无额外自由参数的句子。

为使量词层数清楚，定义 $J_m(\rho,\delta,R;Z)$ 为把 $T_m$ 的输入图写成码 $R$，再把 (1) 右边的真值表换成任意给定的 $Z\subseteq V_\rho$ 所得的跳点集。$m=0$ 时完全忽略 $Z$。特别

$$
                T_m(\rho,\delta,P_0)=
                    J_m(\rho,\delta,C_{P_0};B_m(\rho,\delta,C_{P_0}))
$$

对 $m\ge1$ 成立。

在 $V_\rho$ 的二类语言，$x\in J_m(\rho,\delta,R;Z)$ 可用 $\Sigma^1_{m+1}$ 写出。先存在量化自图的图和 $V_\rho$ 的第一类真值表，检验 109 的全部基本条件。若 $m\ge1$，接下来排除一条 $\Sigma^1_m$ 记录，它在该自图作用后成立而原码不在 $Z$ 中。统一判定式的末块可带入第一类真值表，末块为存在时要求表正确而断言成立，末块为全称时要求正确的表都给出成立。有限个类可标签合并。存在量化的公式码和集合元组可随首个存在类用单元素码一并记录。这个改写不交换“对每个集合存在一个类”和“存在一整个类族”。

现在在 $V_b$ 上以 $(\Gamma,C_F)$ 为指定参数，$C_F$ 表示从 $V_{\Gamma+1}$ 出发的截面码。考虑下列两个**失败句子**，分别说存在某个 $\delta<\Gamma$ 和某个 $R\subseteq V_\Gamma$ 的配对码，使以下一个包含式失效。第二式另允许任意 $Z\subseteq V_\Gamma$。

$$
 \begin{aligned}
 B_m(b,\delta,F(R))&\subseteq F(B_m(\Gamma,\delta,R)),                 &&(m\ge1)\\
 J_m(b,\delta,F(R);F(Z))&\subseteq F(J_m(\Gamma,\delta,R;Z)).          &&
 \end{aligned}                                                        \tag{4}
$$

其中低端的 $B_m,J_m$ 都只需在 $V_b$ 内用集合量词计算。高端出现的 $F(R),F(Z)$ 只需读指定谓词的截面。第一个失败句子为 $\Sigma^1_m$，第二个为 $\Sigma^1_{m+1}$。在 $(\Gamma,F)=(a,P)$ 时两个句子都假。因为完整的 $p$ 沿 $a\mapsto b$ 搬运低端定义，固定 $\delta$，给出的甚至都是等式。

于是由 (1) 的第 $m+1$ 阶，在 $(\Gamma,F)=(\gamma,E)$ 时它们仍都假。取 $\delta=a,R=C_{P_v}$，若 $m\ge1$ 取 $Z=B_m(\gamma,a,R)$。由 (2) 及 (4) 第一式，

$$
                         B_m(b,a,C_P)\subseteq E(Z).
$$

故 $v$ 自身给出 $\gamma\in J_m(b,a,C_P;E(Z))$。当 $m=0$ 这一步只用 $v$ 的基本条件。再用 (4) 第二式即有

$$
         \gamma\in E(T_m(\gamma,a,P_v)),\qquad
                       T_m(\gamma,a,P_v)\in v(D).
$$

最后一步用了 (2)。相应的跨越图是 (3) 中的限制，它的临界点测度仍是 $D$，而 $v(\gamma)<b$。于是其所有数据都在 $V_b$ 中，完成证明。

## 四　传递模型链和全体检验的分离

在 $\mathsf{Span}$ 中，按 109 第一节，在任一 $b=h(a)$ 后取 $k(a)=c>b$。因 $h\restriction V_c$ 能延长至 $V_{c+1}$，它一次通过全部 (1)。沿 $h\cdot k$ 拉回，

$$
           V_L\models\mathsf W_{<\omega}
                             (a,b,h\restriction V_{b+\nu+1}).
$$

反过来，(3) 对输入高度的 $p(D)$ 大集成立，所以

$$
     \mathsf{Span}\Longrightarrow\mathsf W_{<\omega}
       \Longrightarrow\mathsf W_{m+1}
       \Longrightarrow\mathsf W_m\Longrightarrow\cdots
       \Longrightarrow\mathsf W_0\Longrightarrow\mathsf{Fork}^+
$$

每一步都给出传递集合模型。以 $\mathsf W_{<\omega}$ 推 $\mathsf W_{m+1}$ 时使用 $T_{m+2}$ 即可。还可用 $V_a\prec V_b$ 使低处模型有无界多个相应的来源高度。

若存在 $\mathsf W_{<\omega}$，取使它成立的最小目标 $b$，记一组见证为 $a,p$。则

$$
                 \bigcap_{m<\omega}T_m(b,a,P)\in p(D).
$$

但在**任何一个** $\gamma<b$ 处都没有一张 $v$ 同时通过所有 (1)。否则由 (3)，同一张 $v\restriction V_{\gamma+\nu+1}$ 会在更小目标 $\gamma$ 处见证 $\mathsf W_{<\omega}$。特别地，基本候选中没有一张能延长到 $V_{b+1}$ 上的初等自图。甚至每张候选都使某一级 (4) 的失败句子由假变真。

只取 $\mathsf W_0$ 的最小目标时，所有基本候选都使 **同一个** $\Sigma^1_1$ 失败句子由假变真。它就是 $m=0$ 时 (4) 的第二个失败句子。这里无须为每张图另找一个反例谓词。

这些障碍区分了有限阶与统一见证的差别。它们未反驳 $\mathsf W_{<\omega}$ 本身，也未从独立背景导出它的相容性。
