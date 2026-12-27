# 任意有限应用与普通复合项在趋于恒等的变量上稳定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这一稿完全在原底集 $M=L(X)$、$H=L_\Theta(X)$ 上工作。允许 $N$ 中的真见证与恒等，均取 $H$ 上的图，必要时作 proper 延拓。写 $1$ 为恒等，约定 $1\cdot a=a$、$a\cdot1=1$。应用与普通复合的相容性、真图存在性用 [主 25](../main/25-mixed-ultrapowers.md)。只用 [主 02](../main/02-one-test.md) 的编码和 Ketonen 秩事实，以及 [主 22](../main/22-intersection.md) 的可数列闭包。

**定理。** 对任一固定有限项 $T$，允许应用、普通复合、任意固定真图及恒等作常量。若各变量的第 $n$ 次输入 $u_n$ 都满足

$$
              (\forall\xi<\Theta)(\forall^\infty n)\quad
                                   u_n(\xi)=\xi ,                  \tag{1}
$$

则 $T$ 的取值在每个 $\xi<\Theta$ 上最终等于把所有变量换成 $1$ 的取值。并且对每个固定有界序数域和固定的序数种子，所导出的整个超滤子最终相等。

例如，$J_n$ 可作为变量，任意固定 $a,b$ 给

$$
 \begin{aligned}
                (J_n\cdot a)\cdot J_n&\longrightarrow 1,\\
                (J_n\cdot a)\cdot b&\longrightarrow a\cdot b.
 \end{aligned}
$$

箭头取上段含义。这里并未断言在 $X$ 上所有点逐点最终相等。

## 1. 两类稳定

若 $a_n$ 逐序数最终等于 $a$，称其满足序数上的稳定。对 $\delta<\Theta$、$\beta<a(\delta)$ 记

$$
   U^a_{\delta,\beta}=\{A\in\mathcal P^M(\delta):\beta\in a(A)\}.
$$

这些超滤子在 $M$ 内且可数完备，见 [极限模型 13 §2](../limit-models/13-trace-extensions.md)。若另有

$$
                 U^{a_n}_{\delta,\beta}=U^a_{\delta,\beta}
                  \qquad\text{最终对每一固定 }\delta,\beta,       \tag{2}
$$

则记 $a_n\Rightarrow a$。图的可数列均在 $N$ 内，允许必要时由低码序列及唯一性恢复。对 $a=1$，(1) 自动蕴涵 (2)，因为固定的种子最终给主超滤子。

若 $i_n$ 满足 (1)，那么对每个 $\delta<\Theta$ 上的 $M$ 内可数完备超滤子 $U$，

$$
                             i_n(U)=U\quad\text{最终成立}.        \tag{3}
$$

说明一个界限问题。Ketonen 秩 $\sigma(U)$ 不必事先知道小于 $\Theta$。取 $\gamma<\Theta$ 使 $U\in L_\gamma(X)$，由主 02 的编码可行。$M$ 中集合

$$
       D=\{\sigma(V): V\in L_\gamma(X)\text{ 为 }\delta
                                   \text{ 上可数完备超滤子}\}
$$

由 $X$ 满射，因而序型小于 $\Theta$。$i_n$ 充分晚固定 $\delta,\gamma$，故固定 $D$，又最终固定 $\sigma(U)$ 在 $D$ 中的序号。因此最终固定 $\sigma(U)$。此时主 02 的 Ketonen 秩论证给 (3)。所用良基性见 [Goldberg 定理 7.13](https://arxiv.org/pdf/2006.01084#page=35)。

## 2. 三个封闭运算

设 $i_n$ 满足 (1)。则

$$
 \begin{aligned}
             i_n\circ a_n\Rightarrow a&\iff a_n\Rightarrow a,\\
             i_n\cdot a_n\Rightarrow a&\iff a_n\Rightarrow a,\\
             a_n\Rightarrow a&\implies a_n\cdot i_n\Rightarrow1 .
 \end{aligned}                                                     \tag{4}
$$

第一行的序数稳定双向由 $i_n(a(\xi))=a(\xi)$ 最终成立及单射性。对固定种子 $\beta$，$i_n(\beta)=\beta$ 最终成立，故 $(i_n\circ a_n)$ 与 $a_n$ 在此导出的超滤子最终恰好相同。

第二行的序数稳定用 $(i_n\cdot a_n)\circ i_n=i_n\circ a_n$。对固定 $\delta,\beta$，当 $i_n$ 固定二者且各图在 $\delta$ 处已稳定时，有

$$
                   U^{i_n\cdot a_n}_{\delta,\beta}
                           =i_n(U^{a_n}_{\delta,\beta}).
$$

这是对 $\mathcal P^M(\delta)$ 上的有界限制图取像，按定义域、种子及整个导出超滤子的集合公式计算。现在用 (3) 固定目标 $U^a_{\delta,\beta}$，正向与反向都成立。

第三行只需证逐序数最终恒等。给定 $\beta<\Theta$，取 $\delta<\Theta$ 使 $\beta<a(\delta)$，例如 $\beta+1$。置

$$
                    E_n=\{\xi<\delta:i_n(\xi)=\xi\}.
$$

各 $E_n\in M$，整列由主 22 也在 $M$ 中。由于每个 $\xi<\delta$ 最终在 $E_n$，$U^a_{\delta,\beta}$ 的可数完备性给 $E_n\in U^a_{\delta,\beta}$ 最终成立，否则取无穷多补集的交就会矛盾。由 (2) 得 $\beta\in a_n(E_n)$ 最终成立，即 $(a_n\cdot i_n)(\beta)=\beta$。

## 3. 用左复合联结各次代入

对图列取下述等价关系 $\sim$。一个基本步骤允许把 $a_n$ 换成 $i_n\circ a_n$ 或作反向替换，$i_n$ 满足 (1)。只允许有限多个这样的步骤。由 (4) 第一行，等价链任意一点若 $\Rightarrow a$，则全链如此。

若 $a_n\Rightarrow a$，则

$$
                        i_n\cdot a_n\sim a_n.                     \tag{5}
$$

事实上按 (4)，$b_n=i_n\cdot a_n\Rightarrow a$，又 $b_n\cdot i_n\Rightarrow 1$。用

$$
               (b_n\cdot i_n)\circ b_n=b_n\circ i_n=i_n\circ a_n
$$

即得 (5)。若原来只知 $b_n\Rightarrow a$，由 (4) 反向也有完全相同的结论。

现按项结构归纳证明输出列与相应的常值列 $\sim$。变量和常量显然。设两子项列分别与常值 $a,b$ 等价。先从常值 $a,b$ 出发，逐个沿等价链改动一个输入。链上各个输入都已知对相应极限有 $\Rightarrow$。对当前的两个输入 $p_n,r_n$，输出从首步的常值开始，只需保证每步保持 $\sim$。

* 普通复合时，左输入前添 $i_n$ 是给输出前添 $i_n$。右输入前添 $i_n$，则给输出前添 $p_n\cdot i_n$，此列由 (4) 第三行满足 (1)。反向同理。
* 应用时，右输入前添 $i_n$，由应用对复合的分配，仍是给输出前添 $p_n\cdot i_n$。左输入前添 $i_n$，由 $(i_n\circ p_n)\cdot r_n=i_n\cdot(p_n\cdot r_n)$，恰是把输出换为 $i_n$ 对输出的应用。此时用 (5) 及其反向，因为已知的一端由此前各步与常值输出等价。

故所有步骤均保持 $\sim$，归纳完成。由 (4) 第一行，最终输出满足要求的 $\Rightarrow$。这个证明不要求任意两个一般的 $\Rightarrow$ 收敛列可直接代入应用，只用与常值列间的有限联结。
