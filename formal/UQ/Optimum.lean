/-!
What it takes for one universe to be the optimum of some quantity.

U is a stock of possible universes and O a stock of outcomes.
`out v` is the outcome of universe v. A quantity is a number read off
the outcome alone. Nothing here says which universe is actual, how a
universe is picked or what an outcome contains.
-/

namespace UQ.Optimum

variable {U O : Type}

/-- The quantity q is strictly higher at u than at every other universe. -/
def StrictMax (q : U → Int) (u : U) : Prop := ∀ v, v ≠ u → q v < q u

/-- The quantity q is strictly lower at u than at every other universe. -/
def StrictMin (q : U → Int) (u : U) : Prop := ∀ v, v ≠ u → q u < q v

/-- No other universe has the outcome of u. -/
def Separated (out : U → O) (u : U) : Prop := ∀ v, v ≠ u → out v ≠ out u

/-- Some quantity read off outcomes has its unique maximum at u. -/
def OptimumOfSome (out : U → O) (u : U) : Prop :=
  ∃ g : O → Int, StrictMax (fun v => g (out v)) u

/-- Some quantity read off outcomes has its unique minimum at u. -/
def PessimumOfSome (out : U → O) (u : U) : Prop :=
  ∃ g : O → Int, StrictMin (fun v => g (out v)) u

/-- The quantity used is 1 on the outcome of u and 0 on every other outcome. -/
theorem optimum_of_some (out : U → O) (u : U) (sep : Separated out u) :
    OptimumOfSome out u := by
  classical
  refine ⟨fun o => if o = out u then 1 else 0, ?_⟩
  intro v hv
  have h : out v ≠ out u := sep v hv
  show (if out v = out u then (1 : Int) else 0) < (if out u = out u then (1 : Int) else 0)
  simp [h]

/-- The mirror: the same universe is the unique minimum of the opposite quantity. -/
theorem pessimum_of_some (out : U → O) (u : U) (sep : Separated out u) :
    PessimumOfSome out u := by
  classical
  refine ⟨fun o => if o = out u then 0 else 1, ?_⟩
  intro v hv
  have h : out v ≠ out u := sep v hv
  show (if out u = out u then (0 : Int) else 1) < (if out v = out u then (0 : Int) else 1)
  simp [h]

/-- A universe that shares its outcome with another is the unique maximum of nothing. -/
theorem separated_of_optimum (out : U → O) (u : U) (h : OptimumOfSome out u) :
    Separated out u := by
  obtain ⟨g, hg⟩ := h
  intro v hv same
  have lt : g (out v) < g (out u) := hg v hv
  rw [same] at lt
  exact Int.lt_irrefl _ lt

theorem separated_of_pessimum (out : U → O) (u : U) (h : PessimumOfSome out u) :
    Separated out u := by
  obtain ⟨g, hg⟩ := h
  intro v hv same
  have lt : g (out u) < g (out v) := hg v hv
  rw [same] at lt
  exact Int.lt_irrefl _ lt

/-- Being the optimum of some quantity says exactly that the outcome is unshared. -/
theorem optimum_iff_separated (out : U → O) (u : U) :
    OptimumOfSome out u ↔ Separated out u :=
  ⟨separated_of_optimum out u, optimum_of_some out u⟩

theorem optimum_iff_pessimum (out : U → O) (u : U) :
    OptimumOfSome out u ↔ PessimumOfSome out u :=
  ⟨fun h => pessimum_of_some out u (separated_of_optimum out u h),
   fun h => optimum_of_some out u (separated_of_pessimum out u h)⟩

/-- Whatever was picked and whatever the aim, some way of choosing yields that pick from that aim. -/
theorem indifferent_chooser (u : U) (aim : U → Int) :
    ∃ choose : (U → Int) → U, choose aim = u :=
  ⟨fun _ => u, rfl⟩

namespace Examples

/-- Two universes with one shared outcome: neither is the optimum of any quantity. -/
theorem shared_outcome_blocks :
    ¬ OptimumOfSome (fun _ : Bool => ()) true := by
  intro h
  exact separated_of_optimum _ _ h false (by decide) rfl

/-- A named quantity can fail where some quantity succeeds: here the count is highest elsewhere. -/
theorem named_quantity_can_fail :
    OptimumOfSome (fun b : Bool => b) false ∧
      ¬ StrictMax (fun b : Bool => if b then (1 : Int) else 0) false := by
  constructor
  · apply optimum_of_some
    intro v hv
    cases v
    · exact absurd rfl hv
    · decide
  · intro h
    have lt := h true (by decide)
    revert lt
    decide

end Examples

end UQ.Optimum
