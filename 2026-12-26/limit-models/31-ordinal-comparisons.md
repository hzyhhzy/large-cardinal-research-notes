# 不动序数比较与所有可良序编码的迹

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

继续 [25](25-iterated-comparison.md)–[28](28-subbase-antichain.md)。$M=L(X)$，$I_0:M\to P=L(X_*)$，$G=P[k]$，$W=V_{\lambda_*}^P$。取

$$
           p=(J_1\cdot J)\circ J,\qquad \ell=\widehat I_0(p).
$$

每个无限 $A\subseteq\omega$ 给出 $\mathcal B_A\subsetneq X_*$ 及 $\mathcal G_A=L(\mathcal B_A,\ell|\theta)$。记 $\mathcal P_A=L(\mathcal B_A)$。

## 1　所有序数

有初等映射

$$
 F_A:\mathcal G_A\longrightarrow G,\qquad
 F_A(\mathcal B_A)=X_*,\quad
 F_A|\mathcal B_A=\mathrm{id},\quad F_A|\mathrm{Ord}=\mathrm{id}.    \tag{1}
$$

其限制也给出 $\mathcal P_A\to P$。这里模型都在 $M$ 中，类映射先在 $N$ 或 $Q_A$ 中定义。

先做 $A=\omega$。由 $N=M[p]$ 经 $\widehat I_0$ 得 $P[\ell]=G$。[25](25-iterated-comparison.md) 构造的 $F:G_p\to P[\ell]$ 因此恰以 $G$ 为目标。[27 §1](27-incomparable-grounds.md) 已得 $\theta$ 以下的结论，下面把最小遗漏论证用于整个序数类。

在 $M$ 上仍可取 $p=z\circ J$ 这个普通复合，其中 $z$ 是 $J_1\cdot J$ 的 proper 延拓。由 [Schlutzenberg 定义 2.7](https://arxiv.org/pdf/2006.01077#page=7)，若相应 sharp 存在，两因子均固定指定不可辨识元，故复合 proper。若不存在则直接由定义。因此

$$
               \operatorname{Fix}p\subseteq\operatorname{Fix}J
                            \quad\text{在全部序数上}.
$$

每个 $J$ 固定的序数 $\alpha$ 都在 $I_0$ 的值域。事实上所有后续移位也固定 $\alpha$，故 $I_0(\alpha)=s(\alpha)$，其中 $s=I_{\omega,\omega+\omega}$。由 $\widehat I_0$ 转移，$s|I_0(\alpha+1)$ 在 $\widehat I_0$ 值域中。取唯一原像得到 $\alpha$ 也在值域中。这是 [迭代 14 §3](../iterations/14-shifted-nonreflection.md) 的同一证明。

若 $F$ 的序数值域有最小遗漏 $\alpha$，则 $\alpha$ 由 $U=\widehat p$ 固定。这里只用在 $N$ 中定义 $F$ 的公式。按 25 §3 在 $U$ 的传递目标中，它给出的仍是同一系统删去第零项，故仍是同一张图。对全部序数的最小遗漏是一个一阶条件，不涉及把真类作为集合参数。于是 $\alpha$ 由 $J$ 固定，进而属于 $I_0[\mathrm{Ord}]\subseteq F[\mathrm{Ord}]$，矛盾。故 $F$ 在序数上恒等。

沿 [主稿 27](../main/27-expanded-sparse.md) 的扩张稀疏提升将这一证明送入 $Q_A$，目标仍是 $G$，得到 (1)。初等性逐公式对传递内模型的相对化使用。此处无需在 $M$ 内把 $F_A$ 定义成一个初等类。

## 2　可良序参数和 HOD

称一个集合可作序数编码，若它的传递闭包连同它本身一起可良序。若这个条件在 $\mathcal G_A$ 中成立，则 $F_A(z)=z$，且 $z\in G$。这是因为可用序数上的带标记良基外延关系编码它，(1) 固定每个序数及每个在源中的序数集，坍缩唯一。对其它参数，凡同时属于源并被 $F_A$ 固定的，也可用于下式。

设 $z\in\mathcal G_A$，$F_A(z)=z$。则

$$
       \operatorname{HOD}^{\mathcal G_A}_z
                    =\operatorname{HOD}^{G}_z .                 \tag{2}
$$

参数作为整体使用。由序数和 $z$ 定义的任何序数集，定义所给的对象在两边相同，因为 (1) 的作用是初等的且固定这些参数。遗传定义的集合用序数上的关系编码即得。对 $\mathcal P_A,P$ 同样成立。一般地，(1) 限制到以对应参数定义的内模型时也可照此使用，要求两边的模型及定义参数由该映射对应。

## 3　序数列看出严格差别

固定 $b:\lambda\to V_\lambda$ 为双射，设 $b_*=I_0(b)$，$\lambda_m=I_0(\kappa_m)$。$b_*$ 的平坦码与 $\langle\lambda_m:m<\omega\rangle$ 的平坦码均在 $I_0[X]$，由 [28 式 (4)](28-subbase-antichain.md) 属于每个 $\mathcal B_A$。这是因为 $I_0[X]$ 在所有 $x_j^+$ 的值域中。对 $x\in X_*$ 记

$$
        c(x)(m)=b_*^{-1}(x\cap V_{\lambda_m}^P).
$$

在 $G$ 中这是 $\lambda_*^\omega$ 的成员，且

$$
  x\in\mathcal B_A
    \iff c(x)\in\mathcal P_A
    \iff c(x)\in\mathcal G_A .                                    \tag{3}
$$

向右由共有的 $W,b_*,\langle\lambda_m\rangle$ 直接计算，向左取解码后的并，并用 $\mathcal G_A\cap X_*=\mathcal B_A$。

于是各 $(\lambda_*^\omega)^{\mathcal G_A}$ 两两不可比较，都是 $(\lambda_*^\omega)^G$ 的真子集。检验差异只需 [28 式 (1)](28-subbase-antichain.md) 的 $x_i,d_i$。这些模型有相同 HOD，也有相同的每个序数参数公式真值。这不意味着序数集相同，甚至可数序数列都可以区分它们。

## 4　另一种同理论现象

在原始 Prikry 扩张中，任意两个无限子列给出的 $M_A,M_D$ 对任意有限个 $G$ 参数有相同理论。若不然，在 $G$ 内取分别强迫相反陈述的条件。取实际泛型列足够晚的同一尾部，保证它的项属于两个尾集，且可接在两条有限 stem 之后。后者由对每个先前参数的细性大集及临界点终段条件给出。两列都泛型，见 [迭代 04](../iterations/04-intermediate-models.md)，且给出同一扩张，因为有限头部均属于 $G$。这与相反的强迫陈述冲突。因此对每个 $z\in G$ 有

$$
                    \operatorname{HOD}^{M_A}_z
                         =\operatorname{HOD}^{M}_z .
$$

这里用的是同一个参数 $z$，没有把稀疏映射的点像作为任意参数。特别对所有无限 $A$，用 $H=\operatorname{HOD}^M$ 定义的 $\operatorname{cf}^H=\lambda$ 层不会遇到 $Y_A$ 的聚点。若遇到，在 $M_A$ 中使用它的原见证，$\alpha$ 有实际共尾 $\omega$ 序列且是该见证的闭点，故被固定。规范的 $H$ 共尾表在 $\alpha$ 处将临界列送到 $\alpha$ 的共尾列，在其首项以上便无固定点，和 $\alpha$ 是不动点的聚点矛盾。这里用的是 [主稿 20](../main/20-single-nonreflection.md) 的轨道论证。
