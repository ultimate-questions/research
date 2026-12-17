/-!
# The logical problem of evil

`logical_problem_of_evil` shows the argument is valid once a bridge premise
is added: an all-powerful, all-knowing, wholly good being would leave no
evil. `no_clash_without_bridge` shows that without the bridge premise the
existence of such a being and of evil are logically consistent. So the whole
dispute is about the bridge premise, which is what the free will and
soul-making replies deny.
-/

namespace UQ

theorem logical_problem_of_evil (OmniGod Evil : Prop)
    (bridge : OmniGod → ¬ Evil)
    (evil_exists : Evil) :
    ¬ OmniGod :=
  fun g => bridge g evil_exists

theorem no_clash_without_bridge : ∃ (OmniGod Evil : Prop), OmniGod ∧ Evil :=
  ⟨True, True, trivial, trivial⟩

end UQ
