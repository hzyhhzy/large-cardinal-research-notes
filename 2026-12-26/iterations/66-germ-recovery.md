# 一个模有限的低秩参数足以恢复整个交模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [63](63-two-low-parts.md)–[65](65-choice-failure.md)。令 $P_\cap=\bigcap_nL(T_n)$，直极限 $L_A=L(R_A)$，$D_n=I_n^A|X_A$。对序列写 $=^*$ 表示逐项最终相等。令

$$
          \Phi(z)=\{\vec y\in{}^\omega R_A:
                 \vec y=^*\langle D_n(z):n<\omega\rangle\}
                              \qquad(z\in T_\infty).
$$

这是一个集合族，不需要交内有 $D_n$ 本身。再取 $\alpha_{n,j}=\kappa_{a_{n+j}}$，定义

$$
  H_D(f)=\{\vec e\in{}^\omega Y:
       \vec e=^*\langle D_n|V_{\alpha_{n,f(n)}+1}:n<\omega\rangle\}
                                 \qquad(f\in\omega^\omega).
$$

**定理。** $\Phi,H_D\in P_\cap$，且

$$
        P_\cap=L(R_A,T_\infty,\Phi)
                  =L(R_A,T_\infty,H_D).
                                                                    \tag{1}
$$

更具体地，交内每个集合都是某个 $T_\infty\times\eta$ 子集的满射像，$\eta$ 为序数。为式 (1) 保留两个底集参数，不声称 $H_D$ 单独足够。

## 1. 模有限序列的恢复

由 63，若 $z\in T_\infty$，$D_n(z)=b_{n,\omega}(z)\in R_A$，其整列在交内。每个 $P_m$ 可以统一计算对全部 $z\in T_\infty$ 从 $n=m$ 起的尾列，因此可得 $\Phi$。这里用到所有有限改动也只需旧模型中的有限参数。对 $H_D$ 同理，因为所用各限制的图都在 $Y$，可由有限段根的复合读出，$P_m$ 含 $Y$ 和从下标 $m$ 起的根列。

每个固定 $z$ 的序列 $\langle D_n(z):n<\omega\rangle$ 在 $L(R_A,T_\infty)$，由 64 对域 $\omega$ 的应用。对 $\vec y\in{}^\omega R_A$，判定 $\vec y\in\Phi(z)$ 的充要条件是对每个 $f\in\omega^\omega$，存在 $\vec e\in H_D(f)$ 使

$$
      (\forall^\infty n)\quad
       y_n\cap V_{\lambda_{f(n)}}^P
                   = e_n(z\cap V_{\alpha_{n,f(n)}}).
                                                                    \tag{2}
$$

因为 $D_n(\alpha_{n,j})=\lambda_j$，正向成立。若有无穷多项不等于 $D_n(z)$，逐个在这些位置取第一个能检验出差异的高度，别处填零。这给一个实数 $f$，任何 $\vec e\in H_D(f)$ 都无法满足 (2)。

所用的 $\vec\kappa_A$ 在 $L(T_\infty)$，$\lambda_j$ 可用 $k|Y\in R_A$ 得到，$V_{\lambda_j}^P$ 可直接在 $Y$ 中计算。因此 (2) 将 $\Phi$ 放入 $L(R_A,T_\infty,H_D)$。

## 2. 在交内用一张底集和序数给任意集合编号

取序数 $\beta$。对 $z\in V_\beta^{P_\cap}$，令 $\gamma=s^\flat(\beta)$，其中 $s^\flat$ 如 64。$b_{n,\omega}(\beta)=\gamma$ 对充分大 $n$ 成立，故可对这些 $z$ 一致地取

$$
           \phi_\beta(z)=
               \{\vec y\in{}^\omega(V_\gamma^{L_A}):
                        \vec y=^*\langle b_{n,\omega}(z):n<\omega\rangle\}.
$$

若 $V_\beta^{P_\cap}$ 为空可省略。每个 $P_m$ 可计算参数族的同一尾部并填充有限开头，故整张 $\phi_\beta\in P_\cap$。这是单射，因为每个 $b_{n,\omega}$ 单射。

每个 $\phi_\beta(z)$ 的一个代表可由 $L_A$ 中一张 $g:\lambda_*\to V_\gamma^{L_A}$ 与交内的一列 $\xi_n<\lambda_*$ 给出，写作 $\langle g(\xi_n):n<\omega\rangle$。使用 64 §2 对该代表的覆盖即可。这里 $\vec\xi$ 可由一个 $T_\infty$ 元素编码，见 63 §2。所有所需的 $g$ 组成 $L_A$ 中的一个集合，因 $L_A=L(R_A)$，可由 $R_A$ 中的有限元组与有界序数参数作部分满射。又 $R_A$ 的成员可由 $T_\infty$ 元素用同一张 $\lambda\to Y$ 枚举编码。

在 $P_\cap$ 内由这些参数先取代表，再对 $\phi_\beta$ 求唯一原像，即得某个 $T_\infty\times\eta$ 子集到 $V_\beta^{P_\cap}$ 的满射。有限元组可统一平坦合并。限制到任意目标子集也成立。本节只在 $P_\cap$ 内构造此编号，尚未假设 $\phi_\beta$ 已在 (1) 右侧。

## 3. 一切带一个底集参数的关系都可恢复

对任意序数 $\eta$，若 $E\subseteq\eta\times T_\infty$ 属 $P_\cap$，则整列

$$
                        E_n=b_{n,\omega}(E)
$$

在 $P_\cap$，每一项在 $L_A$。故由 64 整列在 $L(R_A,T_\infty)$。有

$$
 (\xi,z)\in E
   \iff \exists \vec y\in\Phi(z)\
              (\forall^\infty n)\quad(s^\flat(\xi),y_n)\in E_n .
$$

直接用 64 式 (3) 及初等性。于是 $E\in L(R_A,T_\infty,\Phi)$。固定有限个序数及底集自变量完全同样。

给任意 $a\in P_\cap$，对 $\operatorname{tc}(\{a\})$ 用 §2 编号，将等号、隶属关系及标记 $a$ 的谓词拉回到编号域，都在 $L(R_A,T_\infty,\Phi)$。先按等号取商，再坍缩良基外延关系，即得 $a$。反向包含已知，§1 给出 (1) 第二个等式。

最后注意

$$
                T_\infty=\operatorname{dom}\Phi,\qquad
                R_A=\{y_0:\vec y\in\Phi(\varnothing)\}.
$$

后一个等式因为第零项可作任意一次有限改动。因此还可写作 $P_\cap=L(\Phi)$。这个表述保留了 $\Phi$ 的所有有限变体，若把值改成未经指定代表的抽象商符号，就不能直接采用该恢复式。
