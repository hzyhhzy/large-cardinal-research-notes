# 在共尾性也可数的 Solovay 截段中得到普遍 Baire 树

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 $M\models\mathrm{ZF}+\mathrm{DC}+\mathrm{AD}_{\mathbb R}$ 中，取任一低于 $\Theta$ 的 Solovay 极限项 $\delta$，令

$$
       X=\mathcal P_\delta(\mathbb R),\quad
       H=\mathrm{HOD}_{X}^{M},\quad
       N=V_\lambda^H .
$$

$\lambda<\Theta$ 取高于 $\delta$ 及 [82](82-hod-enumerations.md) 所用 $\eta$ 的任一在 $\mathrm{HOD}^M$ 中不可达的基数。按该稿末节有无界多这样的高度。

**命题。** $N$ 是含实际全部实数、实数集恰为 $X$ 的传递模型，满足

$$
           \mathrm{ZF}+\mathrm{AD}_{\mathbb R}
                          +\text{“每个实数集均普遍 Baire”}.
$$

对其任意集合强迫扩张，任意新离散棋盘上以 $N$ 的实数谓词解释的连续前像作为胜集的 $\omega$ 步游戏，都有一方的获胜弱准策略。若扩张有 DC，可取只记录实际走子的获胜准策略，棋盘良序时可取普通策略。此处 $\delta$ 的共尾性没有限制。

主要问题在于，当 $\delta=\theta_{\alpha+\omega}$ 时，$N$ 没有 DC。不能因为在 $N$ 中某个高棋盘的树没有分支就判定它良基，也不能直接在 $N$ 中逐个选取齐性系统的函数代表。下文将所需判断放在 $M$，只让小秩的序数树及有限节点映射回到 $N$。

## 1. 所用的小序数编码

对每个 $\xi<\delta$，有

$$
     \mathcal P(\xi)^M\subseteq H,\qquad
     \operatorname{otp}(\text{按最小 OD 码排序的全部 OD 子集 }
                                   U\subseteq\mathcal P(\xi))<\delta .   \tag{1}
$$

这里 OD 及序型均在 $M$ 中计算。取 $\theta$ 为大于 $\xi$ 的首个 Solovay 项。因为 $\delta$ 是极限项，$\theta<\delta$。按 [Caicedo 等，Lemma 2.2 证明末段](https://sites.math.rutgers.edu/~gs481/aim-pmax-square.pdf#page=7) 对 Moschovakis 编码引理的应用，有从实数到 $\mathcal P(\xi)$ 的满射，能从序数及一个 Wadge 秩严格小于 $\theta$ 的实数集定义。这即给出第一项，因为 $X$ 允许这样的参数及实数。该证明还给所列 OD 子集族的势以 $\theta$ 为上界。$\delta$ 是基数，故有第二项。

对 $M$ 中任一 $\kappa<\delta$ 和固定在有限幂 $\kappa^n$ 上的可数完备超滤 $\mu$，用序数双射把底集改为一个小于 $\delta$ 的序数。由 Kunen 定理，$\mu$ 在 $M$ 中序数可定义，见 [Goldberg 对 AD 和 $\mathrm{DC}_{\mathbb R}$ 下该定理的说明](https://math.berkeley.edu/~goldberg/Papers/UAFromAD.pdf#page=20)。对同一个无限 $\kappa$，把全部 $\kappa^n$ 放进 $\kappa^{<\omega}$，统一用一个小于 $\delta$ 的序数作底集。由 (1)，**可数多个**此类超滤的下标表也属于 $H$，因为整张表可以编码成某个小于 $\delta$ 的序数的一个子集。下标所指的对象由 $M$ 的定义检索，不要求 $H$ 自己能正确识别哪个对象是 $M$ 的第几个 OD 集。

## 2. 在外层取得覆盖树和弱齐性系统

$N$ 的 ZF、$\mathrm{AD}_{\mathbb R}$、实数幂集计算、每个非空集合在 $M$ 中有实数满射，均由 82 得到。给 $N$ 的一个偏序和一个实数集 $A\in X$。在 $N$ 中取 $A$ 及补集的半尺度。这里只需 $\mathrm{AD}_{\mathbb R}$ 下的 Suslin 性。序数树给出的左最分支也可作半尺度，而把半尺度换成各预良序的秩以后，其序和小于 $\delta=\Theta^N$，因为这是一个实数预良序的长度。由半尺度构造投影树时，逐层取一列实数见证只需 $\mathrm{DC}_{\mathbb R}$。于是 $A$ 及其补均有在 $N$ 中的投影树，辅助字母可用某个无限 $\kappa<\delta$。

在 $M$ 中用 [81 第 3 节](81-determinacy-rank.md) 的比较局及相对 HOD 闭包，得到全部 $N$ 中合法的逐位决定表和各个起点所用的获胜准策略表。没有用到 $N$ 中的 DC。由 [65](65-generic-interpretation.md) 的规则造出两棵树 $P^+,P^-\in N$，辅助字母可为任意集合。其性质是

* 在 $M$ 中每条分支所读出的实数都在相应一侧。特别地 $p[P^+]\subseteq A$，$p[P^-]\subseteq\mathbb R\setminus A$。
* 在 $N$ 的相应泛型扩张中，对每个实数，两个截面至少有一个非良基。这里只用有限位置可延拓和 $N$ 内各个稠密集的泛型性，见 65 第 3 节。

第一项要求在 $M$ 中对**所有**记录验证，因此用了 81 第 3 节的做法。第二项并没有要求 $N$ 中的泛型也对 $M$ 泛。

以下固定正侧 $P=P^+$，记补集为 $B$。取前面 $N$ 中的树 $T$，使 $p[T]=B$，辅助字母 $\kappa<\delta$。投影在 $M$ 中相同。事实上实数相同，且某截面若在 $N$ 中没有分支，因为辅助字母良序，就有秩函数，故不会在 $M$ 中新增分支。

在 $M$ 中用 Martin–Woodin 的定理，$\mathrm{AD}_{\mathbb R}$ 下每棵这样的树都弱齐次，见 [Trang，Definition 3.2 及 Theorem 3.1(ii)](https://sites.math.unt.edu/~ntrang/BorelCodes_10.pdf#page=8)。按有限实数串 $s$ 取可数族

$$
                 \{\mu_{s,i}:i\in I_s\},\qquad I_s\subseteq\omega ,
$$

由集中在 $T_s$ 上的可数完备超滤组成，视为 $\kappa^{|s|}$ 上的超滤。对每个 $x\in B$，可从中逐层选出良基的相容测度塔。列举这些可数族在 $M$ 中用 DC。由第 1 节，整张序数下标表是 $N$ 的一个参数。因此在 $M$ 中可用 $N$ 的参数定义该系统。

## 3. 只记录实际出现的商值，逐步补齐可数个测度

在 $M$ 中同步搜索 $P$ 和 $T$。按第 2 节及 $M$ 的 DC，得到秩函数 $\rho(s,z,t)$，其中 $(s,z)\in P$，$(s,t)\in T$。对每个 $(s,z)\in P$ 定义

$$
      f_{s,z}(t)=
          \begin{cases}
             \rho(s,z,t) & t\in T_s,\\
             0 & t\notin T_s .
          \end{cases}
$$

与 [73 式 (3)](73-universal-baireness.md) 相同，若 $(s',z')$ 延长 $(s,z)$ 一手，且 $\mu_{s',j}$ 投影到 $\mu_{s,i}$，则

$$
     [f_{s',z'}]_{\mu_{s',j}}
                   <[t\mapsto f_{s,z}(t\upharpoonright|s|)]_{\mu_{s',j}} .
                                                                    \tag{2}
$$

对固定 $s,i$，只给 $(s,z)\in P$ 所实际出现的 $[f_{s,z}]_{\mu_{s,i}}$ 编序数号，按商的良序从零起算，记为 $a(s,z,i)$。良序性在 $M$ 中由可数完备性和 DC 得到。所有这些编号共同有一个严格小于 $\lambda$ 的界。事实上 $(s,z,i)\mapsto a(s,z,i)$ 在 $M$ 中由 $N$ 参数定义，定义域在 $N$ 的一个集合内。由 [82 式 (1)](82-hod-enumerations.md) 值域序型小于 $\lambda$，而每一行所用的号已从零起无遗漏，故得到共同界。这样不需估计所有可能的高序数值函数的商有多大。

把式 (2) 的比较关系写在两行实际号之间。给两个编号，任取其代表作比较即可。投影关系保证与代表选择无关。此表、投影关系及整个编号函数均由 $N$ 中的参数在 $M$ 定义，且图的秩小于 $\lambda$，所以都在 $N$ 中。

定义序数辅助树 $R$。长度为 $n$、第一坐标为 $s$ 的节点须为每个 $m<n$ 和 $i\in I_{s\upharpoonright m}\cap n$ 记录相应一行的某个实际号。在已出现的两相邻行间，对每一对有投影关系且已记录的下标，要求满足 (2) 的严格比较。逐层不改动已填项，新填有限多个序数可以用一个序数编码。所有节点的秩和辅助字母有小于 $\lambda$ 的统一界，树属于 $N$。

有一个 $N$ 中的保长、保前缀映射 $P\to R$，保留第一坐标，把 $(s,z)$ 送到逐个填入

$$
                        a(s\upharpoonright m,z\upharpoonright m,i)
$$

的节点。故在任意 $N$ 的扩张中，$P_x$ 若非良基，$R_x$ 就有分支。因为无终点子树的像仍可延长，在序数字母上每步取最小许可字母即可。

反过来，在 $M$ 中若 $x\in B$ 而 $R_x$ 有分支，沿 $x$ 取第 2 节的良基相容塔。分支沿每一行最终都已给出该塔所用测度的号码。用 $M$ 的 DC 对这些号码逐一取函数代表。每对相邻的比较都在某个有限层经过检验，故给出沿该塔严格下降的序数函数商列，矛盾。于是 $p[R]^M\subseteq A$。

## 4. 在低模型中检验强迫结论

另一侧同理。所得 $R^+,R^-\in N$ 在 $M$ 中无公共投影点，因而在 $N$ 中也无公共投影点。两树使用序数辅助字母，在 $N$ 中同步搜索树若非良基就可逐次取最小许可字母得到分支。于是有秩函数，强迫后仍互斥。覆盖已由 $P^\pm$ 的覆盖和保前缀映射证明。对旧实数也有正确归属。若某个旧点的序数树截面原来没有分支，它已有秩函数，不可能靠强迫才产生分支。故 $N$ 中每个实数集都普遍 Baire。

给任意新连续前像，用 [66 第 1 节](66-forced-preimages.md) 的有限串读数游戏及 81 第 3 节在 $M$ 中取胜策并把只用实际有限记录的准策略表放回 $N$。该处对每个固定策略搜索无界输出、同时抄写所读实数的树，和本稿相反一侧的序数树在 $M$ 中没有公共投影点。由 $M$ 的 DC 同步搜索良基。这个良基性向下到 $N$，因为 $N$ 中若存在非空无极小元的节点集，$M$ 中也有。于是 $N$ 中对应搜索树可赋秩，排除错误的新对局。余下稠密答复法只用有限延长，给出弱准策略。扩张有 DC 时，用 [77 第 4 节](77-new-sections.md) 的比较局及实数结构传递得到进一步结论。

本稿的假设允许对每个外层实数谓词取足够高的 $\delta$，因为外层 DC 给 $\operatorname{cf}(\Theta)>\omega$，Solovay 序列极限项无界。与 [Sargsyan，Corollary 5.4](https://arxiv.org/pdf/2110.06075#page=18) 的相对 HOD 下切结论有交叠。这里未主张每个紧挨 $\delta$ 的下一个高度都可用。与该预印本所用迭代策略路线不同，上述证明的外部输入是确定性下的弱齐性、Kunen 可定义性、编码引理和 HOD 中高处不可达基数的存在。
