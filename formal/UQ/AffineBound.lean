/-!
A fixed-endpoint argument about integer samples of affine length.
No field equations or geometric identities are derived here.
-/

namespace UQ

variable {Ray : Type}
    (reaches : Ray → Nat → Prop)   -- a ray reaches length n
    (above : Ray → Nat → Nat → Prop)  -- mean to n is at least 1/k

def ExpansionBound : Prop :=
  ∀ r n k, 0 < n → 0 < k → reaches r n → above r n k → n ≤ k

def Sustained : Prop :=
  ∃ r s k, 0 < s ∧ 0 < k ∧ reaches r s ∧
    ∀ n, s ≤ n → reaches r n → above r n k

def Bounded : Prop :=
  ∃ r k, ∀ n, reaches r n → n ≤ k

theorem affine_bound
    (budget : ExpansionBound reaches above)
    (sustained : Sustained reaches above) :
    Bounded reaches := by
  obtain ⟨r, s, k, hs, hk, start, floor⟩ := sustained
  have sk := budget r s k hs hk start (floor s (Nat.le_refl s) start)
  refine ⟨r, k, fun n hit => ?_⟩
  cases Nat.le_total n s with
  | inl early => exact Nat.le_trans early sk
  | inr late => exact budget r n k (Nat.lt_of_lt_of_le hs late) hk hit (floor n late hit)

namespace AffineExamples

-- One abstract ray, with positive means 1/n at all positive lengths.
def reciprocal (_ : Unit) (n k : Nat) := 0 < n ∧ n ≤ k
def forever (_ : Unit) (_ : Nat) := True
def untilLength (limit : Nat) (_ : Unit) (n : Nat) := n ≤ limit

theorem within_budget (available : Unit → Nat → Prop) :
    ExpansionBound available reciprocal :=
  fun _ _ _ _ _ _ h => h.2

theorem finite_case (limit : Nat) (h : 0 < limit) :
    ExpansionBound (untilLength limit) reciprocal ∧
    Sustained (untilLength limit) reciprocal :=
  ⟨within_budget _, (), 1, limit, Nat.zero_lt_succ _, h, h, fun _ hn hit => ⟨hn, hit⟩⟩

theorem unbounded : ¬ Bounded forever := by
  rintro ⟨r, k, bound⟩
  exact Nat.not_succ_le_self k (bound (k + 1) trivial)

-- Switching from one k for every n to a new k for each n loses the conclusion.
theorem pointwise_only :
    ExpansionBound forever reciprocal ∧
    (∀ n, 0 < n → ∃ k, 0 < k ∧ reciprocal () n k) ∧
    ¬ Sustained forever reciprocal ∧ ¬ Bounded forever :=
  ⟨within_budget _, fun n hn => ⟨n, hn, hn, Nat.le_refl _⟩,
    fun h => unbounded (affine_bound _ _ (within_budget _) h), unbounded⟩

-- A constant mean of one does not constrain length without the integral bound.
def constantOne (_ : Unit) (n k : Nat) := 0 < n ∧ 0 < k

theorem no_budget :
    Sustained forever constantOne ∧ ¬ Bounded forever :=
  ⟨⟨(), 1, 1, Nat.zero_lt_succ _, Nat.zero_lt_succ _, trivial,
    fun _ hn _ => ⟨hn, Nat.zero_lt_succ _⟩⟩, unbounded⟩

-- A bounded ray with zero mean shows that the converse fails as well.
theorem no_converse :
    Bounded (untilLength 1) ∧ ¬ Sustained (untilLength 1) (fun _ _ _ => False) := by
  refine ⟨⟨(), 1, fun _ h => h⟩, ?_⟩
  rintro ⟨_, s, _, _, _, hit, floor⟩
  exact floor s (Nat.le_refl _) hit

end AffineExamples
end UQ
