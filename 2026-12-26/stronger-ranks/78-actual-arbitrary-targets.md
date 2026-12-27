# 78　任意高目标都有真初等图，且各原像位于同一套平稳作用中

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[64](64-virtual-targets-and-actual-bounded-maps.md) 的有限部分图结论对任意秩段都有，但那里的原像须是超积模型内的完整秩段。这里允许改变原像的形状，令它来自有界编号的初等子结构。所得真图可以在同一目标处相容地合并。

## 一　原则 $\mathsf{DirAct}(d)$

在 ZF 中要求对每个集合 $z$，有一份 [77](77-stationary-action-principle.md) 的 $\mathsf{StatAct}(d)$ 资料，并有封闭高度 $\Delta>K+\omega$ 和一张真正的初等图

$$
                      \lambda:A\prec V_\Delta,\qquad
        \lambda\restriction H=\mathrm{id},\quad
              \lambda(H)=H,\quad\lambda(K)=K,\quad
                       z\in\operatorname{ran}\lambda .
                                                               \tag{1}
$$

这里 $H,K$ 都按原环境计算。保留 77 的全部作用相容性和正规支撑。不同 $z$ 可使用不同的目标和图。

因此对充分高的 $\gamma\in S$，有

$$
   j_\gamma=\lambda\mu_\gamma:M_\gamma\prec V_\Delta,\qquad
   \operatorname{crit}(j_\gamma)=\gamma,\quad j_\gamma(\gamma)=K,\quad
   z\in\operatorname{ran}j_\gamma .
                                                               \tag{2}
$$

每张 $j_\gamma$ 在 $H_\gamma$ 上恒等，且 $j_\gamma l_{\eta\gamma}=j_\eta$。原像 $M_\gamma$ 是完整传递 ZF 模型，另有 77 的作用。没有要求它包含所有外部小秩集合。

若给定一批目标 $(z_{\xi,x}:\xi<K,x\in X)$，只需让 $z$ 为这张表。因为 $\lambda$ 逐点固定 $K$ 以下的序数和 $X$ 的成员，其值域同时包含所有表值。对充分高的 $\gamma\in S$，$j_\gamma$ 的值域同时包含 $\xi<\gamma$ 的全部表值，直接对表的原像求值即可。

## 二　由 10 得到全部目标

**定理。** 若 $10(d)$，则 [28](28-bounded-sequences.md) 的 $W'$ 满足 $\mathsf{DirAct}(d)$。

在 $W'$ 中若有坏目标，用 [30 第一节](30-hereditary-small-model.md) 的统一部分满射 $e$ 取最小序数 $\alpha$，使某个 $e(\alpha,x)$ 是坏目标。取整批

$$
                        Z_\alpha=\{e(\alpha,x):x\in X
                                              \text{ 且有定义}\}.
$$

这批在 $W'$ 中小。取首个 $W'$ 中的封闭高度 $\Delta>K+\omega$ 使 $Z_\alpha\in V_\Delta^{W'}$。由 [24](24-finite-ordinal-parameters.md) 有无界多个在 $V_L$ 中封闭的高度，它们在 $W'$ 中仍然封闭。

按 [75 第一节](75-one-well-founded-target.md) 在 $V_\Delta^{W'}$ 中构造初等子结构，起始参数改为

$$
                       H\cup\{H,K,d,X\}\cup Z_\alpha .
$$

用额外的 $X$ 输入即可编号新增的生成元，故坍缩所得 $A$ 仍有 $g:K\times X\twoheadrightarrow A$。坍缩的逆给出 $W'$ 中的实际图 $\lambda:A\prec V_\Delta^{W'}$。它满足 (1) 中所有的固定条件，且 $Z_\alpha\subseteq\operatorname{ran}\lambda$。

关键在于，在 $V_L$ 内，坏目标的性质由 $d$ 和 $W'$ 的定义表达。故 $\alpha,Z_\alpha,\Delta,A,g$ 均由 $d$ 唯一定义，属于 $T_d$，并被所有 $p(a),a\in I_D$ 固定。只需固定整个 $Z_\alpha$，不需要每张图固定它的每个成员。因此 75 第三节在 $\sigma=R(D)$ 的验证仍然成立，[76](76-stationary-diagram-of-normal-actions.md) 的递归也照用，得到满足 77 的整套资料。配上上面实际构造的 $\lambda$，就给 $Z_\alpha$ 的全部成员同时见证 (1)，矛盾。

这一论证只有在形成参数批时使用最小反例。没有先挑一项外部参数，再要求 10 的同一支撑固定它。

## 三　任意目标的实际原像和传递模型下界

仅假设 $\mathsf{DirAct}(d)$。对 [69](69-condensation-with-a-single-action.md) 的任一目标结构 $\mathfrak B$，取 $z=\mathfrak B$。对充分高的 $\gamma\in S$，(2) 的单个对象原像 $\overline{\mathfrak B}_\gamma$ 属于 $M_\gamma$。限制 $j_\gamma$ 到该结构即得所需的真初等图。保留指定常元，固定 $X\cup\gamma$，把 $\gamma$ 送到 $K$。不同层的图经 $l_{\eta\gamma}$ 相容。故原环境满足 $\mathsf{CondAct}(d)$，而且有真图版本。

令 $z\in H$，取任一套 (1) 的资料。对充分高的 $\gamma\in S$，有 $z\in H_\gamma$，且 $j_\gamma$ 固定 $z$。由 $\Delta>K+\omega$，有

$$
      (V_{\gamma+\omega}^{M_\gamma},\in,d,\gamma,z)
                             \equiv (V_{K+\omega},\in,d,K,z).
$$

所以原环境也满足 $\mathsf{SegAct}(d)$。

还有严格按模型表述的下界。固定一份旧的 77 资料 $\mathcal D$，任给序数 $\xi$，再用 (1) 覆盖 $(\mathcal D,\xi)$。于是 $\Delta>\xi$，且

$$
                          V_\Delta\models
                              \mathrm{ZF}+\mathsf{StatAct}(d).
                                                               \tag{3}
$$

因为整套旧资料都在 $V_\Delta$ 中，$H,K$ 完全一致，所有作为记录出现的 $M_\eta,g_\eta,C,\rho$ 都有充足的秩余量。小模型的满足关系绝对，低图、作用、正规性在这里正确，首跳族在低秩就可取得。旧的平稳集在 $V_\Delta$ 中仍平稳。这证得 (3)。

新资料的 $A$ 由 (1) 也满足 (3) 的理论，其每个 $M_\gamma$ 同样如此。因而得到

$$
 \mathsf{DirAct}(d)\ \Longrightarrow\
      \text{任意高的封闭秩段满足 }\mathrm{ZF}+\mathsf{StatAct}(d),
$$

其中“任意高”指无界多个。再接 [77 第三节](77-stationary-action-principle.md)，$\mathsf{StatAct}(d)$ 的一份资料已经给出满足两项较早原则的传递 ZF 模型。

## 四　上界也给出真正的传递集合模型

在 $10(d)$ 下，$W'$ 是高度 $L$ 的传递模型。若要在 $V_L$ 里面也看见传递集合模型，可在 $W'$ 内对每个 $\beta$ 取最小 $f(\beta)>\beta$，使 $V_\beta^{W'}$ 中每个 $z$ 都有一套 (1) 的见证在 $V_{f(\beta)}^{W'}$ 中。先给单个对象求最小见证秩，再用替换取上界即可，无需为每项挑见证。

$f$ 在外部是 $L\to L$ 的函数。取 $L$ 以下的封闭高度 $\Lambda>K+\omega$，使 $f[\Lambda]\subseteq\Lambda$。这类 $\Lambda$ 无界，因为 [24 第二节](24-finite-ordinal-parameters.md) 中封闭高度集属于正规测度 $p(D)$，而 $f$ 的闭点含闭无界集。这里 $f$ 可以是从整个 $W'$ 的定义在外部形成的表，不必是 $V_L$ 的元素。闭点集是 $L$ 的子集，正规性检验只用 $p$ 目标所含的低秩集合。

则 $V_\Lambda^{W'}\models\mathrm{ZF}+\mathsf{DirAct}(d)$。见证全部进入该段，所用 $V_\Delta^{W'}$ 仍是同一秩段，(1) 所需的所有检验都正确。这个传递集合模型属于 $V_L$。由 $V_d\prec V_L$，在 $V_d$ 中也有无界多个 $e<d$，各有传递集合模型满足 $\mathrm{ZF}+\mathsf{DirAct}(e)$。

## 五　为何必须分开环境

上述任一能用作用模型覆盖全部 $H$ 成员的原则，都直接排斥同一 $d$ 处有短外图。这包括 $\mathsf{SegAct},\mathsf{CondAct},\mathsf{StatAct},\mathsf{DirAct}$。

若有 $p_0:V_{d+1}\prec V_{L'+1}$ 临界点 $d$，由 [旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 取禁止一切非平凡低图通过的可数超滤列 $\vec D$。整列在 $H$ 内，因为每个 $D_n\subseteq\mathcal P(d)\subseteq X$，其余传递闭包只需 $X$、自然数和有限标签编号。取一份作用模型把 $\vec D$ 放入其中，再取非平凡作用固定该列。它固定每个 $D_n$。由 [74 第一节](74-one-normal-support-for-many-actions.md) 的对角论证，其低图固定点集属于每个 $D_n$，矛盾。

因此这里是从 $10(d)$ 取得**另一个传递模型**在同一 $d$ 上满足新原则。把两项直接放在同一宇宙、同一高度会矛盾。上下界均没有给出 10 的无条件相容性。
