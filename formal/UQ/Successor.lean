/- One original subject, two sites. Each row describes a whole case.
   The labels are within-case claims, with no equality across cases. -/
namespace UQ.Successor

inductive Run where
  | solo (site : Bool)
  | both

abbrev Labels := Run → Bool → Prop

def Alone (same : Labels) := same (.solo false) false

def EqualSites (same : Labels) :=
  same (.solo false) false ↔ same (.solo true) true

def Independent (same : Labels) :=
  ∀ i, same (.solo i) i → same .both i

def Exclusive (same : Labels) :=
  ¬ (same .both false ∧ same .both true)

theorem single_copy (same : Labels) (sites : EqualSites same)
    (keep : Independent same) (one : Exclusive same) : ¬ Alone same := by
  intro left
  exact one ⟨keep false left, keep true (sites.mp left)⟩

-- With interchangeable solo sites and strict identity, the issue is exact.
-- A denial of solo survival makes the one-way preservation condition vacuous.
theorem crux (same : Labels) (sites : EqualSites same) (one : Exclusive same) :
    Independent same ↔ ¬ Alone same := by
  refine ⟨fun keep => single_copy same sites keep one, ?_⟩
  intro no i hi
  cases i
  · exact (no hi).elim
  · exact (no (sites.mpr hi)).elim

-- Qualification represents the disputed causal psychological relation.
def Unique (q : Labels) (r : Run) (i : Bool) :=
  q r i ∧ ∀ j, q r j → j = i

def UniqueRule (q same : Labels) :=
  ∀ r i, Unique q r i → same r i

theorem sole_successor (q same : Labels) (qualifies : Unique q (.solo false) false)
    (rule : UniqueRule q same) : Alone same :=
  rule _ _ qualifies

-- In the archive example each running site qualifies, even if both run.
def active : Labels
  | .solo i, j => j = i
  | .both, _ => True

-- Remove equal treatment of the two sites. A privileged site can work alone.
def privileged : Labels := fun r i => active r i ∧ i = false

example : Independent privileged ∧ Exclusive privileged ∧ Alone privileged := by
  exact ⟨fun _ h => ⟨True.intro, h.2⟩, fun h => Bool.false_ne_true h.2.2.symm, rfl, rfl⟩

-- Remove preservation. Only the lone successor inherits identity.
def unbranched : Labels
  | .solo i, j => j = i
  | .both, _ => False

theorem rival : EqualSites unbranched ∧ Exclusive unbranched ∧ Alone unbranched ∧
    ¬ Independent unbranched ∧ UniqueRule active unbranched := by
  refine ⟨Iff.intro (fun _ => rfl) (fun _ => rfl), fun h => h.1, rfl,
    fun keep => keep false rfl, ?_⟩
  intro r i h
  cases r with
  | solo _ => exact h.1
  | both => exact Bool.false_ne_true ((h.2 false trivial).trans (h.2 true trivial).symm)

-- Remove exclusivity. The relation can branch, as inheritance of memories can.
example : EqualSites active ∧ Independent active ∧ Alone active :=
  ⟨Iff.intro (fun _ => rfl) (fun _ => rfl), fun _ _ => trivial, rfl⟩

def noneQualify : Labels := fun _ _ => False

-- Probe the two positive premises separately.
example : UniqueRule noneQualify noneQualify ∧ ¬ Alone noneQualify :=
  ⟨fun _ _ h => h.1, fun h => h⟩

example : Unique active (.solo false) false ∧ ¬ Alone noneQualify :=
  ⟨⟨rfl, fun _ h => h⟩, fun h => h⟩

end UQ.Successor
