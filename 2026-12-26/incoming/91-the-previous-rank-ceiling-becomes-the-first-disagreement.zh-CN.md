# 91　内模型中的新上界严格较高，旧上界正是新的首次分歧点

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取[87](87-perfect-eventually-dominating-families-of-tests.zh-CN.md)、[88](88-regularity-and-a-weakly-normal-ultrafilter-in-the-stable-model.zh-CN.md) 的 $a<k<K=K_a<d$。两图 $u,v$ 固定 a、K 和 d，在 $V_{a+1}$ 上相同，在 k 以下对序数相同，有 $u(k)=k<v(k)$，在 $[k,K)$ 上对每个序数都不同。令 $q=(u\circ v)|V_d$。仍用[90](90-the-direct-limit-and-the-finite-intersections.zh-CN.md) 的 $e_i:V_d\prec W$。本篇的 $K_a^W$ 表示 W 用自己的幂集、完备超滤和比较秩所算的高度。

## 一　精确计算三个像

有

$$
             e_i(c_i)=\delta,\qquad e_i(a)=a,\qquad
                    \boxed{\ e_i(k_i)=K\ }.
\tag{1}
$$

第一式用临界列。$e_i(c_i)=e_j(c_j)$ 对任意 $j\ge i$，且 $c_j$ 以下的每一项从 j 起都固定，所以极限中该位置的前驱恰有 $\delta$ 个，按原来的序排列。

第三式也由相容性给出共同的像，它至少是 $\sup_i k_i=K$。任取此像的前驱 $\beta$，在某一层 j 可写为 $e_j(\alpha)$，其中 $\alpha<k_j$。由 88 第一节，取 $q_j$ 固定的 $\lambda$ 使 $\alpha<\lambda<k_j$。此后所有尾图都固定 $\lambda$，故 $\beta$ 的每个前驱在任意充分晚层都可由小于 $\lambda$ 的序数表示。因此 $\beta$ 是 $\omega\times\lambda$ 的子集的满射像，而 $\lambda<k_j$，$k_j$ 是不可数基数。这里可以按良序取每个值的最小原像，得 $\beta<k_j<K$。这给出等号。

第二式用同一论证，a 是不可数正则基数，$q_i(a)=a$，故 $q_i$ 的固定点在 a 中无界，每个前驱均严格低于 a。这一计算也给出稍后要用的事实，

$$
   \alpha\text{ 是不可数基数},\quad q_i(\alpha)=\alpha,\quad
        \sup(\operatorname{Fix}(q_i)\cap\alpha)=\alpha
     \quad\Longrightarrow\quad e_i(\alpha)=\alpha .
\tag{2}
$$

对 (2) 本身不再要求外部正则。

## 二　上界的提高

原高度 K 的定义和比较秩计算均在 $V_d$ 内正确，见[早期稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)。由 (1) 和初等性，

$$
             K_a^W=e_0(K)>e_0(k)=K .
\tag{3}
$$

特别地 W 认为旧 K 正则、新 $K_a^W$ 可数共尾。这并非 W 继承了同一套超滤后把旧秩计算得更长。下一篇会分出两套超滤能够同时保留的精确范围。

还可定出外部基数大小，

$$
                           K<K_a^W<(K^+)^{V}.
\tag{4}
$$

因为 $q_i(K)=K$，每个 $e_0(K)$ 的前驱都可在某一层用 K 以下的序数表示。于是 $\omega\times K$ 可部分满射到 $e_0(K)$。K 是外部基数，取最小代表即得 (4)。

## 三　首次分歧的搬运

在 $V_d$ 中取固定的 $\Gamma>K+\omega$，使 $u(\Gamma)=v(\Gamma)=\Gamma$。可从任意界以上交替对两图取像，再取可数极限。因此有任意高的共同固定段可用。把

$$
       u_\omega\restriction V_{e_0(\Gamma)}^W=e_0(u\restriction V_\Gamma),
   \qquad
       v_\omega\restriction V_{e_0(\Gamma)}^W=e_0(v\restriction V_\Gamma)
$$

相容地取并。它们是 W 上的初等自图。具体核对时，对给定有限组公式可预先要求 $V_\Gamma$ 对 $V_d$ 反射这些公式，沿 $e_0$ 搬运后即可在 W 内用该段验证。各有界段图都在 W 内。由 90 的式 (3)，$q_\omega=u_\omega\circ v_\omega$。

由初等性，它们临界点均为 $\delta$，固定 a 和 $K_a^W$，在 $V_{a+1}^W$ 上逐点相同，并有

$$
\begin{gathered}
 u_\omega(\beta)=v_\omega(\beta)\quad(\beta<K),\\
 K=u_\omega(K)<v_\omega(K),\qquad
 u_\omega(\beta)\ne v_\omega(\beta)\quad(K\le\beta<K_a^W).
\end{gathered}
\tag{5}
$$

因此旧上界确实在下一模型中作为第一次序数分歧出现，并且整个分歧区间一直到新的高度。单看旧高度在 W 中变正则，还看不出这个定位。

## 四　两张全局测度的共同入射

写 $I:W\to W'$ 为从 $q_\omega$ 再按 90 取一轮直接极限的第零层映射，$W'\subseteq W$。由 90 第二节，

$$
                   I(x)=e_i(x)\qquad(x\in W,\ q_i(x)=x).
\tag{6}
$$

于是 $I(a)=a$，$I(K)=K_a^W$，且

$$
             I[K]\subseteq K,\qquad \sup I[K]=K .
\tag{7}
$$

第一项包含由 (1) 得到。对 $\beta<K$，取 i 足够晚同时满足 $q_i(\beta)=\beta$ 和 $\beta<k_i$。第二项由序数不减。

[88 第三节](88-regularity-and-a-weakly-normal-ultrafilter-in-the-stable-model.zh-CN.md) 的三张超滤正是

$$
   U=\{X\in\mathcal P^W(\delta):\delta\in I(X)\},\qquad
   D=\{X\in\mathcal P^W(K):K\in I(X)\},\qquad
   M=\{X\in\mathcal P^W(\delta\times K):(\delta,K)\in I(X)\}.
\tag{8}
$$

对给定输入 X，用 (6) 取一个足够晚的 i，再用 (1) 逐项检验即可。特别地，它们对 W 的序数函数所作的商都是外部真正良序，按 (8) 在种子处求值便给出保序单射。这项结论不需用 W 的完备性推导外部良基性。

对[89](89-internal-local-ultrafilters-and-simultaneous-reflection.zh-CN.md) 的 $\widehat M$，令

$$
     B_i=\{Z\subseteq c_i\times k_i:(c_i,k_i)\in q_i(Z)\},\qquad
     B_\omega=e_i(B_i)
         =\{Z\in\mathcal P^W(\delta\times K):(\delta,K)\in q_\omega(Z)\}.
\tag{9}
$$

这里 $B_i$ 使用整个 $V_d$ 的幂集。89 的 $H_i$ 只在 W 的子集上量化，故 $H_i=B_i\cap\mathcal P^W(c_i\times k_i)$。将这条等式沿 $e_i$ 搬运，W 的有界限制之像在目标内是由 $q_\omega$ 作同一构造所得的 $W'$ 的相应限制，理由同 90 第二节。于是

$$
 \boxed{\quad H_\omega=e_i(H_i)=B_\omega\cap W'.\quad}
\tag{10}
$$

与 (8) 相同的种子计算表明 $\widehat M$ 是 I 在 $(\delta,K,H_\omega)$ 处所给的测度。
(10) 只是在 $W'$ 的幂集上使用 $q_\omega$ 的判定，不要求 $H_\omega=M$。由 89 式 (3) 左侧与 i 无关。式 (8) 对 $Z$ 所用的是 $I(Z)$，它确实属于 $W'$。这也解释了带样本求和为何能成立。
