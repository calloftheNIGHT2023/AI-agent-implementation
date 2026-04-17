from __future__ import annotations

import json
from pathlib import Path

from agents.models import SessionTranscript, SessionTurn


class ConversationRepository:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def initialize(self) -> None:
        if not self.file_path.exists():
            self.file_path.write_text("{}", encoding="utf-8")

    def append_turn(self, session_id: str, role: str, content: str) -> None:
        data = self._load_all()
        turns = data.setdefault(session_id, [])
        turns.append({"role": role, "content": content})
        self.file_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def get_session(self, session_id: str) -> SessionTranscript:
        data = self._load_all()
        turns = [SessionTurn(**item) for item in data.get(session_id, [])]
        return SessionTranscript(session_id=session_id, turns=turns)

    def _load_all(self) -> dict[str, list[dict[str, str]]]:
        if not self.file_path.exists():
            return {}
        raw_text = self.file_path.read_text(encoding="utf-8").strip()
        if not raw_text:
            return {}
        try:
            data = json.loads(raw_text)
        except json.JSONDecodeError:
            return {}
        return data if isinstance(data, dict) else {}
