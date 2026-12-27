# 从有限支撑测度迭代读出高临界点的全体

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [135](135-common-normal-trace.md) 的框架中取一个满足所述条件的 $U$，$K=L(Z)$，$\tau$ 是临界点，$p_i=p_i^U:K\to K$，并记

$$
              c_i=p_i(\tau),\qquad \mathcal C=\{c_i:i\in\mathrm{Ord}\}.
$$

此类在外层由 $U$ 及底集定义，连续严格递增，$c_0=\tau$。以下所谓大基数序数 $\delta$，仅指在外层 ZFC 中取

$$
                              \delta=(2^\chi)^+
$$

且 $\chi$ 是充分大的外层基数，不是另加大基数假设。

**定理。** $\mathcal C$ 恰好由所有 $\rho\ge\tau$ 组成，使存在 $h:K\to K$ 初等，固定 $Z$ 并逐点固定其成员，临界点为 $\rho$，且 $h$ 固定上述所有充分大的 $\delta$。此处量化类图的陈述按外部给定映射逐个理解。$\mathcal C$ 是以 $Z$ 各成员、$\tau$ 以下各序数及相应有限标记为参数的序不可分辨元类。

## 1. 高不动点与保序重编号

由 135 第 5 节，给定集合序数 $i$，则 $p_i$ 固定所有充分大的 $\delta$。另外

$$
                     |\tau|\le\chi\quad\Longrightarrow\quad
                                  c_\delta=\delta.                \tag{1}
$$

因为对每个 $j<\delta$，有限支撑与函数项数目给 $|p_j(\tau)|\le 2^\chi$，故 $c_j<\delta$，再用连续性。

对任意升序 $h:\alpha\to\beta$，按支撑重编号的初等映射 $k_h:K\to K$ 满足

$$
             k_h p_\alpha=p_\beta,\qquad k_h(c_i)=c_{h(i)}\ (i<\alpha).
$$

它固定规定的底集及 $\tau$ 以下各点。若 $h$ 逐点固定 $i$ 以下各点，则 $k_h$ 固定 $c_i$ 以下各点，由 135 第 4 节的支撑描述。取 $\alpha=\beta=i+\omega$，让 $h$ 略过位置 $i$，便实现临界点 $c_i$，并且固定所有充分大的 $\delta$。

两个相同长度的递增有限元组，分别由同一个初始元组保序重编号可得，故不可分辨性成立。这里可以把任意有限多个共同的更高 $\mathcal C$ 参数连同所比较的元组一道纳入。

## 2. 任意高临界点都已出现

设 $e:K\to K$ 如定理，$\rho=\operatorname{crit}e\ge\tau$ 不在 $\mathcal C$。取最小 $i$ 满足 $\rho<c_i$。于是所有 $j<i$ 都有 $c_j<\rho$。按 $i$ 阶模型的表示，

$$
                       \rho=p_i(f)(c_{j_1},\ldots,c_{j_n}),
                    \qquad j_1<\cdots<j_n<i,
$$

其中 $f:\tau^n\to\tau$ 属于 $K$。可把函数值不在 $\tau$ 内的坏输入处补零。

取 $\chi$ 充分大使 $\delta=(2^\chi)^+>i$，$c_\delta=\delta$ 且 $e(\delta)=\delta$。取严格递增 $h:i+1\to\delta+1$，它固定 $i$ 以下各点且把 $i$ 送到 $\delta$。于是 $k_h$ 固定 $\rho$，把 $c_i$ 送到 $\delta$。

如 135 第 5 节，$f$ 可由底集参数、$\tau+1$ 的有限多个成员及任意高的一些共同不动点来定义。具体地，在那个坍缩论证中将 $f$ 看成 $\tau^{n+1}$ 的子集，要求所有高参数和用于满足关系的那一层都固定于 $p_i,p_{i+1},p_{\delta+1},e$。这些参数也被 $k_h$ 固定，由 $k_h p_{i+1}=p_{\delta+1}$。

先用 $p_i$ 再用 $k_h$ 作用于 $f$ 的这个定义。于是 $k_h(p_i(f))$ 用同样参数给出，只有 $\tau$ 被替换为 $k_h(c_i)=\delta$。因此 $e$ 固定这个函数。上式变为

$$
                       \rho=k_h(p_i(f))(c_{j_1},\ldots,c_{j_n}).
$$

右端所有参数都被 $e$ 固定，违背 $\rho$ 是临界点。这证明逆向。

## 3. 两个可直接使用的后果

第一，对 $K$ 中任意 $A\subseteq c_\theta$，其中 $\theta$ 为极限序数，有

$$
                 (\exists i_0<\theta)(\forall i_0\le i<\theta)\
                   [\,c_i\in A\iff c_{i_0}\in A\,].               \tag{2}
$$

事实上取 $\xi$ 足够大使 $A$ 落在 $p_\xi$ 对某个集合的像中。可直接用 $p_{\theta+1}(\mathcal P^K(\tau))=\mathcal P^K(c_{\theta+1})$。于是 $A$ 有有限支撑表示。较早的支撑坐标在 $\theta$ 以下有界，其他支撑坐标不小于 $\theta$。在第 $\theta+1$ 阶的有限项判据中加入一个额外单坐标，其与原支撑的相对位置决定成员判定，给出 (2)。

第二，若 $Z_1,Z_2$ 两种底集都可用第 1 节的构造，且 $L(Z_1)$ 是 $L(Z_2)$ 中按 $Z_1$ 定义的内模型，$Z_1$ 及其各成员被这些 $L(Z_2)$ 上的重编号映射固定，则

$$
              \mathcal C_2\setminus\tau_1\subseteq \mathcal C_1.
$$

因为每个这样的临界点由到自身的映射实现，限制到较小模型再用第 2 节。这里是关于较大底集施加更多固定要求会缩小可用临界点类的精确包含。
