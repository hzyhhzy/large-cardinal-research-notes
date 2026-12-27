# 52　任意类参数的平稳反射与低处结构的精确超积

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇由 [10](10-outer-measure.md) 推出一个在 $W'$ 中成立的原则。对所有类参数同时使用一张固定的低处结构表。各个参数本身的低处表示以及所用的测度可以变化。

采用 [30](30-hereditary-small-model.md)、[35](35-condensation.md) 的记号。令 $X=V_{d+1}$，$K=\Theta^{W'}(X)$，$H$ 为传递闭包可由 $X$ 的子集满射覆盖的集合所成的结构，$\mathcal C=\mathcal P(H)^{W'}$。取 35 的 $E:K\times X\to H$，按该篇的统一规则取，使它在 $V_L$ 中由 $d$ 定义。写

$$
             H_\gamma=E[\gamma\times X]\qquad(\gamma<K).
$$

以下带类量词的结构中，集合部分有成员关系，第二类对象为集合部分上的谓词，带有谓词求值关系。有限个谓词可用标签合并。

## 一　结论

在 $W'$ 中有一张固定表

$$
                    (\mathfrak M_\xi:\xi<d),\qquad
               \mathfrak M_\xi=(M_\xi,\mathcal B_\xi,\in),
               \qquad\mathfrak M_\xi\in V_d ,
$$

其中 $M_\xi$ 是传递集合，$\mathcal B_\xi$ 是它的一族子集。对**任意** $P\in\mathcal C$，有平稳多的正则基数 $\gamma<K$ 满足以下条件。

* 有 [51](51-stationary-complete-levels.md) 的完整前驱测度 $C$ 满足 $r(C)=R(C)=\gamma$。若预先指定 $Y\in D$，还可要求 $Y\in C$，并可加上该篇第二节对每个 $Z\in C$ 的秩等式。
* $H_\gamma$ 传递，$\operatorname{Ord}\cap H_\gamma=\gamma$。存在 $\mathcal B_C\subseteq\mathcal P(H_\gamma)$ 使

$$
              \prod_{\xi<d}\mathfrak M_\xi/C
                     \ \cong\ (H_\gamma,\mathcal B_C,\in).       \tag{1}
$$

两个论域都取所有代表函数模 $C$，且满足逐公式的完整超积真值定理。这里每个代表函数的图均可编码成 $V_d$ 的子集。
* $P\cap H_\gamma\in\mathcal B_C$，并且对每个两类量词公式 $\varphi$ 和任意有限集合参数 $\vec a\in H_\gamma^{<\omega}$，有

$$
  (H_\gamma,\mathcal B_C,\in,P\cap H_\gamma)\models\varphi(\vec a)
      \quad\Longleftrightarrow\quad
  (H,\mathcal C,\in,P)\models\varphi(\vec a).                     \tag{2}
$$

因此忽略其他类量词时，$(H_\gamma,\in,P\cap H_\gamma)\prec(H,\in,P)$。

在 (1) 中，超积结构及其传递坍缩不依赖额外的 $P$。$\mathcal B_C$ 由 $C$ 和固定表唯一确定。没有断言它包含 $H_\gamma$ 的所有子集，也没有断言任意成员向 $\mathcal C$ 有一个在 $W'$ 内给定的共同初等延伸函数。

## 二　在较大模型指定固定表

暂回 $V_L$，取 [51](51-stationary-complete-levels.md) 的 $T_p,\sigma$。整个 $W'$ 是在 $V_L$ 中由 $d$ 一致定义的内模型，$H,\mathcal C$ 都是由 $d$ 定义的集合。因此

$$
                    (H,\mathcal C,\in)\in T_p .
$$

取一张表满足 $p(\xi\mapsto\mathfrak M_\xi)(d)=(H,\mathcal C,\in)$。两类对象皆非空且结构有上述形式，这是从高处沿 $p$ 得到的 $D$ 几乎处处的事实。可在其他位置一律替换为某个固定的非空简单结构。表的图可编码进 $X$，所以该表属于 $W'$，且本身也在 $T_p$ 中。为得到这种表，只需在 $V_d$ 中逐个 $\xi$ 运行与 $V_L$ 中在 $d$ 处相同的定义，失败处给默认值。无需断言每个 $\xi$ 已有原 10 的见证。

## 三　首漏点处的计算

先只考虑 $P\in T_p\cap\mathcal C$。由 [30 第一节](30-hereditary-small-model.md) 的统一编号，

$$
        (T_p\cap H,\ T_p\cap\mathcal C,\ \in,\ P)
               \prec (H,\mathcal C,\in,P)
$$

在左侧按限制关系理解。确实，若带已有参数的存在要求有见证，就在 30 的编号中取存在适当 $X$ 输入的最小序数标签。该序数是唯一可定义的，故在 $T_p$ 中。任一合适的 $X$ 输入都已在 $T_p$ 中，于是读出的一个合格见证也在其中。这里同时允许集合量词和类量词。求值只用固定的集合结构及其满足关系。

由 $E$ 的满射性质，同样取最小可行序数标签得到

$$
                       T_p\cap H=E[\sigma\times X]=H_\sigma .
$$

该集合传递。若 $a\in T_p\cap H$，存在 $H$ 中的一个函数从 $X$ 的子集满射到 $\operatorname{tc}(\{a\})$，因该函数的图本身遗传小。由上面的初等性有这样的函数属于 $T_p$。所有求值输入均在 $T_p$，故 $\operatorname{tc}(\{a\})\subseteq T_p$。序数高度恰为 $\sigma$，由 $T_p\cap K=\sigma$。

对 $\prod\mathfrak M_\xi/D$ 的两类代表均作

$$
                          [f]_D\longmapsto p(f)(d).
$$

分别双射到 $T_p\cap H$ 和 $T_p\cap\mathcal C$，因任一该处成员都有代表，代表不合法的位置可按固定默认值修正。可令各 $M_\xi$ 和 $\mathcal B_\xi$ 都包含空集，因高处如此成立。每个固定公式在右侧大结构的真值，沿 $p$ 正好给出低处逐点真值属于 $D$ 的判定。结合前面的初等性，得到这里实际需要的完整超积真值定理，未使用一般 ZF 超积的无条件真值定理。

将 $T_p\cap\mathcal C$ 的每个成员限制到 $H_\sigma$。不同成员有一个在 $H$ 中见证不同的点，由初等性这样的点在 $H_\sigma$ 中也存在。所以得到 (1)，而任意给定 $P\in T_p\cap\mathcal C$ 的谓词被送到 $P\cap H_\sigma$，得到 (2)。

这些事实在 $W'$ 内也成立。所有代表函数均可编码为 $V_d$ 的子集，故两模型算出的商结构相同。集合部分的传递坍缩可由 $W'$ 中的良基递归唯一算出，类部分按对应的求值关系读出。故 $W'$ 可取到所需的同构和 $\mathcal B_D$，无需它含有外部图 $p$ 或整个 $T_p$。

## 四　从已在生成集中的参数推广到任意类

假设结论失败，就在 $W'$ 中有一对 $P\in\mathcal C$ 及 $K$ 上的闭无界集 $A$，使得 $A$ 没有合格的点。该失败要求在 $V_L$ 中由 $W'$ 的定义、固定的低处表、$d$ 及所指定的 $Y\in D$ 表达。只用 $Y$ 这一个参数，不在失败要求中提及 $D$。这些参数都在 $T_p$。

由 $W'$ 的统一编号，按第三节最小标签的论证，可将一对这样的反例 $P,A$ 取在 $T_p$ 中。于是 $A\cap\sigma$ 在 $\sigma$ 无界，故 $\sigma\in A$。但 [51](51-stationary-complete-levels.md) 给出所需的 $D$，且第三节在这里正可对 $P$ 使用。矛盾。

## 五　对类的猜测

对每个 $\gamma<K$，合并该层所有合格 $C$ 的 $\mathcal B_C$ 得 $\mathcal G_\gamma$。这里仅要求 (1) 及坍缩到指定的 $H_\gamma$，无需预先给出 $P$。则

$$
       \forall P\in\mathcal C\quad
           \{\gamma<K:P\cap H_\gamma\in\mathcal G_\gamma\}
                             \quad\text{平稳}.
$$

各 $\mathcal G_\gamma$ 都可由 $X$ 的子集满射覆盖。先用层内隔离集编号 $C$，再用第二份 $X$ 作为类部分的代表函数码，统一读出对应的类。两份 $X$ 合并即得，还给出按 $\gamma$ 统一的部分满射表。

这是一张每处允许一批候选的猜测表。其编号集 $X$ 不要求可良序，本篇没有把候选批降到单个猜测。
