import UQ.Modal

/-!
A candidate x may exist at some worlds and be absent at others.
All comparisons are between worlds accessible from one point w.
The domain of candidates is fixed. No frame conditions are used.
-/

namespace UQ.Occupancy

variable {W X : Type} (F : Frame W) (w : W) (E : W → X → Prop)

def EmptyPossible : Prop := Pos F (fun v => ∀ x, ¬ E v x) w

def Fixed : Prop := ∃ x, Nec F (fun v => E v x) w

def Varying : Prop :=
  Nec F (fun v => ∃ x, E v x) w ∧ ∀ x, Pos F (fun v => ¬ E v x) w

def Sub (u v : W) : Prop := ∀ x, E u x → E v x

/-- The new world may omit more than either input. -/
def Combine : Prop :=
  ∀ u, F.R w u → ∀ v, F.R w v →
    ∃ t, F.R w t ∧ Sub E t u ∧ Sub E t v

/-- No accessible world has a strictly smaller inventory than m. -/
def Minimal : Prop :=
  ∃ m, F.R w m ∧ ∀ v, F.R w v → Sub E v m → Sub E m v

/-- One reachable inventory is contained in every reachable inventory. -/
def Least : Prop := ∃ m, F.R w m ∧ ∀ v, F.R w v → Sub E m v

theorem least_iff : Least F w E ↔ Combine F w E ∧ Minimal F w E := by
  constructor
  · rintro ⟨m, hm, below⟩
    exact ⟨fun u hu v hv => ⟨m, hm, below u hu, below v hv⟩,
      m, hm, fun v hv _ => below v hv⟩
  · rintro ⟨combine, m, hm, minimal⟩
    refine ⟨m, hm, ?_⟩
    intro v hv
    obtain ⟨t, ht, tm, tv⟩ := combine m hm v hv
    exact fun x hx => tv x (minimal t ht tm x hx)

/-- Each occupant of the least inventory would have to be fixed. -/
theorem joint_absence (combine : Combine F w E) (minimal : Minimal F w E)
    (noFixed : ¬ Fixed F w E) : EmptyPossible F w E := by
  obtain ⟨m, hm, below⟩ := (least_iff F w E).mpr ⟨combine, minimal⟩
  exact ⟨m, hm, fun x hx => noFixed ⟨x, fun v hv => below v hv x hx⟩⟩

theorem fixed_occupant (combine : Combine F w E) (minimal : Minimal F w E)
    (noEmpty : ¬ EmptyPossible F w E) : Fixed F w E :=
  Classical.byContradiction fun h => noEmpty (joint_absence F w E combine minimal h)

/-- Under the no-fixed-occupant assumption the two conditions are also necessary. -/
theorem exact_test (noFixed : ¬ Fixed F w E) :
    EmptyPossible F w E ↔ Combine F w E ∧ Minimal F w E := by
  constructor
  · rintro ⟨v, hv, empty⟩
    exact (least_iff F w E).mp ⟨v, hv, fun _ _ x hx => (empty x hx).elim⟩
  · exact fun h => joint_absence F w E h.1 h.2 noFixed

theorem varying_iff :
    Varying F w E ↔ ¬ EmptyPossible F w E ∧ ¬ Fixed F w E := by
  constructor
  · rintro ⟨occupied, omissible⟩
    constructor
    · rintro ⟨v, hv, empty⟩
      obtain ⟨x, hx⟩ := occupied v hv
      exact empty x hx
    · rintro ⟨x, fixed⟩
      obtain ⟨v, hv, absent⟩ := omissible x
      exact absent (fixed v hv)
  · rintro ⟨noEmpty, noFixed⟩
    constructor
    · intro v hv
      exact Classical.byContradiction fun h => noEmpty ⟨v, hv, fun x hx => h ⟨x, hx⟩⟩
    · intro x
      apply Classical.byContradiction
      intro h
      exact noFixed ⟨x, fun v hv => Classical.byContradiction fun hn => h ⟨v, hv, hn⟩⟩

theorem trichotomy :
    (EmptyPossible F w E ∨ Fixed F w E ∨ Varying F w E) ∧
    ¬ (EmptyPossible F w E ∧ Fixed F w E) ∧
    ¬ (EmptyPossible F w E ∧ Varying F w E) ∧
    ¬ (Fixed F w E ∧ Varying F w E) := by
  rw [varying_iff]
  refine ⟨?_, ?_, fun h => h.2.1 h.1, fun h => h.2.2 h.1⟩
  · by_cases he : EmptyPossible F w E
    · exact .inl he
    · by_cases hf : Fixed F w E
      · exact .inr (.inl hf)
      · exact .inr (.inr ⟨he, hf⟩)
  · rintro ⟨⟨v, hv, empty⟩, x, fixed⟩
    exact empty x (fixed v hv)

/-- A different question. Can a particular composite fail to exist? -/
theorem essential_part (whole part : MProp W)
    (requiresPart : Nec F (fun v => whole v → part v) w)
    (absent : Pos F (fun v => ¬ part v) w) :
    Pos F (fun v => ¬ whole v) w := by
  obtain ⟨v, hv, hp⟩ := absent
  exact ⟨v, hv, fun h => hp (requiresPart v hv h)⟩

namespace Examples

def universal (Y : Type) : Frame Y := ⟨fun _ _ => True⟩

-- The two worlds have inventories {A} and {B}. Both are minimal.
theorem two_worlds :
    Varying (universal Bool) false Eq ∧ Minimal (universal Bool) false Eq ∧
    ¬ Combine (universal Bool) false Eq := by
  have var : Varying (universal Bool) false Eq := by
    refine ⟨fun v _ => ⟨v, rfl⟩, ?_⟩
    intro x
    cases x
    · exact ⟨true, trivial, by decide⟩
    · exact ⟨false, trivial, by decide⟩
  have minim : Minimal (universal Bool) false Eq := by
    refine ⟨false, trivial, ?_⟩
    intro v _ h
    have e : false = v := h v rfl
    exact fun _ hx => e.symm.trans hx
  obtain ⟨ne, nf⟩ := (varying_iff _ _ _).mp var
  exact ⟨var, minim, fun c => ne (joint_absence _ _ _ c minim nf)⟩

-- World n contains exactly the candidates at or above n.
theorem tails :
    Varying (universal Nat) 0 (· ≤ ·) ∧ Combine (universal Nat) 0 (· ≤ ·) ∧
    ¬ Minimal (universal Nat) 0 (· ≤ ·) := by
  have var : Varying (universal Nat) 0 (· ≤ ·) :=
    ⟨fun v _ => ⟨v, Nat.le_refl v⟩, fun x => ⟨x+1, trivial, Nat.not_succ_le_self x⟩⟩
  have comb : Combine (universal Nat) 0 (· ≤ ·) :=
    fun u _ v _ => ⟨max u v, trivial,
      fun _ h => Nat.le_trans (Nat.le_max_left _ _) h,
      fun _ h => Nat.le_trans (Nat.le_max_right _ _) h⟩
  obtain ⟨ne, nf⟩ := (varying_iff _ _ _).mp var
  exact ⟨var, comb, fun m => ne (joint_absence _ _ _ comb m nf)⟩

-- Even excluding all members of any prescribed finite list is possible here.
theorem finite_absences (xs : List Nat) : ∃ n : Nat, ∀ x ∈ xs, ¬ n ≤ x := by
  induction xs with
  | nil => exact ⟨0, by simp⟩
  | cons x xs ih =>
    obtain ⟨n, hn⟩ := ih
    refine ⟨max (x + 1) n, ?_⟩
    intro y hy h
    cases List.mem_cons.mp hy with
    | inl same =>
      subst y
      exact Nat.not_succ_le_self x (Nat.le_trans (Nat.le_max_left _ _) h)
    | inr mem => exact hn y mem (Nat.le_trans (Nat.le_max_right _ _) h)

-- Each candidate exists in the actual world false, none in the alternative.
theorem empty_alternative :
    let E : Bool → Unit → Prop := fun v _ => v = false
    E false () ∧ EmptyPossible (universal Bool) false E ∧
      Least (universal Bool) false E := by
  have h : true ≠ false := by decide
  exact ⟨rfl, ⟨true, trivial, fun _ => h⟩, true, trivial, fun _ _ _ hx => (h hx).elim⟩

-- The same occupant persists. This refutes the inference to emptiness if
-- we remove the premise that no individual is necessary.
theorem constant_inventory :
    let E : Unit → Unit → Prop := fun _ _ => True
    Least (universal Unit) () E ∧ Fixed (universal Unit) () E ∧
      ¬ EmptyPossible (universal Unit) () E := by
  exact ⟨⟨(), trivial, fun _ _ _ h => h⟩, ⟨(), fun _ _ => trivial⟩,
    fun ⟨_, _, h⟩ => h () trivial⟩

-- Time is a separate reading. At n ticks before today the occupants
-- are n and n + 1. The older one is also present in the preceding tick.
def alive (n x : Nat) := x = n ∨ x = n + 1

theorem overlapping_lives :
    (∀ x n, x < n → ¬ alive n x) ∧
    (∀ n, ∃ x, alive n x ∧ alive (n + 1) x) := by
  constructor
  · intro x n h
    rintro (e | e)
    · exact (Nat.ne_of_lt h) e
    · exact (Nat.ne_of_lt (Nat.lt_succ_of_lt h)) e
  · exact fun n => ⟨n + 1, Or.inr rfl, Or.inl rfl⟩

end Examples
end UQ.Occupancy
