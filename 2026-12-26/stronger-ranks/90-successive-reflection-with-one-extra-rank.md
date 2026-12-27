# 90　同一个后继层上界内的逐级反射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[89](89-shifting-over-all-high-parameters.md) 允许任意高参数。把入射图在多一后继层上的要求按类量词分级，可以在相同的 $10^+$ 上界内取得任意有限级的传递模型反射。不同级别还可在同一高度、同一支撑测度下同时实现。

## 一　多一层的规范作用

对封闭高度 $c$，用

$$
       M_c=V_{c+\theta},\qquad
       \mathcal S_c=(M_c,\mathcal P(M_c);\in,\mathord{\in}_{\rm class}),
                                     \qquad\theta=\omega\cdot 2
$$

表示二类变项结构，第一类是集合，第二类是 $M_c$ 上任意谓词。对 [86](86-cover-by-maps-with-the-same-image-measure.md) 的入射图 $t:M_a\prec M_L$，第二类上定义

$$
                    t^*(B)=\bigcup_{j<\omega}
                                t(B\cap V_{a+\omega+j}).
                                                               \tag{1}
$$

每个右侧截段都属于 $M_a$，且 $t^*(B)\cap V_{L+\omega+j}$ 恰为对应项。以后说 $t^*$ 在 $\mathcal S$ 上作用时，第一类仍用 $t$。

若 $B$ 是一个小定义域 $I\in V_a$ 上函数的图，值在 $M_a$ 内，可无界，则 (1) 正是逐点送出函数值的图。对每个截段，所得部分函数的定义域在 $V_a$，故在 $t$ 下不变，逐个取并即可。特别

$$
                   t^*(E^t)=E\qquad(t\in\mathcal T_E)
                                                               \tag{2}
$$

对 89 的整列表成立。若 $t$ 原是 $p^+:V_{a+\theta+1}\prec V_{L+\theta+1}$ 的限制，则 $t^*(B)=p^+(B)$，因为所有截段相同。

任意这样的 $t^*$ 对不含第二类量词的公式初等，允许第二类自由参数。用 [85 第二节](85-factorizations-at-every-proper-cut.md) 的真值集证明。带谓词的原子情形由 (1) 给出有界域上的真值集等式，第二类参数的相等由所有截段判定。布尔运算与集合存在量词照原证明，对单一有界参数域上的投影集列取并。整个论证仅使用真实秩段及其所有有界子集。

## 二　有限级别

用 $\Sigma^1_n$ 表示前置 $n$ 个交替的第二类量词块、首块为存在量词，其后跟任意第一类公式的形式，允许两类自由参数。空块可用哑变量补齐。令

$$
             \mathsf{El}_n(t)
  \quad\Longleftrightarrow\quad
            t^*:\mathcal S_a\longrightarrow\mathcal S_L
                            \text{ 对 }\Sigma^1_n\text{ 公式初等}.
$$

$\mathsf{El}_0$ 自动成立。定义 $\mathsf C_n(L,U,E)$ 为 89 的 $\mathsf{PredCover}$，用指定的 $E$，并只许用同时满足 $\mathsf{El}_n(t)$ 的入射图作覆盖。于是 $\mathsf C_0$ 正是指定谓词表的 89。

关键是下面的复杂度界。给 $I\in V_L$，函数 $f:I\to M_L$ 用第二类图表示，另给 $Y\in U$。令

$$
  \Psi_n(f,I,Y,L,U,E)\ \equiv\
   \text{“存在 }t\in\mathcal T_E\text{ 满足 }\mathsf{El}_n(t),
                \ \operatorname{crit}(t)\in Y,\ f[I]\subseteq\operatorname{ran}t\text{”}.
$$

则在 $\mathcal S_L$ 上可用 **$\Sigma^1_{n+1}$** 公式表示 $\Psi_n$。

详细核对如下。

1. $t$ 的图是第二类对象。除 $\mathsf{El}_n(t)$ 外，条件可在再给一张第一类语言的真值表后用第一类量词检验。此表是 $M_L$ 的一个子集，逐公式的递归等式保证它唯一且正确。源端 $M_a$ 及全幂集等都在 $V_L$ 内，所需的源端满足关系可直接用集合计算。故可把真值表与 $t$ 一起放进最初的存在块。
2. 对 $n\ge1$，有第二类自由参数的 $\Sigma^1_n$ 公式的**统一满足关系**仍能以 $\Sigma^1_n$ 表示。有限列第二类参数可用有限标签合成一个谓词，量词块也可如此合并。末端第一类矩阵的满足关系统一使用一张带这些参数的真值表。末块为存在时要求存在正确表且矩阵真，末块为全称时要求所有正确表均判真。两种写法等价，且都可把表并入末块。
3. 在已知 $t$ 为入射图时，$\mathsf{El}_n(t)$ 只须禁止某个 $\Sigma^1_n$ 公式在目标以像参数为真、在源端为假。向下反射逐级蕴含双向保持。确实，零级由第一节得出，若低一级双向保持，则本级源端的存在见证可由 $t^*$ 送出，余下矩阵用低一级及其否定处理。较低级的向下反射可补哑块得到。
4. 这个反例的存在是 $\Sigma^1_n$ 的。公式码与源端两类参数在 $M_L$ 内都是集合，源端失败可在第一类内验算，目标真值用第 2 步。目标的像谓词可由 (1) 直接代入第一类矩阵。若需跨过后续全称块，把首端存在选取的集合参数也用单元素谓词编码，同一存在块即可处理。于是 $\mathsf{El}_n(t)$ 可按 $\Pi^1_n$ 检验，和第 1 步合并给出所称的界。$n=0$ 只需第 1 步。

因 $U$ 是超滤，$\mathsf C_n$ 的覆盖等价于对每一批 $f$ 以及每个 $Y\in U$ 都有 $\Psi_n(f,I,Y,L,U,E)$。这样检验无需在第二类对象上另取一个全体好图的集合。

## 三　逐级反射

现在有

$$
 \boxed{\quad \mathsf C_{n+1}(L,U,E)\quad\Longrightarrow\quad
      \{a<L:\exists D,F\ \mathsf C_n(a,D,F)\}\in U .\quad}
                                                               \tag{3}
$$

更准确地，每一张第 $n+1$ 级合格图 $t$ 的源端都满足 $\mathsf C_n(a,U_t,E^t)$。

事实上 $P(a,U_t)$ 由 $t(U_t)=U$ 拉回。取源端一批 $f$、一个 $Y\in U_t$。在目标端对 $t^*(f)$、$I$、$t(Y)$ 用 $\mathsf C_{n+1}$，由它蕴含的 $\mathsf C_n$ 得 $\Psi_n$。因 (2)、$t(U_t)=U$ 和上节的复杂度界，沿 $t^*$ 正好能拉回这个 $\Psi_n$，得到所需的源端图。这里处理了值秩在 $a+\theta$ 共尾的 $f$。空输入的覆盖给出 (3)。

所有低处 $\mathsf C_n(a,U_t,E^t)$ 在 $V_L$ 中计算正确，故每一箭头都给出一个满足 ZF 和无界多个相应高度的**传递集合模型**。结合 86、89，

$$
           \mathsf C_{n+1}\Longrightarrow
           \mathsf C_n\Longrightarrow\cdots\Longrightarrow
           \mathsf C_0\Longrightarrow 10
$$

各处均可按这个意义理解，省略参数表示存在相应参数。

## 四　统一上界和极限处的共同测度

令 $\mathsf C_{<\omega}(L,U,E)$ 表示对相同的 $L,U,E$ 有 $\forall n<\omega\ \mathsf C_n(L,U,E)$。各级覆盖的见证图允许不同。这是外界关于集合结构的单一要求，可用集合满足关系量化所有公式码。

若 $10^+(d)$ 由 $p^+$ 实现，则取 89 的同一列 $E=E^p$、$D=U_p$。有

$$
                  \mathsf C_{<\omega}(d,D,E),\qquad
                  \mathsf C_{<\omega}(L,p(D),p^+(E)).
                                                               \tag{4}
$$

对每个 $n$，把 $\mathsf{El}_n$ 也写入好点检验。第二节保证这个检验在多一后继层的结构中可表示。$p$ 的规范作用就是 $p^+$ 本身，所以在目标侧通过该检验，源侧每个好点集仍属于 $D$。用 $p^+$ 搬运给出目标侧同级结论。对自然数 $n$ 的统一说法可在外界按公式码递归产生第 $n$ 级检验，并对两座集合结构的满足关系归纳验证。这里没有在 $\mathcal S_d$ 内定义所有级别共同的真值谓词。

(4) 的第一项已在 $V_L$ 中成立，再由 $V_d\prec V_L$ 得 $V_d$ 中有无界多个这样的高度。特别，产生整个有限层次的传递模型也只用同一张 $10^+$ 图。

在极限处还有下界

$$
 \mathsf C_{<\omega}(L,U,E)\quad\Longrightarrow\quad
 \{a<L:\exists D\ \forall n<\omega\ \exists F\
                         \mathsf C_n(a,D,F)\}\in U .
                                                               \tag{5}
$$

取统一表

$$
         Q=\{(n,b,D):b<L,\ \exists F\ \mathsf C_n(b,D,F)\}
                                                        \subseteq V_L .
$$

对每个 $n$，第 $n+1$ 级的合格图由第三节都满足 89 第三节的相应成员条件。它们都是同一 $\mathcal T_E$ 的子族，且各自给出全部覆盖。于是任何 $t\in\mathcal T_E$ 且 $Q\in\operatorname{ran}t$ 都使 $(n,a,U_t)\in Q$ 对全部 $n$ 成立。这就给出 (5) 的**同一张** $D=U_t$。只把 (3) 各级的高度集取交，不能直接得到这个共同测度。

目前 (5) 未使较低高度的所有 $F$ 相同。若强求同一张入射图对全部级别同时初等，其规范作用会在多一层上给出完全初等的图。上述上界证明只对每个有限级别分别反射，未作这样的统一选取。整个层次的结论为条件推导，没有独立证明 $10^+$ 或任一新层次的相容性。
