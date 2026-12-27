# 反向双层量词的一个最小反例，每项只查先后两位且要求相反

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [99](99-singular-counterexample.md) 的假设。$\lambda$ 为奇异强极限，$\operatorname{cf}(\lambda)=\kappa>\omega$，$2^\lambda=\lambda^+$，$\square_\lambda$。在任一 ZFC 宇宙中，给定任意不可数正则 $\kappa$，[100 第 2 节](100-local-separation.md) 给出的不添加实数的强迫都能达到这样的情形。

**定理。** 存在一个不确定的二进制交替游戏，长度 $\lambda$，I 胜的判定是

$$
      (\mathsf U_{\lambda^+}a)(\mathsf U_\kappa i)\
        \left(Y(p_{a,i})=b_{a,i}\ \land\ X(q_{a,i})=1-b_{a,i}\right)     \tag{1}
$$

其中 $p_{a,i}<q_{a,i}<\lambda$，$b_{a,i}\in 2$。每轮先由 I 下 $X$ 位，后由 II 下 $Y$ 位。因此每个最内层的条件只检查较早的 II 位及较晚的 I 位，而且指定二者取值相反。

只有一位时，任何两重这样的无界量词判定都确定，不限两个指标的次序或大小。

## 1. 由着色得到局部序号

取 [99](99-singular-counterexample.md) 的着色，这次同时使用其两种次可加性。即 $D_i(t)=\{s<t:c(s,t)\le i\}$ 的大小小于 $\lambda$，且

$$
                 s\in D_i(t)\Longrightarrow D_i(s)=D_i(t)\cap s.
$$

这是 [Lambie-Hanson–Rinot，Definition 1.2 及 Lemma 3.14(2)](https://papers.assafrinot.com/paper36.pdf#page=13) 中两条不等式分别给出左右包含。记 $r_i(t)=\operatorname{otp}(D_i(t))<\lambda$。则对每个 $i,t$，$s\mapsto r_i(s)$ 在 $D_i(t)\cup\{t\}$ 上按序双射到 $r_i(t)+1$。

若 $\lambda$ 本身强不可达，令 $\kappa=\lambda$，只需 $2^\lambda=\lambda^+$，同一证明也可用。此时着色由所引 Lemma 3.14(1) 得到。

## 2. 安排行棋位

为每对 $i<\kappa,\ r<\lambda$ 安排一组先后位置。

* II 有一列位置 $Y(i,r,v)$，$v:r+1\to 2$ 取遍所有这样的函数。
* I 有一个位置 $X(i,r)$，在这一组的全部 II 位置之后。

各组所用位置两两不交。因为 $2^{|r+1|}<\lambda$，这样的安排在 $\lambda$ 轮内可行。即使 $\lambda$ 奇异，也可将每个大小小于 $\lambda$ 的基数界 $\lambda_j$ 取自一条递增共尾列，先安排第一次满足 $i,r<\lambda_j$ 的各组。每层内至多 $\lambda_j$ 组，每组至多 $2^{\lambda_j}$ 个位置。排完任何真初段层数仍用掉少于 $\lambda$ 个位置。每个指定位置可独占一轮，该轮的另一位留空作无关动作。

## 3. 两组对角棋局

仍列举双方策略 $\sigma_t,\tau_t$，$t<\lambda^+$。在阶段 $t$，先作按 I 的 $\sigma_t$ 下的局 $W_t$，再作按 II 的 $\tau_t$ 下的局 $Z_t$。同时选出一份两位柱集 $P_{t,i}$，$i<\kappa$。

**作 $W_t$。** 对每个 $i$ 及 $r\ge r_i(t)$ 的全部 II 位，预先规定

$$
                           Y_{W_t}(i,r,v)=v(r_i(t)).                \tag{2}
$$

对每个 $s\in D_i(t)$，以前已定出的 $P_{s,i}$ 将检查 $r=r_i(s)$ 这一组的一个 II 位。让 $W_t$ 的相应位与 $P_{s,i}$ 要求的值相反。因为这些 $r_i(s)$ 两两不同且严格小于 $r_i(t)$，不会互相冲突，也不会触及 (2)。余下 II 位取零。这就给定 II 的所有动作，I 依 $\sigma_t$ 产生 $W_t$。

**作 $Z_t$。** 固定 $i$，令 $r=r_i(t)$。用以下各式指定一个 $v_{t,i}:r+1\to 2$，

$$
                 v_{t,i}(r_i(s))=X_{W_s}(i,r)
                             \qquad (s\in D_i(t)\cup\{t\}).
$$

由第 1 节知定义完整且无歧义。过去每个这样的局都在对应两位上相等，因为

$$
            Y_{W_s}(i,r,v_{t,i})=v_{t,i}(r_i(s))=X_{W_s}(i,r).
$$

第一步正是 (2)。令 II 依 $\tau_t$，让 I 在每个指定的 $X(i,r_i(t))$ 位置，选与已经看到的 $Y(i,r_i(t),v_{t,i})$ 相反的值。其余 I 位取零。这就得到 $Z_t$。

令 $P_{t,i}$ 指定刚刚使用的两个位置取 $Z_t$ 中的两个实际值。于是每个 $Z_t$ 满足它自己全部的 $P_{t,i}$。而对任一固定 $s,t$，$W_s$ 从某个 $i$ 起都不满足 $P_{t,i}$。

* $s=t$ 时，$W_s$ 在这两位相等。
* $s<t$ 时，对 $i\ge c(s,t)$，由上式 $W_s$ 在这两位相等。
* $s>t$ 时，对 $i\ge c(t,s)$，制作 $W_s$ 的第二类指令已经使其 II 位与要求相反。

取 $\pi:\lambda^+\to\lambda^+$ 每个纤维无界，在 (1) 的 $(a,i)$ 处使用 $P_{\pi(a),i}$。每个 $Z_t$ 在无界多个 $a$ 上通过全部内层要求。每个 $W_s$ 在每个 $a$ 上只通过有界多个内层要求。这就排除了所有普通胜策。

## 4. 单位条件一定可判

若每个 $(a,i)$ 只指定一位的值，按这一位的行棋人把指标分成两类。令 $\mathcal J$ 为所有未通过两重无界量词的指标子集。它是对有限并封闭的理想，因为同一指标序数内有限多个有界集的并仍有界，这可以对量词层数归纳。

若有一份 I 位的预定赋值，使由 I 控制的命中项集合不属于 $\mathcal J$，I 按它下就赢。否则如果 II 也有一份预定赋值，使 II 控制的命中项属于 $\mathcal J$，则 II 按它下就赢。若连这样的 II 赋值都没有，任意完整的 II 动作都已使 II 部分不在 $\mathcal J$ 中，因此 I 必胜。这个证明也适用于任意有限串嵌套无界量词。如此，对单一双重量词游戏，(1) 的两位已达到可能出现不确定的最小宽度。
