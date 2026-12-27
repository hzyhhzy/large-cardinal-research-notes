# 一个固定的平稳分割判定所有见证的生成关系

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $X=V_{\lambda+1},\ M=L(X),\ \theta=\Theta^M$，在同一外层 ZFC 背景考察原始 $H=L_\theta(X)$ 上的真见证。各见证的临界列上确界为 $\lambda$，在 $M$ 上均取 proper 延拓。写 $N_j=M[j]$，用作生成参数的是 $j|H$，等价地用 $j|\theta$。**没有共同首次极限底集或保持其参数的假设。**

令 $H^0=\operatorname{HOD}^M$，固定 [主稿 19 §1](../main/19-i0-nonreflection.md) 所用的 $H^0$ 中规范平稳分割

$$
       \langle B_\xi:\xi<\theta\rangle
          \quad\text{分割}\quad
       S=\{\alpha<\theta:\operatorname{cf}^{H^0}(\alpha)=\omega\}.
$$

分割可从 $\theta$ 在 $M$ 中定义，故每个见证作为集合固定这张表。使用的是序数定义的规范良序。各 $B_\xi$ 均是 $H^0$ 中的平稳集。

**定理。** 对任意见证 $j$，令 $I^j=I^j_{0,\omega}$。则

$$
 B_\xi\ \text{在 }N_j\text{ 中平稳}
       \quad\Longleftrightarrow\quad j(\xi)=\xi
       \quad\Longleftrightarrow\quad \xi\in I^j[\theta].         \tag{1}
$$

从而对任意两个见证 $j,u$，

$$
\begin{aligned}
 u|H\in N_j
   &\iff N_u\subseteq N_j
    \iff \operatorname{Fix}(j)\cap\theta
                 \subseteq\operatorname{Fix}(u)\cap\theta,\\
 N_u=N_j
   &\iff \operatorname{Fix}(j)\cap\theta
                 =\operatorname{Fix}(u)\cap\theta
    \iff I^j|\theta=I^u|\theta .                                  \tag{2}
\end{aligned}
$$

特别相同扩张必有相同的原始临界点和首次极限高度。其有限项版本中 [26](26-different-grounds.md) 的 $p$ 给出充分条件的一个实例，首次极限底集本身仍可不同。

## 1　平稳性和遗传最终固定

对一个见证 $j$，以下写 $N=N_j,\ I=I^j$，以及

$$
     \widehat I:N\to G=P[k]\subset M,\qquad
     \widehat s:G\to G'
$$

为其扩张首次极限和下一轮长为 $\omega$ 的内部迭代。$s=\widehat s|P$，故 $s|\theta\in G$。这些图的 $\theta$ 都相同。使用 [Schlutzenberg 定理 4.2、4.4 以及引理 6.2、6.4](https://arxiv.org/pdf/2006.01077#page=20) 和 [迭代 14 §§1、3](../iterations/14-shifted-nonreflection.md) 的相应结论。

有整个 $H^0\subseteq G$。理由是任何序数都被所有充分晚的有限移位固定。一个 $\operatorname{OD}^M$ 对象由有限个序数定义，故也最终固定。对 $H^0$ 的成员及其传递闭包内的每个对象分别应用，再用遗传最终固定即可。这里不需要为所有成员取共同的固定阶段。

此外，$M$ 中 $\theta$ 的每个 club 都包含 $H^0$ 中的一个 club。确实在 $M$ 中可从序数与一个 $X$ 参数定义给定 club 的下一点函数。将该参数放遍 $X$，对不产生相应函数的参数补零。逐坐标取这些值加一的上确界，仍小于 $\theta$，因为在 $M$ 中没有 $X\to\theta$ 的共尾函数。由此得到的序数函数属于 $H^0$，其极限闭点给出要求的 club。这是主稿 19 §1 的证明。因此每个 $B_\xi$ 在 $M$ 平稳，且 $G$ 的任一平稳子集在 $M$ 中也仍平稳。后一个方向用 $H^0\subseteq G$。

## 2　判定平稳块

若 $B_\xi$ 在 $N$ 平稳，取其中一点 $\alpha$ 是 $j|\theta$ 的极限闭点。这里用 $N$ 中 $\theta$ 正则，见 [主稿 21 §3](../main/21-shift-coloring.md)。因 $\alpha\in S$，它在 $M$ 中有共尾 $\omega$ 序列，所以 $j(\alpha)=\alpha$。于是

$$
                 \alpha\in B_\xi\cap j(B_\xi)
                         =B_\xi\cap B_{j(\xi)}
$$

给出 $j(\xi)=\xi$。

反过来，若 $j(\xi)=\xi$，所有较晚的移位也固定 $\xi$，故逐个固定 $B_\xi$ 作为一个集合。由于 $B_\xi\in H^0\subseteq G$，按引理 6.4 的极限计算，

$$
                  \widehat I(B_\xi)=\widehat s(B_\xi).
                                                                    \tag{3}
$$

事实上从任一有限阶段往极限取 $B_\xi$ 的像都相同，最终的像就是右侧。这里没有把整组分割的第 $\xi$ 块误作第 $I(\xi)$ 块，两边的下标相同正是因为 $I(\xi)=s(\xi)$。

在 $M$ 中取 $s|\theta$ 的极限闭点 club $C_s$。若 $\alpha\in B_\xi\cap C_s$，则它在 $H^0\subseteq G$ 中已有共尾 $\omega$ 序列，故 $\widehat s(\alpha)=\alpha$。因此

$$
                  B_\xi\cap C_s\subseteq\widehat I(B_\xi).
$$

左侧在 $M$ 平稳。右侧属于 $G$，并且作为 $\theta$ 的子集在 $G$ 中平稳，因为 $G\subseteq M$。沿 $\widehat I$ 的初等性回到 $N$，得 $B_\xi$ 在 $N$ 平稳，完成第一等价。第二等价是 [迭代 14 式 (2)](../iterations/14-shifted-nonreflection.md)。

## 3　比较生成模型

若 $N_u\subseteq N_j$，则 $N_j$ 中的平稳块一定在 $N_u$ 平稳，故由 (1) 得不动点集包含。反之若不动点集包含，$N_j$ 中已有一个在 $\theta$ 无界的 $u$ 不动点子集，即 $j$ 的全部不动点。由 $u$ 在 $V_\lambda$ 上的低码和这个集合，沿每个不动点上方的下一个好层，在 $N_j$ 内恢复 $u|H$，见 [主稿 01](../main/01-escape-and-stationarity.md)。低码在 $X\subset M$，无需把它另加到 $N_j$ 中。这得到 (2) 第一行。第二行再用严格递增枚举的唯一性。相同首次极限序数图具有相同临界点，且都把 $\lambda$ 送往相同的序数。

由同一方法对每个 $M\subseteq R\subseteq N_j$ 定义

$$
          C_R=\{\xi<\theta:B_\xi\text{ 在 }R\text{ 中平稳}\}.
$$

该集合属于 $R$，因为 $M=L(X)$ 及规范分割可由参数在 $R$ 中计算。它包含所有 $j$ 不动点，故在 $\theta$ 无界。对任意真见证 $u$，有

$$
                    u|H\in R\quad\iff\quad
                    C_R\subseteq\operatorname{Fix}(u).
                                                                    \tag{4}
$$

正向用 $N_u\subseteq R$ 及 (1)，反向再用低码和无界不动点。该判据只检验见证，不断言任意中间模型由其中的见证生成。

若额外知道 $u(X_*)=X_*$ 及 $u(k|\theta)=k|\theta$，则 [25](25-iterated-comparison.md) 的比较可用。在 (2) 的等值情形，按 [27 §1](27-incomparable-grounds.md) 的最小缺口论证，比较图在 $\theta$ 以下恒等，所以两边有相同 $W$。此处 (1)–(4) 本身未使用这两个假设，也未由它们自动推出低秩宇宙相等。
