# 147　短外图已给出全体函数商的正则界和一张严格支配函数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[146](146-a-sharp-bound-for-ordinals-fixed-from-finite-seeds.zh-CN.md) 的短外图 p 及任意低谓词均有非平凡响应的条件。记

$$
                      W_*=(\operatorname{HOD}_{X\cup\mathscr W})^{V_L}.
$$

这里的每个定义只用有限个 X 元素、有限个 $\mathscr W$ 元素及有限个序数，再取遗传闭包。和 146 一样，

$$
                 K=\sup_{B\in\mathscr W}(\rho(B)+1)
                      =\sup_{B\in\mathscr W}o(B).
$$

**定理。** 这一高度的满射界有下列性质。

$$
 \boxed{\quad W_*\models K=\Theta(X),\quad
     \operatorname{cf}(K)=K,\quad
     \text{没有从 X 的子集共尾到 K 的函数。}\quad}
\tag{1}
$$

在外部还存在一张 $G:K\to K$，同时严格最终支配 W₍*₎ 内全部 $K\to K$ 函数。具体取

$$
                    G(\eta)=\rho(D_\eta)\qquad(\eta<K).
\tag{2}
$$

即使 p 本身不在 $V_L$ 内，G 是一个有界的序数函数，故确在 $V_L$ 中。

## 一　界定任意一个允许参数所能生成的序数

给定 W₍*₎ 内函数 $g:X\rightharpoonup K$。固定它从有限参数 $x_i\in X,\ B_j\in\mathscr W,\ \alpha_k<L$ 在 $V_L$ 中的一套定义。把层号也列入序数参数。取有限集

$$
                 I=\{d\}\cup\{\rho(B_j):j\}\cup\{\alpha_k:k\}.
$$

按 146 第二节，$H_I$ 包含 g，也包含其每个输入，因此

$$
                         \operatorname{ran}(g)\subseteq\mu_I<K .
$$

这里可能有 $\alpha_k\ge K$，并不妨碍使用该上界，因为每个 $D_{\alpha_k}$ 都有秩严格小于 K。

反向每个 $\xi<K$ 都有 $o(B)>\xi$。B 和全部 $d\to d$ 的函数图都在 W₍*₎ 中，故它正确读取商良序，因而能从 X 的子集满射到 $\xi$。若有更短序数到 K 的共尾函数，与上述满射复合即矛盾。得 (1)。

这个模型甚至正确保留整个 $\mathscr W$ 及 $\rho$。外部良序在内部仍为良序。若内部误判某个外部非良序为良序，其坍缩已在内部给出真实同构，而全部代表函数都在内部，故不可能误判。比较关系中的地方表可压成 X 的元素，地方函数商也用相同的全部代表函数，因此关系本身及其良基秩均绝对。第一节的证明实际只需每张指定外部 B 和它的商序型。

## 二　层上并不需要选择代表

取有限多个 $\gamma_i<K$，记 $\mathscr W_{\gamma_i}=\{B:\rho(B)=\gamma_i\}$。若

$$
                g:X\times\prod_{i<m}\mathscr W_{\gamma_i}
                                                 \rightharpoonup K
$$

在 W₍*₎ 内，则其值域仍有界。只需把每个 $\gamma_i$ 加入第一节的 I，生成时自动包含该层的**所有** B。这并未证明任一 $\rho$ 层可由 X 编号。

现在给 W₍*₎ 内一个 $g:K\to K$。取上一节给出的 I。对每个足够大的 $\eta<K$，有 $\eta>\mu_I$，而 $G(\eta)>\eta$。于是

$$
                     g(\eta)<\mu_{I\cup\{\eta\}}=G(\eta).
$$

同理在 W₍*₎ 内先取 $g_1(\eta)=\sup_{\xi\le\eta}(g(\xi)+1)$，再应用这条估计，得

$$
                (\forall^{\rm eventually}\eta<K)\quad
                         \sup_{\xi\le\eta}(g(\xi)+1)<G(\eta).
\tag{3}
$$

因此 G 不在 W₍*₎ 内。这里并没有从支配性单独推出 K 在外部一定可数共尾。

## 三　与高一层谓词的兼容

若进一步有 07，则[145](145-stationary-high-predicates-with-no-assumption-on-the-jump-measure.zh-CN.md) 给出的平稳谓词响应适用于同一个 W₍*₎。其任意给定有限超滤参数可以逐张固定，且内部有 (1)。这一结论不以同层良序、同层隔离或长外图为前提。

相比[138](138-two-exact-thresholds-in-one-transitive-model.zh-CN.md) 的原模型，这里允许更多超滤作定义参数。仍需另外检查在 W₍*₎ 内所有大集合是否都能部分满射到 K，以及 HOD 中的平稳集能否保留平稳性。第一节只处理 X 上的函数，第二节只处理固定有限多个秩层的附加入参，不能据此直接断言任意超滤族都能用 X 编号。
