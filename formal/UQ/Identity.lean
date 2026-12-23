/- A case names one candidate under one protocol. The view includes everything
   the judge can see. Nothing here specifies a theory of personal identity. -/
namespace UQ.Identity

variable {W O : Type} (view : W → O) (same : W → Prop)

def Overlap : Prop :=
  ∃ w v, same w ∧ ¬ same v ∧ view w = view v

def Identifiable : Prop :=
  ∃ accept : O → Prop, ∀ w, accept (view w) ↔ same w

theorem indistinguishable (pair : Overlap view same) :
    ¬ Identifiable view same := by
  obtain ⟨w, v, hw, hv, eq⟩ := pair
  rintro ⟨accept, correct⟩
  have yes := (correct w).mpr hw
  rw [eq] at yes
  exact hv ((correct v).mp yes)

theorem separation (disjoint : ¬ Overlap view same) :
    Identifiable view same := by
  refine ⟨fun o => ∃ w, same w ∧ view w = o, ?_⟩
  intro v
  constructor
  · rintro ⟨w, hw, eq⟩
    exact Classical.byContradiction fun hv => disjoint ⟨w, v, hw, hv, eq⟩
  · exact fun hv => ⟨v, hv, rfl⟩

-- An identical transcript can be arbitrarily long. Exposing a distinguishing
-- observation changes the premise. These labels are stipulations in a toy model.
theorem sharedTranscript {T : Type} (t : T) :
    Overlap (fun _ : Bool => t) (fun b => b = true) :=
  ⟨true, false, rfl, Bool.false_ne_true, rfl⟩

theorem distinctTranscripts :
    Identifiable (fun b : Bool => b) (fun b => b = true) :=
  ⟨fun b => b = true, fun _ => Iff.rfl⟩

end UQ.Identity
