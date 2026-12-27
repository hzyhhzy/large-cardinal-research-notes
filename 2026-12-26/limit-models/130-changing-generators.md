# 逐步更换生成见证的首次极限

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

仍设 $M=L(X)$，$N=M[J]$。令 $\mathscr K$ 表示所有在 $N$ 中有生成见证的模型 $K=M[v]$，其中 $v$ 是原底集的真见证。这里 $K$ 给出的是类，用 $v|H$ 作为集合码。对每个 $K$，写

$$
  \mathcal A_K=\{w:w\text{ 为原底集真见证且 }M[w]=K\},\qquad
  C_K=\operatorname{Fix}w,\qquad I_K=\operatorname{enum}(C_K).
$$

最后两个类指全体序数上的作用，与 $w\in\mathcal A_K$ 的选择无关，见 [127](127-global-stationary-spectrum.md)。取低图时用 $w$ 的集合码，写出任意秩的像时都取 proper 延拓。$I_K$ 正是以 $K$ 的任一生成见证迭代到 $\omega$ 的序数图。

**定理。** 从 $K_0=N$ 开始，逐步任取

$$
         w_n\in\mathcal A_{K_n},\qquad
         p_n=\widehat w_n:K_n\longrightarrow
                 K_{n+1}=M[w_n\cdot w_n].
$$

无需各 $w_n$ 来自同一个固定见证，也无需整列提前在 $N$ 中给出。则

$$
 \boxed{\begin{gathered}
  C_{K_0}\subseteq C_{K_1}\subseteq\cdots,\qquad
           \bigcup_{n<\omega} C_{K_n}=\mathrm{Ord},\\
  \text{直接极限良基，且 }\
      p_{n,\omega}|\mathrm{Ord}=I_{K_n}\qquad(n<\omega).
 \end{gathered}}                                                    \tag{1}
$$

尤其对给定序数 $\gamma$，沿每一条这种分支都从某个有限阶段起有 $\gamma\in C_{K_n}$。更强地，在每个 $K$ 内都有一个统一定义的序数函数 $r_K$，在 $C_K$ 上为零，其他点取正值，且每次合法换步都满足

$$
       \gamma\notin C_K\quad\Longrightarrow\quad
            r_{M[w\cdot w]}(\gamma)<r_K(\gamma).
                                                                    \tag{2}
$$

## 1　坏分支的树

给定 $K,\gamma$，在 $K$ 中取树 $\mathcal T_K(\gamma)$。根是空列，非空节点是可在 $K$ 起步的有限选择 $w_0,\ldots,w_{n-1}$，要求每一步 $w_i(\gamma)>\gamma$。阶段内的生成条件是集合检验。若当前阶段有给定码 $v$，则 $M[w]=M[v]$ 只需 $w\in M[v]$ 且 $v\in M[w]$。起始 $K$ 内也可直接要求每个集合都在 $M[w]$。相应的 $X,\lambda,H$ 均随有限步保持。各步对见证的真性检验使用同一底和同一图。计算 $w(\gamma)$ 用 $M$ 的 proper 超幂，所以在含这个参数的各模型之间相同。

因此在 $K$ 的一条合法边 $w$ 之后，接续树恰是下一模型 $K'=M[w\cdot w]$ 内定义的 $\mathcal T_{K'}(\gamma)$。这是同一个集合，没有把下一模型中存在序列的断言直接转移到外部。

假设在 $K$ 内存在使这棵树非良基的 $\gamma$，取最小者。至少一条首边 $w$ 后面的接续树非良基。否则各棵接续树的唯一序数秩标号可以在 $K$ 中收集，给根再赋一个秩即可。于是 $\mathcal T_{K'}(\gamma)$ 在 $K'$ 中也非良基，因为 $K'\subseteq K$，其中若有秩标号，$K$ 可原样使用。

但最小坏点由只用保持参数的同一公式定义。由 $p=\widehat w:K\to K'$ 的初等性，$K'$ 内最小坏点是 $w(\gamma)>\gamma$，矛盾。故每棵树都良基。取根秩作 $r_K(\gamma)$，得 (2)。此证明不需把任何外部给定的无穷分支放回 $K$。

## 2　相容的序数值域

每一步皆有

$$
         I_{K'}(p(\alpha))=p(I_K(\alpha))=I_K(\alpha).
                                                                    \tag{3}
$$

第一个等号是统一定义的初等性，第二个因 $I_K(\alpha)\in C_K$。因此各个值域按包含递增。若一个序数被每个值域遗漏，则 (2) 给出无穷严格下降的序数列，矛盾。

现在将第 $n$ 阶段的序数代表 $(n,\alpha)$ 送往 $I_{K_n}(\alpha)$。由 (3) 在商上良定义，且保持和反映严格序。刚证明了满性，所以极限的序数良基坍缩恰由此给出。整体极限按各代表的秩取相应序数像，得到良基性。各代表的前驱可取在其所有较晚像的传递闭包内，故极限是集合型的。传递坍缩后即得 (1)。

## 3　任意分支的序数参数理论

记 (1) 中的极限为 $K_\infty$，给每一阶段任选 $v\in\mathcal A_{K_n}$，记以 $v$ 不再换见证的内部首次极限为 $G_n^v$，相应映射为 $e_n^v$。对任意有限组序数 $\vec\gamma$，充分晚的每个 $n$、每个这样的 $v$ 和每个 $b\in K_n$ 满足

$$
 K_\infty\models\varphi(\vec\gamma,p_{n,\omega}(b))
     \quad\Longleftrightarrow\quad
 G_n^v\models\varphi(\vec\gamma,e_n^v(b)).                            \tag{4}
$$

事实上充分晚时 $\vec\gamma\in C_{K_n}$ 逐项成立，故两边均可用 $I_{K_n}$ 反读出同一组序数参数，回到 $K_n$ 比较。这里逐公式使用初等性，界 $n$ 本身只与分支和有限组序数有关。

若只允许每步从有限个候选中选择，或所考察的分支形成一棵有限分叉树，则对固定的 $\vec\gamma$ 有一个适用于整棵树的有限界。否则由有限分叉树引理，某个参数可一直遗漏，违反 (1)。在任意分叉情形本文只给 (2) 的序数界。

特别地，对任意一个有限的初始生成见证族，每一步在当前模型选它们的一个搬运像，(4) 的界可与整条选择列无关。若所有允许的步都保持同一个初始首次极限模型作为相对化的类，则 (4) 也直接给该分支极限与这个模型的共同序数参数理论，如 [128](128-base-only-theory.md)。没有保持条件时，(4) 比较的是**当前阶段**的 $G_n^v$，不预设它是起点的某个极限。
