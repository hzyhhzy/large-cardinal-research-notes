# 由极限底模和全部限制图的模有限类恢复交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [68](68-diagonal-support.md)–[69](69-choice-threshold.md) 的任一系统。对 $d\in\omega^\omega$ 令

$$
            \mathcal C(d)=\{p\in{}^\omega Y':p=^*r_d\}.
$$

注意 $x_m$ 总是按 68 中的有界图并来定义。$x_m$ 自身无须在 $B_\omega$ 中。整张 $\mathcal C$ 属于 $W$，因为每个 $B_n$ 内可对全部 $d$ 统一作出 $r_d$ 的尾部，允许任意有限改动即给出同一张表。

**定理。** $W$ 是含有 $B_\omega$ 的全部成员及 $\mathcal C$ 的最小传递 ZF 内模型。对 I1 或 I0 的 $L(T_n)$ 系统，写 $R=V_{\lambda'+1}^{B_\omega}$、$T_\infty=V_{\lambda+1}^W$，还有

$$
               W=L(R,\mathcal C)=L(T_\infty,\mathcal C).
                                                                    \tag{1}
$$

这类模有限参数与 [Koepke §3、§6](https://www.researchgate.net/publication/237471836_An_Iteration_Model_violating_the_Singular_Cardinals_Hypothesis) 中的序数逆像列类似。这里用的是秩入秩迭代中特定的、随位置变化的低图限制。

## 1. 从 $\mathcal C$ 取出最低层的像

设 $B$ 是任一含 $B_\omega$ 和 $\mathcal C$ 的传递 ZF 内模型。它包含各个 $r_d$，并可从 $r_0$ 的逐项临界点读出 $\vec\kappa$，其中 $0$ 表示常零函数。也可用 $B_\omega$ 中的 $\langle\lambda_j:j<\omega\rangle$。

在 $B$ 内让 $p$ 遍历各个 $\mathcal C(d)$，让 $\vec G$ 遍历 $B_\omega$ 中由 $(Y')^m\to R$ 的函数组成的全部表格。后者作为单个集合在 $B$ 内。按 68 式 (3) 取

$$
                   \bigcup_m \bigl(G_m(p|m)\cap V_{\kappa_m}\bigr).
$$

这些值的全体正好是 $T_\infty$。每个值只用 $W$ 中的参数，因而属于 $W$。反过来，68 对每个 $z\in T_\infty$ 给出这样的表示，表中取值不在 $R$ 的位置可统一改成空集。故 $T_\infty$ 整体属于 $B$。

记 $D_n=i_{n,\omega}|V_\lambda$。有 $x_n\circ D_{n+1}=D_n$，取任一输入，先选使它有定义的一段 $u_n$，再施 $i_{n+1,\omega}$ 即可。$D_n$ 临界点为 $\kappa_n$，所以

$$
               D_n|V_{\kappa_l}
                    =(x_n\circ\cdots\circ x_{l-1})|V_{\kappa_l}
                           \quad(l>n).
                                                                    \tag{2}
$$

且 $x_n(\lambda_j)=\lambda_{j+1}$，这是由 $x_n(D_{n+1}(\kappa_{n+1+j}))=D_n(\kappa_{n+1+j})$ 得到。

对 $f\in\omega^\omega$，要计算 $D_n|V_{\kappa_{n+f(n)}+1}$，在 (2) 取 $l=n+f(n)+1$。因输入秩小于 $\lambda$，用 $d(i)=1+\max_{j\le i} f(j)$，对所有涉及的 $i$，$r_d(i)$ 都覆盖相应计算所需的秩。任一 $p\in\mathcal C(d)$ 的相同计算仅可能改变有限个 $n$。

因此 $B$ 中可计算

$$
                \Phi(z)=
                  [\,\langle i_{n,\omega}(z):n<\omega\rangle\,]_{=^*}
                                    \quad(z\in T_\infty)
$$

作为 $R$ 值序列的全部有限变体。每个实际序列都在 $B$，用 68 式 (2)。识别公式如 [66 §1](66-germ-recovery.md)。给 $y\in{}^\omega R$，对每个 $f$ 和上段对应的任一 $p$，要求在所有充分大的 $n$，

$$
            y(n)\cap V_{\lambda_{f(n)}}^{B_\omega}
                       = D_n(z\cap V_{\kappa_{n+f(n)}}),
$$

右边用上述有限计算替代，有限个未定义处可略去。若 $y$ 有无穷多实际差异，每个差异都能在某个高度检出，取这些高度的下标组成 $f$ 即矛盾。所有实数在共同 $V_\lambda$ 中，故检验绝对。

## 2. 编号及关系

每个 $a\in W$ 在 $W$ 中都可由 $T_\infty\times\eta$ 的某个子集满射到 $\operatorname{tc}(\{a\})$，其中 $\eta$ 是序数。具体取 $\beta$ 界住相关秩，使用 69 的 $\phi_\beta$。由 68，任何 $\phi_\beta(z)$ 都含有形如

$$
                      \langle G_m(p|m):m<\omega\rangle
$$

的代表，$p$ 来自某个 $\mathcal C(d)$，表格来自 $B_\omega$，值域可截到 $V_{s(\beta)}^{B_\omega}$。实际只需将有限开头的坏项补成空集。表格的全体是 $B_\omega$ 中一个集合。若 $B_\omega$ 满足选择，它在该处有良序。另两种情形 $B_\omega=L(R)$，可用 $R$ 和序数编号。

在 $W$ 中有 $\lambda\to Y'$ 的满射。沿用 63 §2 的论证，取 $D_n|V_{\kappa_{2n}}$，各项在 $Y'$，整列在每个 $B_m$ 由尾部和有限项得到。它们的值域递增并覆盖 $Y'$，因为第 $n$ 项的值域是 $D_n[V_\lambda]\cap V_{\lambda_n}^{B_\omega}$。$V_\lambda$ 在 $Y'$ 已有 $\lambda$ 枚举。故上述 $p$ 及各个 $R$ 元素都可用 $T_\infty$ 的单个码给出。在 $W$ 将表格和 $p$ 的编号合并，再按 $\phi_\beta$ 求唯一原像即可。

现在设 $E\subseteq\eta\times T_\infty$ 在 $W$ 中。整列 $E_m=i_{m,\omega}(E)$ 在 $B$，因为 68 式 (2) 给出其表示，所需 $p,\vec G$ 都在 $B$。故

$$
           (\xi,z)\in E
             \iff \exists y\in\Phi(z)\
                    (\forall^\infty m)\ (s(\xi),y(m))\in E_m .
$$

这里 $s|\eta\in B_\omega$。同理可处理有限多个自变量。一切这样的 $E$ 都在 $B$ 中。因此将 $a$ 的传递闭包的等号、隶属和标记按上述编号拉回，在 $B$ 中取商和坍缩，得 $a\in B$。这证明最小模型断言及 (1) 第一个等式。

## 3. 只给最低底集和模有限类时恢复 $R$

在 $L(T_\infty)$ 中有 $Y'$ 及其 $\lambda$ 枚举。因为这两者在 $W$，可用 $T_\infty$ 的关系码共同给出，坍缩绝对。同一理由使得 $R$ 的每个成员及 $\langle\lambda_j:j<\omega\rangle$ 都在 $L(T_\infty)$。不能直接从这一点断言 $R$ 整体也在那里。

在 $L(T_\infty,\mathcal C)$ 中对 $y\subseteq Y'$ 作如下检验。对每个不减的正整数值函数 $d\in\omega^\omega$ 及 $p\in\mathcal C(d)$，要求在所有充分大的 $m$，对每个 $m<l\le m+d(m)$，

$$
       y\cap V_{\lambda_{l-m}}^{B_\omega}
            \in (p(m)\circ\cdots\circ p(l-1))\,''\,V_{\lambda+1}^{B_\omega}.
                                                                    \tag{3}
$$

右端的输入域是 $Y'$ 内的低秩段。由上述不减性及 $x_i(\lambda_j)=\lambda_{j+1}$，各限制足够计算整个右端，有限坏项可略去。

此检验等价于对于所有充分大的 $m$ 和所有 $l>m$，

$$
       y\cap V_{\lambda_{l-m}}^{B_\omega}
            \in (x_m\circ\cdots\circ x_{l-1})\,''\,V_{\lambda+1}^{B_\omega}.
                                                                    \tag{4}
$$

若有无穷多个 $m$ 见证失败，各取一个 $l$，以不减的实数函数 $d$ 逐点盖住相应的 $l-m$ 即在 (3) 检出。反向由有限改动立即得到。

若 $y\in R$，充分晚的 $m$ 可写 $y=i_{m,\omega}(z)$，$z\in T_m$。对任意 $l>m$，令 $s_0=D_l(z\cap V_{\kappa_l})\in V_{\lambda+1}^{B_\omega}$。则

$$
       (x_m\circ\cdots\circ x_{l-1})(s_0)
          =D_m(z\cap V_{\kappa_l})
          =y\cap V_{\lambda_{l-m}}^{B_\omega},
$$

得到 (4)。

反之，固定一个满足 (4) 的 $m$。因 $y\in W\subseteq B_m$，在 $B_m$ 中取 $z=\{v\in V_\lambda:D_m(v)\in y\}$，故 $z\in T_m$。对任一 $\eta<\lambda$，选择 $l>m$ 使 $\eta+1<\kappa_l$。由 (4) 取原像 $s_0$。按 (2)，$p_{m,l}=x_m\circ\cdots\circ x_{l-1}$ 和 $D_m$ 在 $V_{\kappa_l}$ 上相同。由隶属的保持反映得 $s_0\cap V_\eta=z\cap V_\eta$，因此

$$
       y\cap V_{D_m(\eta)}^{B_\omega}
              =p_{m,l}(s_0\cap V_\eta)
              =D_m(z\cap V_\eta).
$$

这些截段恒等式只需每个 $x_i$ 在有界输入上保持隶属、相对截断和秩，直接由 68 的有界段定义得到。遍历 $\eta$ 即有 $y=i_{m,\omega}(z)\in R$。于是 (3) 正好定义出整个 $R$，得 (1) 第二式。
