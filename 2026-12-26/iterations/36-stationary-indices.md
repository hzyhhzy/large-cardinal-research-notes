# 由平稳分割同时读取两层见证和任意稀疏模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [极限模型 30](../limit-models/30-stationary-generation.md) 的记号。$B_\xi$ 是 $M$ 的规范 $\operatorname{HOD}^M$ 可数共尾度平稳分割，$B_\eta^*$ 是 $P$ 的相应分割，二者都按同一定义选取。令

$$
          C_R=\{\xi<\Theta:B_\xi\text{ 在 }R\text{ 中平稳}\}
                    \qquad(M\subseteq R\subseteq N)
$$

其中 $R$ 为传递 ZF 内模型。令 $\widehat s:G\to G'$ 是 $G=P[k]$ 开始的扩展首次极限，$s=\widehat s|P$。$s|\Theta\in G\subseteq M$。以下见证指具有正确低码的真见证，在相应的 $H$ 或 $H_*$ 上取集合图。

**定理。** 对任意 $A\subseteq\omega$，

$$
       C_{D_A}=Y_A=\bigcap_{i\in A}v_i[\Theta].
       \tag{1}
$$

因而对任意原底集见证 $u\in N$，

$$
                   u\in D_A\iff Y_A\subseteq\operatorname{Fix}(u).
                   \tag{2}
$$

这里对 $u(X_*)$ 和 $u(k)$ 都没有条件。对任意 $H_*$ 上的真见证 $z\in N$，有

$$
             z\in R\iff s[C_R]\subseteq\operatorname{Fix}(z).
             \tag{3}
$$

若 $z\cdot z=k$，则 (3) 简化为 $z\in R\iff C_R\subseteq z[\Theta]$。

## 1. 共同 club 上的两层分割

以 $C_s$ 表示 $s|\Theta$ 的极限闭点 club。有

$$
             B_\xi\cap C_s=B^*_{s(\xi)}\cap C_s
                                \qquad(\xi<\Theta).
             \tag{4}
$$

事实上整张分割表属于 $\operatorname{HOD}^M\subseteq G$，它的 $\widehat s$ 像就是 $P$ 中的对应表。理由与 [14 §1](14-shifted-nonreflection.md) 的规范共尾表相同，各个 $I_n$ 都将定义送到 $P$ 的同一定义，再由 [Schlutzenberg 引理 6.4](https://arxiv.org/pdf/2006.01077#page=32) 算出最终像。因而 $\widehat s(B_\xi)=B^*_{s(\xi)}$。若 $\alpha$ 在 (4) 任一边，则在 $G$ 中已有可数共尾序列，左边用 $\operatorname{HOD}^M\subseteq G$，右边用 $\operatorname{HOD}^P\subseteq P\subseteq G$。从 $\alpha\in C_s$ 得 $s(\alpha)=\alpha$，由初等性即得 (4)。

若 $z\in R$ 且 $\xi\in C_R$，则 (4) 给出在 $R$ 中平稳的 $B^*_{s(\xi)}$。在这块内取 $z|\Theta$ 的极限闭点 $\alpha$，因 $P$ 中已有其可数共尾序列，$z(\alpha)=\alpha$。$z$ 保持 $P$ 的规范分割表，故 $z(s(\xi))=s(\xi)$。反向用 ad 30 的 $C_R\supseteq C_N=I_0[\Theta]$，知 $s[C_R]$ 在 $\Theta$ 无界且属于 $R$。用低图和无界的固定层在 $R$ 内恢复 $z$，如 [主 26](../main/26-independent-roots.md)。不要求 $R$ 的所有可数共尾度都在 $P$ 中可数。得到 (3)。

## 2. 平方根与下一轮迭代

令 $z\cdot z=k$，$k_1=k\cdot k$，$s_1$ 为从 $k_1$ 开始的下一轮首次极限在 $P$ 上的作用。则

$$
                   z(s(\xi))=s_1(z(\xi)),\qquad
                   k(s(\xi))=s_1(k(\xi)).
                   \tag{5}
$$

第二式是内部迭代。第一式用 $G\subseteq P[z]$，$z\cdot k=k_1$。在 $P[z]$ 用 $z$ 作扩展超幂，其像是 $P[k]=G$；把这个超幂限制到 $G$ 给出到 $P[k_1]$ 的初等映射，$k$ 送到 $k_1$，故把内部迭代 $s|\Theta$ 送到 $s_1|\Theta$。这只是对定义取像，不需要 $z$ 属于 $G$。如需在同一构造中核对迭代存在，先用 [主 28](../main/28-finite-support.md) 取有限支撑，在该处的混合极限模型中用 [17](17-ordinal-root-test.md) 的计算即可。

由 (5)、$k(s(\xi))=s(\xi)$ 以及 [17 式 (1)](17-ordinal-root-test.md) 的等化子，

$$
     z(s(\xi))=s(\xi)
       \iff z(\xi)=k(\xi)
       \iff \xi\in z[\Theta].
       \tag{6}
$$

这就得到 (3) 的平方根版本。更一般地若 $z\cdot k=k_b$，(5) 中的 $s_1$ 对 $z$ 改为从 $k_b$ 开始的 $s_b$，与 $s_b\circ k^{\circ b}=s$ 比较，(3) 等价于 $z$ 和 $k^{\circ b}$ 在 $C_R$ 上一致。这个变体在含 $z,k$ 的某个共同有限混合极限模型内作 $z$ 的混合超幂，把相对化的 $G$ 送到 $P[k_b]$，不预设 $k\in P[z]$。

## 3. 任意稀疏支撑

对每个 $i\in A$，$v_i\in D_A$，故 (3)、(6) 给 $C_{D_A}\subseteq Y_A$。当 $E\supseteq A$ 余有限时，$D_E$ 是由原底集单张见证 $J^E_0$ 产生的模型，按 ad 30 及 [主 30 式 (2)](../main/30-ordinal-support.md) 得

$$
          Y_E=\operatorname{Fix}(J^E_0)\cap\Theta
               =C_{D_E}\subseteq C_{D_A}.
$$

每个 $\xi<\Theta$ 仅被有限张 $v_i$ 的值域遗漏，故所有这些 $Y_E$ 的并正是 $Y_A$。这证明 (1)。式 (2) 是 ad 30 末节的直接应用。

在更一般的 $R$ 中也始终有

$$
     v_i\in R\iff C_R\subseteq v_i[\Theta].
$$

若 $R=D_A$，仅看哪些平稳块仍平稳，就能唯一恢复 $A$。这不意味着任意两中间模型有相同的平稳块就相等。

## 4. 有限个任意的首次极限见证

设 $z_0,\ldots,z_{m-1}\in N$ 是 $H_*$ 上的真见证，不限于平方根。则

$$
         C_{M[z_0,\ldots,z_{m-1}]}
           =\{\xi<\Theta:(\forall i<m)\ z_i(s(\xi))=s(\xi)\}.
           \tag{7}
$$

因此对这个特定的有限生成模型，(3) 的单向限制恰好给出所有保存的平稳块。

由主 28，各 $z_i$ 都在某个共同的 $O_{[0,r)}$ 内。令 $w$ 为 $k,z_0,\ldots,z_{m-1}$ 的普通复合，取 $H_*$ 上的作用。由 [15 §1](15-finite-lifts-and-forcing.md)，$P[w]=P[k,z_0,\ldots,z_{m-1}]$。故

$$
         M[z_0,\ldots,z_{m-1}]=P[w][\vec x]
$$

是同一 Prikry 强迫扩张。$P[w]$ 中 $\Theta$ 的平稳集在此扩张中保持。事实上给定一个条件强迫某名字是 $\Theta\to\Theta$ 的函数，在各坐标收集其所有可能值。固定 stem 的两个条件总有共同延长，故每个 stem 至多贡献一个值。所有 stem 在 $P[w]$ 中可由 $X_*$ 编码，且没有 $X_*\to\Theta$ 的共尾映射，所以每个坐标都有旧的严格上界。旧上界函数的极限闭点给出所需的 club 比较。

在 $P[w]$ 中应用 ad 30 式 (1) 的首次极限版本，$B^*_{s(\xi)}$ 平稳当且仅当 $w(s(\xi))=s(\xi)$。此版本可直接沿主 28 的 $H_r:N\to O_{[0,r)}$ 搬运。原断言在 $N$ 中是对每一张本模型内原底集真见证及由之产生的内模型作检验的一阶命题，搬运后覆盖整个目标内的真见证，不只覆盖逐点像。普通复合固定某序数当且仅当每项都固定它，且 $k$ 已固定 $s(\xi)$。再用 (4) 得 (7)。

特别当各 $z_i$ 都是 $k$ 的平方根时，(7) 化为各 $z_i[\Theta]$ 的交。这里未把有限强迫论证直接用于任意无限生成列。
