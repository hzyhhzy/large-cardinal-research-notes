# 41　共同平移可以先收进任意给定的地面谓词

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

继续 [35](35-below-the-first-rank.zh-CN.md) 和 [36](36-normalizing-the-family.zh-CN.md)。固定 $b=i(\beta)<d=k(\beta)<C<T<\Gamma$，各点在首跳集内，记

$$
     P=i|V_{\beta+1},\qquad D=i(U),\qquad r=i\cdot k .
$$

仍然只用第一条方程。H 包含恒等和全部临界点 $\beta$、固定 $b,C,T$、逐项固定 $P(X),P_C(X)$ 的 $V_\Gamma$ 初等自图。对非恒等 $\ell\in H$ 写

$$
     g_\ell=\ell(\beta),\qquad p_\ell=\ell(P),\qquad
     M_\ell=p_\ell[V_{g_\ell+1}]\subseteq V_{b+1}.
$$

需要更高外图时用 $\ell(i|V_{\beta+\omega\cdot2})$。以下先给出地面结论，再说明与给定测度 D 的精确关系。

## 一　右侧再作复合，不丢失已收进的类

对每个 $h\in H$ 和每个 $X\subseteq V_\beta$，

$$
                         h(P)(h(X))=P(X).
$$

所以 $P[V_{\beta+1}]\subseteq M_h$，这里为恒等图也按同一定义记 $M_{\mathrm{id}}=P[V_{\beta+1}]$。沿 $\ell$ 搬运，得

$$
                  M_\ell\subseteq M_{\ell\circ h}.
\tag{1}
$$

若 $Y\in M_\ell$，则 $\ell(h|V_T)$ 固定 Y，且把 $g_\ell$ 送到 $g_{\ell\circ h}$。

事实上，对 $Y\in V_{b+1}$，

$$
          Y\in M_\ell\quad\Longleftrightarrow\quad
          \forall h\in H\quad \ell(h|V_T)(Y)=Y .
\tag{2}
$$

反向只需一批首跳共尾于 b 的此类图。每张图 t 固定 $p_\ell(Y\cap V_{g_\ell})$，后者和 Y 在 $V_{g_\ell}$ 上一致，故在 $V_{t(g_\ell)}$ 上也一致。由共尾性得证。

## 二　先取得一张包含任给谓词的图

任给 $F\subseteq V_b$，D 几乎所有 $g<b$ 都有 $h\in H$，使 $g=h(\beta)$、$F\in M_h$。还可要求

$$
       p_h^{-1}D=h(U),
       \qquad p_h^{-1}D=\{X\subseteq g:p_h(X)\in D\}.
\tag{3}
$$

沿 r 搬运这个成功点的定义。r 把 $b,P$ 送到 $d,P_d$，固定 $\beta,C,T,\Gamma,P_C$，且在 b 处导出 D。在 d 处取实际的 $i|V_\Gamma$ 作 h，首跳就是 b。此时 $p_h=i(P_d)=r|V_{b+1}$，故 $r(F)$ 已在它的值域中，且 $p_h^{-1}(r(D))=D=i(U)$，证明 (3)。

## 三　同时处理所有有界下标的截面

给定 $F\subseteq V_b$，令 $F_x=\{\xi<b:(x,\xi)\in F\}$ 并记

$$
                      Z_F=\{x\in V_b:F_x\in D\}.
$$

在第二节同时收进 $F,Z_F$，则由 (3) 对每个 $x\in V_g$ 得

$$
                       g\in F_x\quad\Longleftrightarrow\quad x\in Z_F .
\tag{4}
$$

因为 $F_x\in M_h$，而 $g\in p_h(Y)$ 恰当 $Y\in h(U)$。这里将 F、$Z_F$ 有限编码，或直接在第二节指定多个输入，均可行。

右侧再复合任意 $u\in H$，式 (4) 仍成立，下标范围也自动扩大为 $V_{g_{h\circ u}}$。这是将整条 (4) 沿 $h(u|V_T)$ 搬运。两项参数 $F,Z_F$ 都被它固定。这个步骤不需要该图固定 D。它没有证明 (3) 本身对右侧复合保持。

## 四　归一化后的共同支撑和任意类捕获

给定 $F\subseteq V_b$ 及任意有限组 $D_j\in\mathcal W_b$。则对 D 几乎所有 $g<b$，有非恒等 $\ell\in H$，$g=\ell(\beta)$，且

1. $F,Z_F\in M_\ell$，$g\in F_x\iff F_x\in D$ 对每个 $x\in V_g$ 成立。
2. 每张 $t_h=\ell(h|V_T)$，$h\in H$ 非恒等，满足 $F_{t_h}\cap b\in D_j$ 对所有 j 成立。它们在 b 以下的首跳共尾，逐一固定 $M_\ell$ 的所有成员。
3. 对任给的 $Y\in D$，选取 g 时可额外要求 $Y\in M_\ell$ 且 $g\in Y$。

证明先取第二、三节的起点 $h_0$，同时捕获 Y，故 $g_{h_0}\in Y$。在所有 $\ell=h_0\circ u$，$u\in H$ 中按 36 第一节选取有限秩元组最小者。这个子族对右侧复合封闭，所以同一证明给第二项。由 (1) 和第三节，第一项保持，且 $h_0(u|V_T)$ 固定 Y，故 $g_\ell\in Y$。给任意 $Y\in D$ 都可如此，说明满足前两项的全部 g 构成 D 大集。

还可让同一批图在 $V_{b+1}$ 上的作用延长到固定 D 作对象的更高图。只需在归一化时加入 36 第四节的第零、第一种子测度，取该节的 $q_h$ 即可。它们在 $V_{b+1}$ 上与 $t_h$ 相同，故 (2) 对这批图仍成立。

## 五　每张正规测度的同时拉回仍正规

设第四节所给 $D_j$ 中的某张 B 为 b 完备非主正规超滤。则

$$
               E=\{X\subseteq g:p_\ell(X)\in B\}
$$

是 g 上非主、g 完备且正规的超滤。前两项由 $p_\ell$ 的临界点为 g 得到。对退缩函数 $f:g\to g$，$p_\ell(f)$ 在 B 几乎处处是常数 $\xi<b$。任取第四节的一张 t，因它固定 $p_\ell(f)$ 且 $F_t\cap b\in B$，在一个 B 大点上取值即得 $t(\xi)=\xi$。所有 t 在 g 处的跳跃共尾于 b，故 $\xi<g$。因 $p_\ell(\xi)=\xi$，拉回得 f 在 E 几乎处处为同一常数。

所以 [37 第三节](37-repeated-joint-response.zh-CN.md) 的支撑转移在正规测度上始终可保持正规性。这里关键是上层同一临界点的共尾跳跃。单凭 $p_\ell$ 的初等性只能直接得到完备性。

## 六　两种地面选择仍有区别

对 D 几乎每个同一 g，第二节和第四节可各取一个见证。第二节给 (3)，第四节给共同支撑和任意预定 F 的全部 (4)。两次选到的图可以不同。即使它们的低处 $V_{\beta+1}$ 限制同由 $P(X)\cap V_g$ 决定，也没有给出 $p_h=p_\ell$。此外 (3) 本身是拉回等式，只在 $M_h$ 上检验 D。它不等于作为对象的 $p_h(h(U))=D$。
