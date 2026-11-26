from app.layers.l2_dkarsa.prompts import get_l2_system_prompt


def test_dkarsa_prompt_protects_public_invitation_data():
    prompt = get_l2_system_prompt()

    assert "PRIVASI UNDANGAN, RSVP, DAN DATA TAMU" in prompt
    assert "DILARANG mengungkapkan nama lengkap tamu" in prompt
    assert "status pembayaran" in prompt
