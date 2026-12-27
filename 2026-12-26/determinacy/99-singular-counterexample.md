# 反向次序的宽度三反例，奇异强极限版本

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZFC 中设 $\lambda$ 是奇异强极限基数，$\kappa=\operatorname{cf}(\lambda)>\omega$，$2^\lambda=\lambda^+$，并假设 $\square_\lambda$。则有一个二进制交替行棋游戏，长度 $\lambda$，按

$$
            (\mathsf U_{\lambda^+}a)(\mathsf U_\kappa i)\
                                      y\in O_{a,i}                 \tag{1}
$$

判定 I 胜，且双方都没有普通胜策。每个 $O_{a,i}$ 是一族各自只查三位的柱集之并。本稿不要求有不可达基数。

使用的组合性质如下。存在 $c:[\lambda^+]^2\to\kappa$，令

$$
                       D_i(a)=\{s<a:c(s,a)\le i\}.
$$

每个 $D_i(a)$ 的大小严格小于 $\lambda$，且若 $s<t$ 都在 $D_i(a)$ 中，则 $s\in D_i(t)$。这是局部小性和第二种次可加性。由 $\square_\lambda$ 得到它们可用 Todorčević 的结果，见 [Lambie-Hanson–Rinot，Definition 3.11 及 Lemma 3.14(2)](https://papers.assafrinot.com/paper36.pdf#page=13)。每个 $i<\kappa$ 再递归构造 $g_i:\lambda^+\to\lambda$，使

$$
                            s\in D_i(t)\Longrightarrow g_i(s)\ne g_i(t).
$$

到 $t$ 时只须避开少于 $\lambda$ 个早先颜色。特别地，每个 $D_i(a)$ 上 $g_i$ 都是单射。

## 1. 同时准备两组棋局

每轮按 $\xi<\lambda$ 排列，I 下一位，II 再下一位。分别把双方的 $\lambda$ 个位置编号为 $(i,j)\in\kappa\times\lambda$，各自任取一个双射。编号只用来指认某个实际位置，实际行棋次序仍是先前的轮次。以 $X_y(i,j),Y_y(i,j)$ 表示局 $y$ 中双方在那里所下的位。

由强极限性 $2^{<\lambda}=\lambda$，故每方策略至多 $2^\lambda=\lambda^+$ 个。列举它们为 $\langle\sigma_t:t<\lambda^+\rangle$ 和 $\langle\tau_t:t<\lambda^+\rangle$。按 $t$ 递归，作出 $W_t$ 和 $Z_t$ 两局，分别与 $\sigma_t$ 和 $\tau_t$ 相容。$W_t$ 是准备让 I 输掉的局，$Z_t$ 是准备让 II 输掉的局。

**先作 $W_t$。** 规定 II 在每个 $i<\kappa$ 和每个 $s\in D_i(t)$ 处满足

$$
                   Y_{W_t}(i,g_i(s))=1-Y_{Z_s}(i,g_i(s)).           \tag{2}
$$

因为 $g_i$ 在 $D_i(t)$ 上为单射，这些指令互不冲突。其余 II 位取零，I 依 $\sigma_t$。这些要求只涉及过去已经完成的整局。

**再作 $Z_t$。** 对每个 $i<\kappa$，在全部 $j<\lambda$ 中取两个不同的 $j^0_{t,i},j^1_{t,i}$，使

$$
        X_{W_s}(i,j^0_{t,i})=X_{W_s}(i,j^1_{t,i})
                      \qquad (s\in D_i(t)\cup\{t\}).                \tag{3}
$$

这些位置存在，因为考察的 $\lambda$ 个列向量长度小于 $\lambda$，不同向量数由强极限性严格小于 $\lambda$。给 I 的指令是

$$
                    X_{Z_t}(i,j^0_{t,i})=0,\qquad
                    X_{Z_t}(i,j^1_{t,i})=1.
$$

其余 I 位取零，II 依 $\tau_t$。两个下标按 $i$ 分开，不会冲突。

## 2. 一个三位柱同时排除所有指定的坏局

令 $P_{t,i}$ 表示以下三个要求给出的基本柱集

$$
 \begin{split}
                   X_y(i,j^0_{t,i})&=0,\\
                   X_y(i,j^1_{t,i})&=1,\\
                   Y_y(i,g_i(t))&=Y_{Z_t}(i,g_i(t)).
 \end{split}
$$

显然 $Z_t\in P_{t,i}$。取

$$
                           O_{a,i}=\bigcup_{t\in D_i(a)}P_{t,i}.
$$

若 $t\in D_i(a)$，则 $Z_t\in O_{a,i}$。反过来，对任意 $s\in D_i(a)$，都有 $W_s\notin O_{a,i}$。只须对每个 $t\in D_i(a)$ 分两种情况。

* 若 $s\le t$，有 $s\in D_i(t)\cup\{t\}$，由 (3) 已知 $W_s$ 不满足前两位的要求。
* 若 $t<s$，则 $t\in D_i(s)$，由 (2) 知 $W_s$ 不满足最后一位的要求。

对固定 $t$ 和任一 $a>t$，所有 $i\ge c(t,a)$ 都有 $t\in D_i(a)$。故 $Z_t$ 在 (1) 中胜，$W_t$ 在 (1) 中负。这就逐一排除了所有策略。

若不在意宽度三，也可令 $O_{a,i}$ 为 $\{W_s:s\in D_i(a)\}$ 的闭包的补。因为同一个 $P_{t,i}$ 已是不接触这批局的开邻域，这一改动保持所有证明所需的胜负值，还可以让 $O_{a,i}$ 对固定 $a$ 随 $i$ 递减。

## 3. 所得范围

本构造在可构造宇宙中对任意指定的不可数正则 $\kappa$ 都适用，可取 $\lambda=\beth_\kappa$。这里用到 GCH 和 Jensen 的方块原理。在别的 ZFC 宇宙中，可先取 $\lambda=\beth_\kappa$，以小于 $\lambda^+$ 闭的坍缩使 $2^\lambda=\lambda^+$，再用通常的方块强迫加入 $\square_\lambda$，可保持 $\lambda$ 及以下的序数列。关于后一项，可见 [下一稿](100-local-separation.md) 的直接构造和检验。

[98](98-small-closure-games.md) 在 $\kappa$ 后继且总长度小于 $\kappa\cdot\kappa$ 时给出正面结论。这里总长度为奇异强极限 $\lambda>\kappa$，故不冲突。
