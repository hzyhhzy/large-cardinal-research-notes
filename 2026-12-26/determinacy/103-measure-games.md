# 任意长度的实数游戏，按可数多个超滤极限判任意胜集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里“开”不再是限制。棋盘按任意序数 $\tau$ 排列，各处指定行棋人，动作均为实数。给一列至多可数多个 $\tau$ 上的可数完备真超滤，记这些不同的超滤组成的集合为 $\mathcal D$。规定

$$
                    y_D=\lim_D y(\alpha)\in\mathbb R
                         \qquad(D\in\mathcal D).
$$

这个记号表示 $y(\alpha)=y_D$ 在 $D$ 几乎处处成立。实数为 $\omega^\omega$ 时，逐位取常值再取可数交即证其存在唯一。用任意 $A\subseteq\mathbb R^{\mathcal D}$ 判定 I 是否获胜。允许主超滤，也允许整局超过任意事先指定的长度。

**定理。** 在 ZF、DC、$\mathrm{AD}_{\mathbb R}$ 下，对于每个 $\tau<\Theta$，所有这些游戏都有一方的普通胜策。在另外假设 $V=L(\mathcal P(\mathbb R))$ 及 $\Theta$ 正则或 $\operatorname{cf}(\Theta)=\omega$ 时，结论对**任意序数** $\tau$ 成立。

用到的外部结果是 [Goldberg，UA from determinacy，Theorem 4.13 和 Corollary 4.19](https://math.berkeley.edu/~goldberg/Papers/UAFromAD.pdf#page=18) 以及 [第 88 稿](88-fixed-length-equivalence.md) 所引 Martin–Woodin 固定可数长度确定性。下面也给出一个不提 UA 的确切等价。

## 1. 严格前缀上的预测

对同一 $\tau$ 上两个可数完备超滤 $E,D$，写 $E\prec D$，若有一列函数

$$
       G_\alpha:2^\alpha\to 2,\qquad \alpha<\tau,
       \qquad
       B\in E\ \Longleftrightarrow\
             \{\alpha:G_\alpha(B\cap\alpha)=1\}\in D               \tag{1}
$$

对每个 $B\subseteq\tau$ 成立。这是对超滤的超 Lipschitz 可归约。$\prec$ 传递，由代入即可。它不可自反，否则递归使 $B(\alpha)=1-G_\alpha(B\cap\alpha)$ 就矛盾。超滤对补集自对偶，故这里只用一个规约函数。

Ketonen 序的严格比较给出 (1)。若 $E$ 是相对于 $D$ 的一列超滤 $E_\alpha$ 的极限，且 $E_\alpha$ 在 $D$ 几乎处处集中于 $\alpha$，对 $B\cap\alpha$ 测试它是否在 $E_\alpha$ 中即可。故 UA 所给 Ketonen 线性和良基性给出所需的 $\prec$ 良序。参见 [Goldberg，Theorem 3.7、3.8、3.12](https://math.berkeley.edu/~goldberg/Papers/UAFromAD.pdf#page=11)。

即使只假设 $\prec$ 线性，在 AD 加 DC 下它也良基。若 $D_{n+1}\prec D_n$，取相应的 $G^n_\alpha$。对每个 $r\in 2^\omega$ 同时按 $\alpha$ 递归

$$
         B_n^r(\alpha)=G_\alpha^n(B_{n+1}^r\cap\alpha)
                                      \mathbin{\mathrm{xor}} r(n).
$$

记 $v_n^r=\mathbf1_{B_n^r\in D_n}$，由 (1) 有 $v_n^r=v_{n+1}^r\mathbin{\mathrm{xor}} r(n)$。若 $r$ 改变一位 $n$，从 $n+1$ 起的全部 $B_k^r$ 不变，因而 $v_0^r$ 改变。所得实数集不具有 Baire 性质，矛盾。这个论证是 [Goldberg，第 3.4 节的翻位集论证](https://math.berkeley.edu/~goldberg/Papers/UABook.pdf#page=59) 的超滤情形。

(1) 还给出实数版本。把每个实数编码为一个二进制串，取固定解码，分别对每位应用 (1)。对任一真实 $y$，得到的 $G_\alpha^*(y\upharpoonright\alpha)$ 在 $D$ 几乎处处等于 $y_E$。由可数完备性，这对一个固定可数族的全部以前读数也能在 $D$ 几乎处处同时成立。

## 2. 主游戏只有按超滤次序排列的可数多手

把 $\mathcal D$ 按 $\prec$ 排成可数良序。辅助局在每个 $D$ 下一个实数，行棋人由原行棋人在 $D$ 下的常值指定。终局直接按给定的 $A$ 验收。这个可数序型的实数局由固定可数长度的确定性可判。

给每个 $D\in\mathcal D$ 一份 $S_D\in D$，使各 $S_D$ 两两不交，且所有 $\alpha\in S_D$ 的行棋人都是辅助局在 $D$ 处的行棋人。为此每对不同超滤取一个分离它们的集合与其补，再沿各超滤取可数交。对全部有序对 $E\prec D$ 也一起取得第 1 节的预测函数。这里只用可数选择。

若某方在辅助局用策略 $\sigma$ 获胜，就在实际每个属于这方的 $S_D$ 内如下行棋。在 $\alpha\in S_D$，由此前的全部动作计算每个 $E\prec D$ 的预测值，使用 $\sigma$ 对这份预测历史在 $D$ 处给出的实际答复。其余位置下固定缺省实数。在预测历史与己方策略不相容处也可补缺省值。

任给一份相容的实际终局 $y$，对每个 $D$，$D$ 几乎处处对全部以前的读数同时预测正确。按 $\prec$ 归纳，$(y_D:D\in\mathcal D)$ 就是一局依照 $\sigma$ 的辅助局。因此胜方的策略转换为原局普通胜策。这个证明不要求各 $S_D$ 在 $\tau$ 上按先后排列。

## 3. 对应的反向结论

在 ZF 加 DC 下，以下两条等价。

1. 开头的任意序数长度、按可数多个超滤极限读任意胜集的实数游戏都确定。
2. $\mathrm{AD}_{\mathbb R}$ 成立，且对每个序数 $\tau$，$\tau$ 上的可数完备超滤在 (1) 下线性可比。

正向先取长度 $\omega$ 的主超滤。再对任意相异 $D,E$ 取 $S\in D$ 使 $\tau\setminus S\in E$，在 $S$ 处 I 下二进制，在补集处 II 下二进制，I 胜的条件为两个极限位相等。二进制可由实数第一位的奇偶实现，模拟时对方取固定的对应实数代表。若 I 有胜策，把对手在补集上的位按 $B$ 给定，递归生成己方此前的动作，则 I 在每个 $\alpha\in S$ 的位只读 $B\cap\alpha$，而其 $D$ 极限恰好是 $B$ 的 $E$ 判定。这就是 $E\prec D$。若 II 有胜策，交换双方再对输出取反即得 $D\prec E$。这一步与 [96 第 1 节](96-reversed-pair.md) 的比较游戏同源。反向正是前两节。

不能由这条等价直接把 (2) 中的线性可比替换为一般的 Ketonen 可比。所需方向是 UA 给出超 Lipschitz 线性，从而给出本稿的所有游戏确定性。关于两种序在一般模型中可以不同，见 [A note on the Ketonen order and Lipschitz reducibility between ultrafilters](https://www.sciencedirect.com/science/article/pii/S0168007226000886)。

## 4. 读取有限或可数个坐标元组

可额外给定任意集合 $I$ 上的可数完备超滤 $\mu$，以及可数多个位置函数 $f_j:I\to\tau$。将

$$
                  \lim_\mu \langle y(f_j(i)):j<\omega\rangle
$$

作为一个序列读数，仍只有可数多个这样的读数。它逐个分量等于 $y_{(f_j)_*\mu}$，且对 $\mu$ 几乎所有 $i$ 全部分量同时相等。故仍由定理处理。原始超滤本身不必在序数上，比较只用于它的序数像。对元组作任意实数值计算再取极限也一样，可数交已使整个输入常值。
