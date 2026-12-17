/-!
# The kalam cosmological argument, first stage

Valid in first-order logic. Note what the conclusion is: the universe has a
cause. That the cause is a mind, or a god, needs further premises that are
not part of this argument and are tracked as separate claims in the ledger.
-/

namespace UQ

theorem kalam {Thing : Type} (BeginsToExist HasCause : Thing → Prop) (cosmos : Thing)
    (whatever_begins_has_a_cause : ∀ x, BeginsToExist x → HasCause x)
    (the_universe_began : BeginsToExist cosmos) :
    HasCause cosmos :=
  whatever_begins_has_a_cause cosmos the_universe_began

end UQ
