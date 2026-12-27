# 一个独立的较早输入迫使全部更早输入落入值域

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [108](108-support-at-shared-roots.md) 的 $G\subset M$、$\vec x,\vec z$。在 $G$ 中写 $Q$ 为 $k$ 的种子测度，$\lambda_n=k^{\circ n}(\lambda)$ 及 $Y=V_{\lambda_*}^P$。对 $y\in X_*$ 低图，写 $R(y)=y^+[X_*]$。不合法输入的值域约定为空。

## 1　一个覆盖引理

在 $G$ 内，$Q$ 集中于满足下列条件的低图 $y$

$$
 y^+:X_*\to X_*\text{ 初等},\qquad y(\operatorname{crit}y)=\lambda,\qquad
                  y(\lambda_n)=\lambda_{n+1}\quad(n<\omega).        \tag{1}
$$

且对每个 $c\in X_*$ 都有 $(Q y)\ c\in R(y)$。这些只需在 $k|Y$ 种子处检验。这里 $\lambda,\lambda_n$ 在检验时取像，尤其临界点的像条件是 $k(\lambda)=\lambda_1$。同理 $Q$ 下临界点在 $\lambda$ 无界。

设 $U\in G$ 是 $X_*$ 上可数完备超滤子，集中于满足 (1) 的图。令

$$
                     D=\{c\in X_*:(U y)\ c\in R(y)\}.
$$

则

$$
                             D\in Q\quad\Longrightarrow\quad D=X_* .
                                                                    \tag{2}
$$

确实，对 $Q$ 意义下几乎所有 $x$ 有 $x\in D$，且 $x$ 满足 (1)。给定这样的一个 $x$，$U$ 意义下几乎所有 $y$ 满足 $\operatorname{crit}x\in R(y)$。该临界点小于 $\lambda$，所以 $\operatorname{crit}x<\operatorname{crit}y$。让 $x$ 的临界点在 $\lambda$ 中无界，得 $V_\lambda^P\subseteq D$。

设已知 $V_{\lambda_n}^P\subseteq D$，取 $c\in V_{\lambda_{n+1}}^P$。可取满足 (1) 的 $x\in D$ 且 $c\in R(x)$。写 $c=x(e)$，则 $e\in V_{\lambda_n}^P\subseteq D$。$U$ 几乎处处同时有 $x,e\in R(y)$，故 $c\in R(y)$，得到 $Y\subseteq D$。最后，$\lambda_n$ 在 $Y$ 高度共尾，$U$ 可数完备。对给定 $c\in X_*$，可使各个 $c\cap V_{\lambda_n}^P$ 同时在 $R(y)$ 里。各个原像按唯一性组成 $P$ 中的列，因为 $y,c,(\lambda_n)_{n<\omega}$ 均在 $P$，最后一列可从 $k|Y$ 计算。取并即有 $c\in R(y)$，得 (2)。

## 2　使用一个变量的两份样本

仍在 $G$ 中。设 $F:X_*^m\times X_*\times X_*^l\to X_*$ 满足

$$
  (Q^m\vec p)(Qx)(Q^l\vec t)\quad
     y=F(\vec p,x,\vec t)\text{ 满足 (1) 且 }x\in R(y),
$$

此处 $Q^m,Q^l$ 都是有序积。再假定

$$
 (Q^m\vec p)(Qx)(Qx')(Q^l\vec t)\quad
           F(\vec p,x,\vec t)=F(\vec p,x',\vec t).                \tag{3}
$$

则对任意固定 $c\in X_*$，有

$$
 (Q^m\vec p)(Qx)(Q^l\vec t)\quad
       \{c,p_0,\ldots,p_{m-1}\}\subseteq R(F(\vec p,x,\vec t)).
                                                                    \tag{4}
$$

固定几乎所有 $(\vec p,x)$，取 $U$ 为 $\vec t\mapsto F(\vec p,x,\vec t)$ 的 $Q^l$ 推前，仍可数完备。由 (3) 和关于 $x'$ 的值域假设得 $(Qx')(Uy)\ x'\in R(y)$，故 (2) 可用。特别可代入任何 $p_j$。此证始终未交换 $Qx'$ 和 $Q^l\vec t$。

## 3　实际泛型列

设 $\vec y\in M$ 是任一满足 (1) 的低图列。对充分大的 $a$，对所有 $i$ 同时有

$$
 \begin{split}
 & x_a\in R(y_i),\qquad J_a(y_i)=J_{a+1}(y_i)\\
 &\hspace{20mm}\Longrightarrow\qquad
                         x_j\in R(y_i)\quad(j<a).
 \end{split}                                                       \tag{5}
$$

先用 [103 §1](103-coherent-projections.md) 的同根读名，取 $G$ 中的一张函数表 $F_i$，使 $y_i=F_i(\vec x|l_i)$ 对所有 $i$ 成立。此处不需要 $\vec y$ 本身泛型，第一节只用了每项都是旧值。整表在 $G$，故从某处起被每个 $J_a$ 固定。由单项删除公式，(5) 的第二个假设此时就是

$$
       F_i(\operatorname{del}_a\vec x)=
                         F_i(\operatorname{del}_{a+1}\vec x),
$$

其中仍只读指定前缀，$\operatorname{del}_a$ 删除第 $a$ 项。若输入长度不足，先忽略新变量把长度补到 $a+1$。于是该等式正是相邻两个位置作 (3) 的检验。

把所有这些针对有限输入的真值，包括 (1)、$x_a\in R(y_i)$、两份删除的相等性和 $x_j\in R(y_i)$，收成一个实数。$M=G[\vec x]$ 不添实数，故该实数在 $G$。取 $\vec x$ 经过的一个树条件，强迫全部真值表如实。设其根长 $r$。对 $a\ge r$，在 $F_i$ 中代入根，接着只看有序积 $Q^m\otimes Q\otimes Q^l$，其中 $m=a-r$。条件树各有限层在相应积下测度一，故所强迫的每个有限检验在相应积下几乎处处成立，包括两个相邻位置的删除检验。

因此满足 (5) 两假设的下标对满足第 2 节的两个前提。按 (4) 可覆盖 $r$ 至 $a-1$ 的全部输入，并可将每个根上旧值作 $c$ 代入。由于有关结论也已经由同一棵树强迫其真值，就得到实际列上的 (5)。这种处理不用断言给定实际列满足此前选定的全部积大要求。

## 4　对共同项间支撑的限制

将 (5) 用于 $\vec y=\vec z$。若 $x_a=z_b$，则 $x_a\in R(z_i)$ 对 $i>b$ 成立。因此对充分大的 $a$ 有

$$
       i>b,\quad J_a(z_i)=J_{a+1}(z_i)
             \quad\Longrightarrow\quad F_i\cap(a+1)=\varnothing . \tag{6}
$$

这里 $F_i$ 恢复为 108 的最小支撑。确实由 (5) 及共同项，所有 $x_j\ (j\le a)$ 均在 $R(z_i)$。如 108 §2，可逐个剥掉这些在最左端的因子。

所以 108 式 (6) 中差值每下降一次，区间内必有一项 $z_i$ 满足

$$
                        J_a(z_i)\ne J_{a+1}(z_i) ,
                         \qquad a=a(n).                            \tag{7}
$$

更强的是，若 $h<n+1$ 且 $a(h)$ 足够大，$F_i$ 中有下标 $\le a(h)$，那么每个夹在这个下标与 $i$ 对应位置之间的较早共同项 $x_{a(h)}=z_{b(h)}$ 都有 (7) 的相应不等。反向把 $\vec x,\vec z$ 互换，在 $T$ 内从 $L$ 开始，得到上升时的对称必要条件。

现阶段不能由 $x_a\in R(z_i)$ 单独去掉 (6) 的等式假设。这里辨别的是 $z_i$ 作为低图参数能否沿一次删除反读，与 $w_i$ 作为高层真图在 $D_{\omega\setminus\{a\}}$ 中是否存在要分开处理。
