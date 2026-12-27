# 88　全系统的两种相容性可以一起取得

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[87](87-full-actions-on-the-cover.md) 第四节留下了高余量的问题。给入射图再加一个局部检验，仍用 [86](86-cover-by-maps-with-the-same-image-measure.md) 的同一个上界 $10^+$，就能在整个系统同时取得两种相容性。这一检验只对入射图自身截出来的表施加，毋须另给各阶段的自图族。

## 一　对每张图作检验

沿用 $\theta=\omega\cdot2$、$\mathcal T$、$I_t,I$。对每张 $t\in\mathcal T$ 及 $n<\omega$，有

$$
             R^t_n(i)=t(i)\restriction V_{a+\omega+n}
                    \qquad (a=\operatorname{crit}(t),\ i\in I_t).
$$

每张 $R^t_n$ 都属于 $V_{a+\theta}$，可作为 $t$ 的输入。考虑下面的原则 $\mathsf{CohCover}(L,U)$。

* $P(L,U)$ 成立。
* 存在一列 $R=(R_n:n<\omega)$，每项属于 $V_{L+\theta}$，使得仅使用下列入射图时，86 式 (2) 的全部覆盖仍成立。

$$
               \mathcal T_R=
               \{t\in\mathcal T:\forall n<\omega\quad
                                t(R^t_n)=R_n\}.
                                                               \tag{1}
$$

等价地，允许指定一个仍给出上述覆盖的子族，要求其中任意 $t<s$ 满足

$$
                         r_{ts}(R^t_n)=R^s_n\quad(n<\omega).
                                                               \tag{2}
$$

事实上，从 (1) 用 $s$ 的单射性即得 (2)。反向由覆盖得每两张图有共同上界，所以 $t(R^t_n)$ 与 $t$ 无关。作为子族的存在断言可能需要额外秩余量，下面只用 (1) 作正式表述。

## 二　上界保持不变

若 $10^+(d)$ 由 $p^+$ 实现，令 $p=p^+\restriction V_{d+\theta}$，$L=p(d)$，$D=U_p$。则

$$
                \mathsf{CohCover}(d,D),\qquad
                \mathsf{CohCover}(L,p(D)).
                                                               \tag{3}
$$

在源侧取

$$
            R_n=R^p_n,\qquad
            R^p_n(i)=p(i)\restriction V_{d+\omega+n}
                   \quad (i:V_d\prec V_d,\ F_i\in D).
$$

$R$ 可编码成 $V_{d+\theta}$ 的一个子集，因而属于 $V_{d+\theta+1}$。在目标侧检验 $p$ 这张入射图，只须

$$
                      p(R^p_n)=p(R_n)=p^+(R)(n)
                                  \qquad(n<\omega).
$$

第一步是源侧的定义，第二步由 $R_n$ 的秩有界及 $p^+$ 固定每个自然数得到。这里 $R$ 直接用自然数与表配对的函数图表示。

给定源侧任一小批输入 $f$，令 $Z_{f,R}\subseteq d$ 为 (1) 下的好点集。依 86 第二节，候选图、值域、初等性与此处的新增检验在多一后继层的结构中都计算正确。于是 $p$ 正好见证 $d\in p^+(Z_{f,R})$，故 $Z_{f,R}\in D$。沿 $p^+$ 搬运所得整个断言给出 (3) 的第二项。该证明没有要求 $p$ 在自己原有的层次上额外定义真值表。

## 三　同时沿实际包含和初等转移相容

仅假定 $\mathsf{CohCover}(L,U)$，固定 (1) 的 $R$，以下只用 $\mathcal T_R$。令

$$
             R(z)=\bigcup_{n<\omega} R_n(z) \quad(z\in I),
                  \qquad R^t(i)=t(i)\restriction V_{a+\theta}.
$$

记号 $R(z)$ 表示由整列所定的作用。直接取一张 $t\in\mathcal T_R$，按 87 第二节，$R$ 对整个 $I$ 给出 $V_{L+\theta}$ 上的初等自图作用，固定 $L$，延伸原图，保持复合和取值仍获许可的应用。任意一族原先的 07 响应都用这同一套作用提升，首跳集仍属于同一张 $U$。

任取 $t<s$，置 $a=\operatorname{crit}(t), b=\operatorname{crit}(s)$。对所有 $i\in I_t$，有

$$
\begin{aligned}
 R^s(r_{ts}(i))\restriction V_{a+\theta}&=R^t(i),&
 R(t(i))\restriction V_{a+\theta}&=R^t(i),\\
 R^s(r_{ts}(i))\,r_{ts}&=r_{ts}\,R^t(i),&
 R(t(i))\,t&=t\,R^t(i).
\end{aligned}                                                    \tag{4}
$$

上行由 87 第一节和 $R(t(i))$ 在 $V_L$ 上等于 $t(i)$ 得到。下行分别由 (2)、(1) 逐个有界余量搬运。尤其任一已给定的 $z\in I$ 和任一小批参数，都可在同一张 $t$ 上找到原像，此后 (4) 在全部更高阶段继续成立。对每个阶段新加入的许可自图也一样。

转移本身亦符合相同的局部检验。具体而言，$r=r_{ts}$ 有 $U_r=U_t,\ r(U_r)=U_s$，且

$$
                      R^r_n=R^t_n,\qquad r(R^r_n)=R^s_n .
$$

第一式利用 $r(i)=t(i)\restriction V_b$ 和 $a+\theta<b$，第二式就是 (2)。若 $u<t<s$，把三张图的转移看成指向 $b$ 的小图时，所有这些等式照旧成立。

## 四　所得下界

在 $V_L$ 中，86 第四节的所有结论仍成立。特别有

$$
     \{a<L:V_L\models 10(a)\}\in U.
$$

对每张 $t\in\mathcal T_R$，在 $V_L$ 中有无界多个 $b$ 和真正实现 $U_t$ 的外图 $r:V_{a+\theta}\prec V_{b+\theta}$。它们对于所有 $i\in I_t$ 的低端作用 $r(i)\restriction V_{a+\theta}$ **共同等于** $R^t(i)$。这里表 $R^t$ 的整列也属于 $V_L$，所以这种共同实现可在 $V_L$ 中表述。

因 (3) 的第一项在 $V_L$ 内绝对，得到传递集合模型意义下的两步界

$$
                   10^+\ \Longrightarrow\
                \mathsf{CohCover}\ \Longrightarrow\ 10.
$$

两步都可在所得模型中给出无界多个相应高度。第一步再用 $V_d\prec V_L$ 将 $d$ 处的见证反射到 $V_d$ 的任意指定下界以上即可。这里还未证明单独的 $\mathsf{Cover}$ 自动导出 (1)，亦未证明相邻原则间的相对一致性强度严格不同。
