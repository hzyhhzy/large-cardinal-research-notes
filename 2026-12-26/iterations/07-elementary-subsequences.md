# 子列基底的初等性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取 ZFC + I0 下 [03](03-prikry-presentation.md) 至 [05](05-sparse-iteration.md) 的系统。$M=L(X)$，$X=V_{\lambda+1}$，$N=M[J]$。对无限 $A\subseteq\omega$，$M_A=G[\vec x_A]$，$X_A=V_{\lambda+1}^{M_A}$。这里证明

$$
   (X_A,\in)\prec(X,\in).
   \tag{1}
$$

从而对每个严格递增 $f:\omega\to\omega$，05 的 $\Pi_f\restriction X$ 合成包含映射给出 $X$ 的初等自嵌入。$f$ 非恒等时得到 I1 见证。这里的结论只涉及基底，在 $L(X)$ 的全部序数层上不能类推。

## 1. 使用的事实及局部性要求

记 $\Theta=\Theta_X^M$。使用以下事实。

* 两模型满足 $\mathrm{ZF}+\mathrm{DC}$，有同一 $V_\lambda$、$\lambda$、$\Theta$，并各自有 $\operatorname{cf}(\lambda)=\omega$。具体地，可取 $\langle\kappa_{a_n}:n<\omega\rangle\in M_A$，其中 $a_n$ 递增枚举 $A$。
* 两模型中 $\Theta$ 均正则，见 [Schlutzenberg 命题 3.1](https://arxiv.org/pdf/2006.01077)。此外，$\Theta$ 是正则基数的极限。对每个 $\delta<\Theta$，$\mathcal P(\delta)$ 是各自基底的满射像。这是 I0 编码引理的结论，参见 [Goldberg 命题 4.7、定理 4.9、4.16](https://arxiv.org/pdf/2006.01084)。在 $M_A$ 中也可直接从 $M$ 用 $\Pi_f$ 搬运这些断言。下称一个集合为小集，若它是当前基底某子集的满射像。
* $j_b:M\to M$ 的临界点 $\kappa_b$ 趋于 $\lambda$，每个序数均被充分晚的 $j_b$ 固定。对 $j_b$ 固定的 $\delta<\Theta$ 有 $j_b\restriction\delta\in M$，用 $M$ 与 $N$ 的有界序数关系一致性，见 [Schlutzenberg 定理 4.2、4.4、6.5 及引理 6.4](https://arxiv.org/pdf/2006.01077) 及 05。令 $e_m=\Pi_{f_m}:M\to M_A$，其中 $f_m$ 枚举 $A\cup m$。它固定 $V_{\kappa_m}$，也最终固定每个序数，且对 $m'\ge m$ 有

$$
       e_m=e_{m'}\circ q,\qquad
       q=\mathop{\circ}_{b\in [m,m')\setminus A} j_b
$$

  右式中小下标先作用。

选任一在 $M_A$ 中的严格递增共尾列 $d:\omega\to\lambda$，要求 $d(0)>\omega$。对 $x\in X$ 写 $x[n]=x\cap V_{d(n)}$，有限元组逐坐标处理。

以下为每个固定公式 $\varphi(x)$ 给出树 $T_{d,x}$，同时给出各层的非空标签集 $Z_n$ 及其真可数完备滤子 $\mathcal F_n$。第 $n$ 层节点是 $\prod_{i\le n}Z_i$ 的某些元素，按延长排序。要求：

1. $Z_n,\mathcal F_n$ 的定义仅用 $\lambda$、有限个预先选定的序数参数、$d\restriction(n+1)$。第 $n$ 层节点集的定义额外只用 $x[n]$。定义指在本模型中的一阶定义，允许量化所有完整共尾列与所有基底元素。各 $Z_n$ 都是小集。根可另加。
2. 在当前模型中，$\varphi(x)$ 当且仅当 $T_{d,x}$ 有分支。只要有分支，对本模型任意给定的 $D_n\in\mathcal F_n$ 的序列，仍有分支每个坐标都在相应 $D_n$ 中。
3. 在 $M$ 中，给定有限层数 $n$ 及其 $d$ 前缀，对每个充分晚的 $j_b$，它固定所有 $Z_i,\mathcal F_i$（$i\le n$），且每个 $Z_i$ 各有一个属于 $\mathcal F_i$ 的集合，在其上 $j_b$ 逐点恒等。这里的大集须在 $M$ 中。有限段这么晚的 $j_b$ 的复合也有此性质，取交即可。

第 1、2 条同时在 $M,M_A$ 中成立，定义用相同的有限个序数参数。两模型中的标签域本身无须相同。第二条下称分支的保留性质。

## 2. 原子式、合取、存在量词

等式在每层比较低秩迹即可，取单点标签。对 $x\in y$，在首坐标猜一个自然数 $r$，其余坐标取单点。自 $n\ge r$ 起逐层验证

$$
   x[n]=x[r],\qquad x[r]\in y[r].
$$

首坐标取只由全域组成的滤子，故保留性质没有附加要求。存在这样的 $r$ 正好刻画隶属。

合取用两套标签逐层配对，滤子由两边大集的矩形生成。对存在量词 $\exists y\,\psi(x,y)$，在每一层附加一个 $y[n]\subseteq V_{d(n)}$ 的猜测，要求逐层相容，并在相应低秩迹上使用 $\psi$ 的树。新增坐标的滤子也只含全域。各层新增低秩对象均在 $V_\lambda$，故在第 3 条中充分晚的 $j_b$ 逐点固定这些域。保留性质由原树直接给出。有限积、可数并的大小计算及以下逐层挑选大矩形可用 $\mathrm{DC}$。

## 3. 取否定时只使用规范秩产生的类

已给定 $\psi$ 的树 $T_{d,x}$。对每一对 $d,x$，一棵无分支树在本模型良基，且其秩小于 $\Theta$。理由是节点集为小集，良基秩的值向下无缺口。还可同时界住所有 $d,x$ 的良基秩。事实上所有 $d,x$ 的参数域是小集，取每个参数的树秩（非良基时取零），这些秩的值域的序型小于 $\Theta$，再用 $\Theta$ 正则性即可。取一个小于 $\Theta$ 的不可数正则基数 $\delta$，严格大于此界。可以先在 $M$ 中取，再用足够晚的 $e_m$ 固定先前所有定义参数和 $\delta$，便知这个**对所有参数的界**在 $M_A$ 中也适用。

令

$$
   Y_n=\prod_{i\le n}Z_i,\qquad
   \mathcal E_n=\text{由各 }\mathcal F_i\text{ 的大矩形生成的滤子}.
$$

对 $r:Y_n\to\delta$ 取模 $\mathcal E_n$ 几乎处处相等的等价类 $[r]$。在第 $n$ 层只取以下等价类组成新标签集 $Z'_n$。

* 全部常值类。
* 对所有延续当前 $d\restriction(n+1)$ 的共尾列 $d'$、所有 $x'$ 使 $T_{d',x'}$ 良基、所有严格递增 $h:\delta\to\delta$，取

$$
       [h\circ\rho^{d',x'}_n].
$$

  其中 $\rho^{d',x'}_n$ 是该树的规范良基秩在第 $n$ 层的限制，对该层不合法的标签元组补零。

如此选取使 $Z'_n$ 只依赖规定的前缀。$h$ 的图可由 $\delta$ 的子集编码，故所有这些 $h$ 构成小集，$Z'_n$ 也小。**不需要**所有 $Y_n\to\delta$ 的函数或其商为小集。等价类本身作为集合可以很大。

对每个 club $C\subseteq\delta$ 置

$$
   B_C=\{[r]\in Z'_n:
      \{s\in Y_n:r(s)\in C\cap S^\delta_\omega\}\in\mathcal E_n\}.
$$

这与代表无关。它们生成真可数完备滤子 $\mathcal F'_n$，用常值类和可数个 club 的交即可验证。

新树 $T'_{d,x}$ 的节点为类的序列 $\langle[r_i]:i\le n\rangle$，要求对每个 $i<n$，

$$
  \{s\in Y_{i+1}:\ s\notin T_{d,x}\ \lor\
                  r_{i+1}(s)<r_i(s\restriction(i+1))\}\in\mathcal E_{i+1}.
   \tag{2}
$$

矩形滤子的投影性质保证这也与代表无关，并且只需规定的 $x[n]$。

若原树良基，则取规范秩，各层同时用同一 $h$ 重新标号，即得新树的分支。对给定的新滤子大集序列，取各自细化用的 $B_{C_i}$。$\bigcap_i C_i\cap S^\delta_\omega$ 在 $\delta$ 中无界，故可取 $h$ 的值域在其中，得到要求的保留性质。

若原树有分支而新树也有分支，选新分支的代表，再对 (2) 各选一个见证大矩形。固定每个旧坐标，把所有矩形对这个坐标的要求取交。由原树的保留性质，得到同时满足所有要求的一条旧分支。在其上代表函数的值构成严格递降的序数列，矛盾。故新树恰好表示 $\neg\psi$。

最后在 $M$ 检验第 3 条。对充分晚的 $j_b$，新定义参数均固定，且有 $D\in\mathcal E_n$ 其中每个点都被固定。取 $j_b\restriction\delta$ 的极限闭点 club $C\in M$。在 $C\cap S^\delta_\omega$ 上 $j_b$ 逐点恒等。若 $[r]\in B_C$，则在 $D\cap r^{-1}[C\cap S^\delta_\omega]$ 上

$$
       j_b(r)(s)=j_b(r(s))=r(s).
$$

所以 $j_b([r])=[r]$。这就完成公式递归。

## 4. 沿稀疏直极限搬运无分支性

固定 $x\in X_A$（允许有限元组）及 $d\in M_A$。以下对任意一棵上述树证明

$$
      M\models T_{d,x}\text{ 无分支}
        \quad\Longrightarrow\quad
      M_A\models T_{d,x}\text{ 无分支}.
   \tag{3}
$$

左边成立时，在 $M$ 令 $R_n:Y_n\to\Theta$ 为该树第 $n$ 层的规范秩，补零如前。

在外部取严格递增的 $m_n$，足够大使每个 $b\ge m_n$ 的 $j_b$ 对截至第 $n$ 层的标签满足第 3 条，并固定所有定义参数、$d\restriction(n+1),x[n]$。$e_{m_n}$ 也固定这些定义参数及低迹。写 $q_n$ 为从 $m_n$ 至 $m_{n+1}$ 间遗漏位置的有限复合，则在 $M$ 中有

$$
      \{s\in Y_n: R_n(s)\le q_n(R_n)(s)\}\in\mathcal E_n.
   \tag{4}
$$

确实有大矩形逐点固定于 $q_n$，在其上右侧的值为 $q_n(R_n(s))\ge R_n(s)$。结合原树逐边递降，对所得大集上的比较施以 $e_{m_{n+1}}$。因 $e_{m_{n+1}}\circ q_n=e_{m_n}$，令 $r_n=e_{m_n}(R_n)$，则这对 $r_n,r_{n+1}$ 在 $M_A$ 中满足 (2)。这里局部性保证不同 $e_{m_i}$ 使用同一个目标层定义，涉及的都是实际 $d,x$ 的前缀。每个 $r_n$ 的值都小于 $\Theta$。

现在还不能断言整列 $\langle r_n:n<\omega\rangle$ 属于 $M_A$。在 $M_A$ 构造树，其第 $n$ 层节点是由任意函数 $Y_i^{M_A}\to\Theta$（$i\le n$）组成的有限列，逐对满足 (2)。这是集合树，毋须限制它的小性。刚得到的 $r_n$ 在外部给出分支。若该树在 $M_A$ 中没有分支，由 $\mathrm{DC}$ 有序数秩，外部也不会有分支。因此 $M_A$ 中有这样的一列函数。利用保留性质，原树若在 $M_A$ 中有分支，就可选一条沿其序数严格递降的分支，如第 3 节，矛盾。这证明 (3)。

对 $\varphi$ 和 $\neg\varphi$ 的树分别应用 (3)，即得 (1)。若 $A\subseteq^* B$ 均无限，也有 $X_A\prec X_B$。对余无限 $A$，05 第 5 节给出 $X_A\ne X$。

## 5. 边界

该证明得到的自嵌入可同时实现任意严格递增的临界列下标替换，并满足 05 的复合律。若 $f$ 遗漏最小的 $b$，则限制到 $X$ 的临界点为 $\kappa_b$，因为 05 给出了低秩作用。映射 $\Pi_f\restriction X$ 等于其在 $V_\lambda$ 上的限制的通常正扩张，逐个截段取并即可。

当 $A$ 余无限时，$M_A\prec M$ 不可能（$X_A$ 与 $X$ 分别是从共同参数 $\lambda$ 定义的不同集合）。此时也不能从 $X_A$ 内的参数在 $X$ 上定义出 $X_A$。后者若成立会同 (1) 矛盾。
