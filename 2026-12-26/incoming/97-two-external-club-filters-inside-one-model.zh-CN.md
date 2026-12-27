# 97　同一座模型内，两处外部 club 滤的限制同时成为超滤

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取[93](93-a-long-chain-with-one-external-cardinality.zh-CN.md) 的序列直到 a 处。在本篇只看最后的 $N=N_a$。写

$$
            \kappa=k_a,\qquad
            C=\{c_\xi:\xi<a\},\quad P=\{k_\xi:\xi<a\}.
$$

两列都在外部严格递增且连续，分别共尾于 $c_a=a$ 与 $\kappa$，所以 C、P 分别是 a 和 $\kappa$ 的外部 club。$a$ 在外部不可数正则，$\operatorname{cf}^V\kappa=a$。而 N 认为 a 和 $\kappa$ 都正则。

## 一　高列各项只占有固定长度的下标段

由初次的[83](83-all-increasing-maps-act-on-the-stable-model.zh-CN.md) 取一个自然数 $m\ge1$ 使 $q_m(k)=k$。把这个有界事实沿 $i_{0\xi}$ 搬运，

$$
                         q_{\xi+m}(k_\xi)=k_\xi .
$$

$k_\xi$ 在 $N_\xi$ 中正则，有限个后继不改变底模型。余下的长度至多 a，严格小于 $k_\xi$。按 93 第二节关于固定正则基数的计算，

$$
                         i_{\xi+m,a}(k_\xi)=k_\xi
                           \qquad(\xi<a).
\tag{1}
$$

用[96](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的有限子集表示。把 $\{\xi,\ldots,\xi+m-1\}$ 记成 $B_\xi$。有

$$
               c_\xi=[B_\xi,c_0],\qquad k_\xi=[B_\xi,k].
\tag{2}
$$

事实上在 $\xi+m$ 层，把最后 m 个位置逐一忘掉，纯结构不变，而标签 x 给出 $i_{0\xi}(x)$。对 $x=k$ 用 (1) 即可。对 $x=c_0$，还用 $q_j(c_0)=c_0$ 对 $1\le j<m$ 成立，故多加末端位置不改变单一位置的表示。

## 二　如何在模型内读取外部列

若 $X\in N$ 是 $a\times\kappa$ 的子集，取有限 S 和 $x\in V_d$ 使 $X=[S,x]$。对任意严格高于 S 的 $\xi$，在 $S\cup B_\xi$ 上同时检验 X 和 (2)。这项检验不依赖于 $\xi$，因为把两边的有限并按序识别，对应的标签和转移图完全相同。

还可在 N 内准确写出这个共同真值。在 $a+m$ 层用同一个 S 和新的末段 $B_a$ 比较。在纯结构中 $N_{a+m}=N$，而 $X$ 经初段包含送为 $i_{a,a+m}(X)=q_a^m(X)$。此处幂为普通复合，仍由 90 式 (1)。最后 m 个位置的两标签表示 $c_a=a$ 和 $k_a=\kappa$。因此

$$
 \boxed{\quad
    (c_\xi,k_\xi)\in X\text{ 对所有充分大的 }\xi<a\text{ 成立}
                  \ \Longleftrightarrow\ (a,\kappa)\in q_a^m(X).
 \quad}
\tag{3}
$$

$X$ 的任一有限支持之上的位置都已足够。右侧只用 $q_a$ 的一个有界限制，它在 N 中。因而按 (3) 收集所有 X 得到实际属于 N 的一张超滤 M。记其两边投影为 U、D。

## 三　两个外部 club 滤的精确限制

对任意 $Y\in\mathcal P^N(a)$ 及 $Z\in\mathcal P^N(\kappa)$，

$$
\begin{aligned}
     Y\in U&\iff C\text{ 的某个尾段包含于 }Y
                   \iff Y\text{ 含 a 上的外部 club},\\
     Z\in D&\iff P\text{ 的某个尾段包含于 }Z
                   \iff Z\text{ 含 }\kappa\text{ 上的外部 club}.
\end{aligned}
\tag{4}
$$

只需核对每行最后一个反向。若右端成立而左端不成立，则由第二节，补集包含所列 club 的一个尾段。两条 club 必交，因为两处的外部共尾度都大于 $\omega$，交替取更高点再取可数上确界即可。故矛盾。

N 认为 U 是 a 上正规测度，D 是 $\kappa$ 上 a 完备均匀弱正规超滤。M 同时满足[88](88-regularity-and-a-weakly-normal-ultrafilter-in-the-stable-model.zh-CN.md) 那种第一坐标多值正规性和第二坐标弱正规性。第一项用 $q_a^m$ 的临界点 a。第二项用 $q_a[\kappa]\subseteq\kappa$，故 $q_a^m$ 的固定点在 $\kappa$ 中无界。两者都可直接在 (3) 的种子上检验。D 含 N 的全部 club，并在 N 中集中于不可数正则基数，因为每个 $k_\xi$ 在 N 中都正则。

还有一条有关高列的反射。若 $A\in D$，则对每个充分大的 $\xi<a$，N 都认为 $A\cap k_\xi$ 在 $k_\xi$ 中驻。证明可只取外部共尾度不可数的极限下标 $\xi$，这已给出外部平稳多的反射点。对这些下标，$P\cap k_\xi$ 的一个尾段包含在 A 中，又是 $k_\xi$ 的外部 club，所以它在外部就与每个 N 内的 club 相交。若要把结论推广到所有充分大的下标，注意

$$
   \{\alpha<\kappa:N\models\text{“}A\cap\alpha
                      \text{ 在 }\alpha\text{ 中驻”}\}\in N .
$$

由第二节，其在 P 上的真值最终恒定。刚才的不可数共尾极限下标在 a 中无界，故最终必须为真。a 封闭并大于 $\omega_1$，而且可直接取低处的不可数正则基数 $c_0$ 作为这些下标的共尾度。

本篇的共同外部 club 是由 q 给定的一条序列。并未要求 C、P 作为序列本身属于 N，事实上 P 在 N 内若有长度 a 的共尾枚举，就与 $\kappa$ 在 N 中正则冲突。对 D 也只证明了 a 完备和弱正规。
