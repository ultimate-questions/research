/-!
# Modal logic by semantic embedding

A modal proposition is a predicate on possible worlds. Necessity and
possibility quantify over the worlds reachable through an accessibility
relation. Nothing is assumed about that relation here. Each theorem states
the frame conditions it needs as explicit hypotheses, so the checker tells us
which modal logic an argument really depends on.

This file uses only the Lean core library.
-/

namespace UQ

universe u

/-- A modal proposition: true or false at each world. -/
abbrev MProp (W : Type u) := W → Prop

/-- A frame: which worlds are possible relative to which. -/
structure Frame (W : Type u) where
  R : W → W → Prop

variable {W : Type u}

/-- Necessity: true at every accessible world. -/
def Nec (F : Frame W) (p : MProp W) : MProp W :=
  fun w => ∀ v, F.R w v → p v

/-- Possibility: true at some accessible world. -/
def Pos (F : Frame W) (p : MProp W) : MProp W :=
  fun w => ∃ v, F.R w v ∧ p v

/-- Frame condition for axiom T. -/
def Reflexive (F : Frame W) : Prop := ∀ a, F.R a a

/-- Frame condition for axiom B. -/
def Symmetric (F : Frame W) : Prop := ∀ a b, F.R a b → F.R b a

/-- Frame condition for axiom 4. -/
def Transitive (F : Frame W) : Prop := ∀ a b c, F.R a b → F.R b c → F.R a c

/-- Possibility and necessity are dual. -/
theorem pos_iff_not_nec_not (F : Frame W) (p : MProp W) (w : W) :
    Pos F p w ↔ ¬ Nec F (fun v => ¬ p v) w := by
  constructor
  · intro ⟨v, hR, hp⟩ h
    exact h v hR hp
  · intro h
    apply Classical.byContradiction
    intro hne
    apply h
    intro v hR hp
    exact hne ⟨v, hR, hp⟩

/-- Axiom T holds on reflexive frames: what is necessary is true. -/
theorem nec_imp_true (F : Frame W) (hT : Reflexive F) (p : MProp W) (w : W) :
    Nec F p w → p w :=
  fun h => h w (hT w)

/-- Axiom B holds on symmetric frames: what is true is necessarily possible. -/
theorem true_imp_nec_pos (F : Frame W) (hB : Symmetric F) (p : MProp W) (w : W) :
    p w → Nec F (Pos F p) w :=
  fun hp v hR => ⟨w, hB w v hR, hp⟩

end UQ
