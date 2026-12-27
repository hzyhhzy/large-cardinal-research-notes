# Ketonen.lean 接口草案

> 历史记录。现行形式化及其验证方法见 [Lean 项目](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md)。

以 Lean 4.33.1、Init/Std 和仓库自建 ZF 模型为基础。集合变量、集合图和序数均为任意模型内的 V 项。WFOn 检查模型内的非空子集。DT、DP 引理保证定义均为一阶。

## 1. 对上层的接口

在 namespace Bk，variable {V : Type} [ZF V]，记号同 Sets.lean 和 Rank.lean。

~~~lean
def Ultra (a D : V) : Prop :=
  D ⊆ pow a ∧ a ∈ D ∧
  (∀ A B, A ⊆ a → B ⊆ a → (cap A B ∈ D ↔ A ∈ D ∧ B ∈ D)) ∧
  (∀ A, A ⊆ a → (diff a A ∈ D ↔ A ∉ D))

-- 设 u : Ultra a D
Ultra.subset u : D ⊆ pow a
Ultra.full u : a ∈ D
Ultra.cap_iff u (hA : A ⊆ a) (hB : B ⊆ a) :
  cap A B ∈ D ↔ A ∈ D ∧ B ∈ D
Ultra.diff_iff u (hA : A ⊆ a) : diff a A ∈ D ↔ A ∉ D
Ultra.iff_of_agree u (hz : Z ∈ D) (hA : A ⊆ a) (hB : B ⊆ a)
    (h : ∀ x, x ∈ Z → (x ∈ A ↔ x ∈ B)) : A ∈ D ↔ B ∈ D
Ultra.mono u (hA : A ∈ D) (hAB : A ⊆ B) (hB : B ⊆ a) : B ∈ D

def less (a f g : V) := sep a (fun x => app f x ∈ app g x)
def trace (e a ξ : V) := sep (pow a) (fun A => ξ ∈ app e A)
def movedSet (p h : V) := sep h (fun x => x ∈ app p x)
def KW (h a : V) : V := ...
def KRel (h a D E : V) : Prop := ...
def kRank (h a : V) := rank (KW h a) (KRel h a)

mem_less : x ∈ less a f g ↔ x ∈ a ∧ app f x ∈ app g x
mem_trace : A ∈ trace e a ξ ↔ A ⊆ a ∧ ξ ∈ app e A
mem_movedSet : x ∈ movedSet p h ↔ x ∈ h ∧ x ∈ app p x
ultra_of_mem_KW (hD : D ∈ KW h a) : Ultra a D
kWF (ho : Ord h)
    (small : ∀ a, a ∈ h → WFOn (KW h a) (KRel h a) →
      ∀ D, D ∈ KW h a → app (kRank h a) D ∈ h) :
    WFOn (KW h h) (KRel h h)

def TraceLaws (e h a : V) : Prop :=
  Ord (app e h) ∧
  (∀ A B, A ⊆ a → B ⊆ a → app e (cap A B) = cap (app e A) (app e B)) ∧
  (∀ A, A ⊆ a → app e (diff a A) = diff (app e a) (app e A)) ∧
  (∀ f, IsFun f a h → IsFun (app e f) (app e a) (app e h)) ∧
  (∀ f g, IsFun f a h → IsFun g a h →
    app e (less a f g) = less (app e a) (app e f) (app e g))

trace_mem_KW (laws : TraceLaws e h a) (hi : x ∈ app e a)
    (small : a ∈ h → app e h = h) : trace e a x ∈ KW h a

def MoveLaws (p h D : V) : Prop :=
  app p h = h ∧
  (∀ x, x ∈ h → x = app p x ∨ x ∈ app p x) ∧
  (∀ A, A ⊆ h → ∀ x, x ∈ h → (x ∈ A ↔ app p x ∈ app p A)) ∧
  (∀ A, A ⊆ h → app p A ⊆ h) ∧
  (∀ x, x ∈ h → TraceLaws p h x) ∧
  (∀ A, A ⊆ h → ∀ x, x ∈ h → app p (cap A x) = cap (app p A) (app p x)) ∧
  (∀ A, A ⊆ h → (A ∈ D ↔ app p A ∈ app p D))

movedSet_KRel (ho : Ord h) (laws : MoveLaws p h D)
    (hD : D ∈ KW h h) (hpD : app p D ∈ KW h h)
    (hm : movedSet p h ∈ app p D) : KRel h h D (app p D)
moved_KRel (ho : Ord h) (laws : MoveLaws p h D)
    (hD : D ∈ KW h h) (hpD : app p D ∈ KW h h)
    (hne : app p D ≠ D) : KRel h h D (app p D)
~~~

## 2. 内部证明的精简

令 R(a,U)(f,g) 表示 less a f g ∈ U，函数集 funcs a h 上的内部秩记为 r(a,U)。KW h a 中的超滤要求 R 在该集合上内在良基，且 a∈h 时所有 r(a,U)(f) 属于 h。低层加入这个直接的界，不必把纸面 Lemma 5 的部分满射论证形式化。

对 trace，映射 f ↦ app (app e f) ξ 直接严格保序。它取值于 app e h，且低层时这等于 h。由秩极小性得 KW 所需的一切。比较使用未取商的函数集，因此等价类代表不必选择。

写 valid h a w 为那些 x∈a 且 app w x∈KW h x 的点，pull a w A 为那些 x∈a 且 cap A x ∈ app w x 的点。lim a E w 是满足 pull a w A ∈ E 的全部 A⊆a。KRel h a D E 表示存在集合 w 使得 valid h a w∈E 且 D=lim a E w。只要求 app w x 在相关坐标满足约束，w 无须全局形状条件。

对 lim，函数 f 投影到 x ↦ r(x,app w x)(f|x)，无效坐标填 x。和滤子对函数的比较传到 E 的函数比较，再取 E 的规范秩，获得同样低于 h 的界（当 a∈h 时）。填充值由 ifSet 确保无效点也有界。只用 x∈a⊆h，所以 h=∅ 时无需单独处理。

良基性用内部 Ord.induction。对非空子集 Y 取 E∈Y；若 E 非极小，则收集所有见证链 KRel h a D E 且 D∈Y 的 w 所给的打分函数 x ↦ app (kRank h x) (app w x)，无效处填 x。函数集合由 funcs a h 作分离得到。对该子集用 E 上比较的 WFOn，取分数最小的 w。若此 D 有前驱 C∈Y，由 v 见证，则 u(x)=lim x (app w x) v 见证 C 在 E 下方。在 valid(w) 与 pull(w, valid(v)) 的交上打分严格下降。矛盾，故 D 极小。这省去额外的序数最小值。

最后 movedSet_KRel 将在 p(D) 下为大的移动点集合直接转成 KRel。若 p(D)=D，则内部秩排除自环，也能推出固定点集属于 D。

## 3. 已编译的五个辅助引理

以下实际签名均在 Ketonen.lean 最后一节。`KSmall h` 是 kWF 中 small 形参的定义。

~~~lean
theorem KSmall.of_no_surj (ho : Ord h)
    (hno : ∀ a, a ∈ h → ∀ s : V, s ⊆ pow (pow a) → ∀ g : V, IsFun g s h →
      ¬ ∀ y, y ∈ h → ∃ x, x ∈ s ∧ app g x = y) : KSmall h

theorem kRank_isFun {L : V} (wf : WFOn (KW h h) (KRel h h)) (ol : Ord L)
    (hno : ∀ s : V, s ⊆ pow (pow h) → ∀ g : V, IsFun g s L →
      ¬ ∀ y, y ∈ L → ∃ x, x ∈ s ∧ app g x = y) :
    IsFun (kRank h h) (KW h h) L

theorem kRank_lt (wf : WFOn (KW h a) (KRel h a))
    (hD : D ∈ KW h a) (hE : E ∈ KW h a) (hr : KRel h a D E) :
    app (kRank h a) D ∈ app (kRank h a) E

theorem fixed_of_rank_eq (ho : Ord h) (wf : WFOn (KW h h) (KRel h h))
    (laws : MoveLaws p h D) (hD : D ∈ KW h h) (hpD : app p D ∈ KW h h)
    (he : app (kRank h h) (app p D) = app (kRank h h) D) : app p D = D

theorem large_of_fixed (ho : Ord h) (wf : WFOn (KW h h) (KRel h h))
    (laws : MoveLaws p h D) (hD : D ∈ KW h h) (hf : app p D = D)
    (ha : A ⊆ h) (hs : ∀ x, x ∈ h → app p x = x → x ∈ A) : A ∈ D
~~~
