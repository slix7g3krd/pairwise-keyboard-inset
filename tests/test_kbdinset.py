import pytest
import mobile.kbdinset as mod

CASES = [
    ("kbd_height_avoid", (1,)),
    ("kbd_panel_equal", (1,)),
    ("kbd_landscape_rest", (1,)),
    ("kbd_restore_origin", (1,)),
    ("kbd_candidate_listen", (1,)),
    ("kbd_visible_scroll", (1,)),
    ("load_kbdinset", (1,)),
    ("build_kbdinset", (1,)),
    ("render_kbdinset", (1,)),
    ("validate_kbdinset", (1,)),
    ("metrics_kbdinset", (1,)),
    ("audit_kbdinset", (1,)),
    ("fallback_kbdinset", (1,)),
    ("determinism_kbdinset", (1,)),
    ("replay_kbdinset", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
