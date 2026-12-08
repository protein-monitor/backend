from app.targets import protein_target


def test_protein_target_80_kg():
    assert protein_target(80) == 144
