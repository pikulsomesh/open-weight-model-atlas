"""RAIL adapter (rail/run.py): waveform encoding and the chat request sent to llama-server."""
import base64
import importlib.util
import io
import wave
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("rail_run", Path(__file__).parents[1] / "rail" / "run.py")
rail_run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rail_run)


def test_wav_is_mono_16k_and_clipped():
    with wave.open(io.BytesIO(rail_run.wav_bytes(np.array([0.0, 2.0, -2.0])))) as w:
        assert (w.getnchannels(), w.getframerate(), w.getnframes()) == (1, 16000, 3)
        assert np.frombuffer(w.readframes(3), "<i2").tolist() == [0, 32767, -32767]


def test_chat_body_keeps_clip_order_and_decodes_greedily():
    b = rail_run.chat_body([b"a", b"b"], "which?", 512)
    content = b["messages"][0]["content"]
    assert [base64.b64decode(c["input_audio"]["data"]) for c in content[:2]] == [b"a", b"b"]
    assert content[-1] == {"type": "text", "text": "which?"}
    assert b["temperature"] == 0 and b["top_k"] == 1 and b["max_tokens"] == 512
    assert b["chat_template_kwargs"] == {"enable_thinking": False}
