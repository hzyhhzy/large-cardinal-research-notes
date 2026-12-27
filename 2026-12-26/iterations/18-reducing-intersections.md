# 任意提升子列的交与有限交的等价性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [15](15-finite-lifts-and-forcing.md)、[16](16-quotient-genericity.md)、[17](17-ordinal-root-test.md) 和上一级的 [22](../main/22-intersection.md)、[26](../main/26-independent-roots.md) 至 [29](../main/29-support-of-lifts.md)。$S=\langle v_i:i<\omega\rangle$，$D_A=L(X,S_A)$，$O_F=L(X_*,k|\Theta,S_F)$ 对有限 $F$ 取用。$T_i=D_{\omega\setminus\{i\}}$。$H_r:N\to O_{[0,r)}$ 是 28 的混合极限。

**结论。** 以下四者等价。

1. 对所有 $A,B\subseteq\omega$ 有 $D_A\cap D_B=D_{A\cap B}$。
2. 对有限 $F,H\subset\omega$ 有 $D_F\cap D_H=D_{F\cap H}$。
3. 对有限 $F,H\subset\omega$ 有 $O_F\cap O_H=O_{F\cap H}$。
4. 对每对 $i<j<\omega$ 有 $T_i\cap T_j=D_{\omega\setminus\{i,j\}}$。

这将无限支撑的问题降到了两次单坐标删除的相交问题。没有证明第 4 条。

## 1. 截断运输

对 $F\subseteq r$ 有

$$
         H_r(D_{F\cup[r,\omega)})=O_F .
         \tag{1}
$$

左边指按生成参数在目标内重定义该类，不是逐点值域。上一级的 26 表明源可由 $X,J_r$ 和 $S_F$ 生成。$X,J_r$ 的像给出 $G$，而 $H_r(v_i)$ 与 $v_i$ 对 $i<r$ 可在 $G$ 参数下相互恢复，见 17 §4 的 $s$ 并集和 28 §2 的逆读。所以两边一致。特别对任意 $A$，

$$
                 y\in D_A\quad\Longrightarrow\quad H_r(y)\in O_{A\cap r}.
                 \tag{2}
$$

这里无需 $A$ 无限，也未要求 $y$ 为见证或由一张有界序数图编码。

## 2. 由有限的旧模型交得到任意交

假定 3。固定 $A,B$，记 $C=A\cap B$。若 $y\in D_A\cap D_B$，则对每个 $r$

$$
             H_r(y)\in O_{A\cap r}\cap O_{B\cap r}
                    =O_{C\cap r}\subseteq D_C.
$$

全列 $\langle H_r(y):r<\omega\rangle$ 在 $N$ 中统一可算。因 [29 §1](../main/29-support-of-lifts.md) 的闭包，即 $N$ 中所有 $X\to D_C$ 的函数均在 $D_C$，此列在 $D_C$ 内。同理 $\langle H_r(S_C):r<\omega\rangle\in D_C$，这次仅需 (2)。

若结论失败，取最小秩的 $y$，则 $y\subseteq D_C$。取一个统一的类编码

$$
          p(X,S_C;\xi,z)\in L(X,S_C),\qquad \xi\in\mathrm{Ord},\ z\in X ,
$$

满射到该模型。序列的单项可按整数解出，图中各项在 $M$ 中，因而不需超出一个 $X$ 参数的附加编码。用相同的类定义在 $L(X_*,H_r(S_C))$ 上解释目标编码。

对给定 $\xi,z$ 有

$$
 \begin{aligned}
    &p(X,S_C;\xi,z)\in y\\
    &\qquad\iff\forall^\infty r\quad
       p(X_*,H_r(S_C);s(\xi),I_r(z))\in H_r(y).
 \end{aligned}
$$

因为 $H_r(\xi)=I_r(\xi)=s(\xi)$ 最终成立，$H_r(z)=I_r(z)$。用到 $s(\xi)$ 的地方仅需 [22 §2](../main/22-intersection.md) 的序数最终像，在 $M$ 中统一可算。$I_r|X$ 的整列也在 $M$。因此右侧在 $D_C$ 内可检验。把 $\xi$ 截到足以编码 $y$ 的元素的一个上界，即得 $y\in D_C$，矛盾。由此 3 推 1。

## 3. 排除由泛型造成的有限假交

1 推 2 平凡。若 2 成立，取有限的 $F,H$。由 15，$D_{F\cap H}=O_{F\cap H}[\vec x]$，且同一个滤子在 $O_{F\cup H}$ 上泛型。由 16 §5 的原子强迫论证，

$$
       O_{F\cup H}\cap O_{F\cap H}[\vec x]=O_{F\cap H}.
$$

因此 $O_F\cap O_H\subseteq O_{F\cup H}\cap D_{F\cap H}=O_{F\cap H}$，反向由包含关系即知。得 3。

## 4. 只需两次删除

1 推 4 平凡。反之假定 4。对任意余有限 $L\subseteq\omega$ 和不同 $i,j\in L$，有

$$
        D_{L\setminus\{i\}}\cap D_{L\setminus\{j\}}=D_{L\setminus\{i,j\}} .
        \tag{3}
$$

事实上按 27 使用 $L$ 的递增枚举搬运 4。因 $L$ 余有限，$X_L=X$，$Q_L=D_L$，且两次遗漏位置可用其在 $L$ 中的序号表示。模型的交断言用各自生成参数相对化，内外一致。

对有限 $E\ne\varnothing$ 有

$$
              \bigcap_{i\in E}T_i=D_{\omega\setminus E}.
$$

对 $|E|$ 归纳。若 $i,j\in E$ 不同，则左边是分别漏掉 $i$ 或 $j$ 的两组较短交的交，用归纳假设和 (3) 即得。于是两个余有限指标的 $D$ 交公式成立。对 $F,H\subseteq r$，把这个公式用于 $F\cup[r,\omega)$ 和 $H\cup[r,\omega)$，施 $H_r$ 并用 (1)，得到 3。

## 5. 稀疏提升模型上的局部版本

若 $L$ 无限而 $A\subseteq L$，则

$$
         Q_L\cap D_A=L(X_L,S_A).
$$

事实上由 16 的商强迫，$D_A=L(X_L,S_A)[H]$，其中同一 $H$ 在 $Q_L$ 上泛型。取原子强迫关系即可。更一般地，对 $A,B\subseteq L$ 可把 $D_A\cap D_B=D_{A\cap B}$ 改写成在 $Q_L$ 内 $L(X_L,S_A)$ 与 $L(X_L,S_B)$ 的交公式。

从外向内用上一式即可。从内向外若有最小秩反例 $y$，则其元素都在 $L(X_L,S_{A\cap B})[H]$ 中。取足够高的名字秩界，记该低模型所有此界内的商名字为 $B_0$，使 $y$ 的每个元素都由其中一个名字给出。在 $Q_L$ 中，滤子内某个条件 $p$ 强迫两边对 $y$ 的名字相等。对 $b\in B_0$ 及 $q\le p$，把 $q$ 强迫 $b$ 属于左名字的关系与右边对应关系比较。原子强迫绝对性给出同一张关系，故关系在两个低模型的交中。由内侧交公式，它在 $L(X_L,S_{A\cap B})$ 中。用 $H$ 解码名字的取值即可恢复 $y$，矛盾。
