import UQ.Modal

/-!
# The modal ontological argument and its mirror image

`G w` reads "a maximally great being exists at world `w`".

Results, all machine-checked:

* `ontological`: from "necessarily, if G then necessarily G" and "possibly G"
  it follows that G, provided accessibility is symmetric (axiom B).
* `reverse_ontological`: from the same first premise and "possibly not G" it
  follows that not G, provided accessibility is reflexive (axiom T). Symmetry
  is not needed here. Neither frame condition implies the other.
* `possibility_premises_clash`: so the two possibility premises cannot both
  hold. Whoever accepts the first premise and symmetry must reject one.
* `ontological_needs_symmetry`: without symmetry the argument is invalid,
  even on a reflexive and transitive (S4) frame. A two-world countermodel
  is given.

What this does not show: which possibility premise is true. The checker
verifies that the conclusion follows. It is silent on the premises.
-/

namespace UQ

universe u
variable {W : Type u}

/-- The modal ontological argument (Hartshorne and Plantinga form). -/
theorem ontological (F : Frame W) (hB : Symmetric F) (G : MProp W) (w : W)
    (necessary_if_actual : Nec F (fun v => G v → Nec F G v) w)
    (possible : Pos F G w) :
    G w := by
  obtain ⟨v, hwv, hGv⟩ := possible
  exact necessary_if_actual v hwv hGv w (hB w v hwv)

/-- The mirror argument: the same form yields the opposite conclusion. -/
theorem reverse_ontological (F : Frame W) (hT : Reflexive F) (G : MProp W) (w : W)
    (necessary_if_actual : Nec F (fun v => G v → Nec F G v) w)
    (possibly_absent : Pos F (fun v => ¬ G v) w) :
    ¬ G w := by
  intro hG
  obtain ⟨v, hwv, hnG⟩ := possibly_absent
  exact hnG (necessary_if_actual w (hT w) hG v hwv)

/-- The two possibility premises are jointly inconsistent with the rest. -/
theorem possibility_premises_clash (F : Frame W) (hT : Reflexive F) (hB : Symmetric F)
    (G : MProp W) (w : W)
    (necessary_if_actual : Nec F (fun v => G v → Nec F G v) w)
    (possible : Pos F G w)
    (possibly_absent : Pos F (fun v => ¬ G v) w) :
    False :=
  reverse_ontological F hT G w necessary_if_actual possibly_absent
    (ontological F hB G w necessary_if_actual possible)

/-- Without symmetry the ontological argument fails. Countermodel: two
worlds, `false` (actual) and `true`. Every world sees itself and `false`
sees `true` but `true` does not see `false`. G holds only at `true`. The
frame is reflexive and transitive, both premises hold at `false` and the
conclusion is false there. -/
theorem ontological_needs_symmetry :
    ∃ (F : Frame Bool) (G : MProp Bool) (w : Bool),
      Reflexive F ∧ Transitive F ∧
      Nec F (fun v => G v → Nec F G v) w ∧ Pos F G w ∧ ¬ G w := by
  refine ⟨⟨fun a b => a = false ∨ b = true⟩, fun v => v = true, false, ?_, ?_, ?_, ?_, ?_⟩
  · intro a
    cases a
    · exact Or.inl rfl
    · exact Or.inr rfl
  · intro a b c hab hbc
    cases hab with
    | inl h => exact Or.inl h
    | inr h =>
      cases hbc with
      | inl h' => rw [h] at h'; exact absurd h' (by decide)
      | inr h' => exact Or.inr h'
  · intro v _ hv u hvu
    cases hvu with
    | inl h => rw [hv] at h; exact absurd h (by decide)
    | inr h => exact h
  · exact ⟨true, Or.inr rfl, rfl⟩
  · intro h
    exact absurd h (by decide)

end UQ
