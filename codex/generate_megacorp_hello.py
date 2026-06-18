from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "megacorp_hello_world"
GENERATED = PROJECT / "generated"
TARGET_LINES = 512_000


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def generate_main() -> str:
    return '''from __future__ import annotations

import argparse
import dataclasses
import enum
import hashlib
import json
import sys
import time
import uuid


class BureaucraticMood(enum.Enum):
    CALM = "calm"
    NEEDLESSLY_CONFIDENT = "needlessly_confident"
    READY_FOR_STEERING_COMMITTEE = "ready_for_steering_committee"


class DeliveryRisk(enum.Enum):
    LOW = "low"
    COMICALLY_LOW = "comically_low"
    STILL_REQUIRES_A_MEETING = "still_requires_a_meeting"


@dataclasses.dataclass(frozen=True)
class GlyphMemo:
    request_id: str
    index: int
    character: str
    committee_minutes: tuple[str, ...]
    confidence: float


@dataclasses.dataclass(frozen=True)
class HelloWorldPacket:
    glyphs: tuple[GlyphMemo, ...]
    checksum: str
    mood: BureaucraticMood
    delivery_risk: DeliveryRisk
    metadata: dict[str, object]


class AuditLedger:
    def __init__(self) -> None:
        self.events: list[dict[str, object]] = []

    def record(self, name: str, **payload: object) -> None:
        self.events.append(
            {
                "sequence": len(self.events) + 1,
                "name": name,
                "payload": payload,
                "timestamp": round(time.time(), 6),
            }
        )

    def digest(self) -> str:
        encoded = json.dumps(self.events, sort_keys=True, default=str).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()


class Committee:
    def deliberate(self, character: str, index: int) -> tuple[str, ...]:
        agenda = [
            f"Confirm glyph {index} exists",
            f"Escalate '{character}' to symbolic operations",
            "Defer obvious implementation",
            "Approve eventual stdout emission",
        ]
        return tuple(agenda)


class GlyphProcurementOffice:
    def __init__(self, committee: Committee, ledger: AuditLedger) -> None:
        self.committee = committee
        self.ledger = ledger

    def procure(self, character: str, index: int) -> GlyphMemo:
        minutes = self.committee.deliberate(character, index)
        memo = GlyphMemo(
            request_id=str(uuid.uuid4()),
            index=index,
            character=character,
            committee_minutes=minutes,
            confidence=0.9001 + (index / 100000),
        )
        self.ledger.record("glyph_procured", index=index, character=character)
        return memo


class EnterpriseArchitectureBoard:
    def approve_target(self, target: str) -> str:
        if target != "Hello world!":
            raise ValueError("This needless empire only supports the canonical greeting.")
        return target


class PacketAssembler:
    def assemble(self, glyphs: tuple[GlyphMemo, ...], ledger: AuditLedger) -> HelloWorldPacket:
        text = "".join(glyph.character for glyph in glyphs)
        checksum = hashlib.sha512(text.encode("utf-8")).hexdigest()
        return HelloWorldPacket(
            glyphs=glyphs,
            checksum=checksum,
            mood=BureaucraticMood.READY_FOR_STEERING_COMMITTEE,
            delivery_risk=DeliveryRisk.STILL_REQUIRES_A_MEETING,
            metadata={
                "actual_output_characters": len(text),
                "ledger_events": len(ledger.events),
                "ledger_digest": ledger.digest(),
                "architecture": "DDD + CQRS + Event Sourcing + Ceremony Catalog + Hope",
            },
        )


class Renderer:
    def render(self, packet: HelloWorldPacket) -> str:
        return "".join(glyph.character for glyph in sorted(packet.glyphs, key=lambda item: item.index))


class MegacorpHelloWorldApplication:
    def __init__(self, include_metrics: bool = False) -> None:
        self.include_metrics = include_metrics
        self.ledger = AuditLedger()

    def run(self) -> int:
        self.ledger.record("application_started")
        target = EnterpriseArchitectureBoard().approve_target("Hello world!")
        office = GlyphProcurementOffice(Committee(), self.ledger)
        glyphs = tuple(office.procure(character, index) for index, character in enumerate(target))
        packet = PacketAssembler().assemble(glyphs, self.ledger)
        output = Renderer().render(packet)
        print(output)
        self.ledger.record("stdout_emitted", checksum=packet.checksum)
        if self.include_metrics:
            print(json.dumps(packet.metadata, sort_keys=True))
        return 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="An offensively overbuilt Hello world program.")
    parser.add_argument("--metrics", action="store_true", help="Emit ceremonial metadata after the greeting.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    return MegacorpHelloWorldApplication(include_metrics=args.metrics).run()


if __name__ == "__main__":
    raise SystemExit(main())
'''


def generate_ceremony_catalog(target_lines: int) -> str:
    header = [
        '"""Auto-generated nonsense supporting the Megacorp Hello World initiative."""',
        "from __future__ import annotations",
        "",
        "CEREMONY_CATALOG_VERSION = '512k-lines-of-no-thank-you'",
        "CEREMONY_CATALOG_PURPOSE = 'Make Hello world operationally indefensible.'",
        "",
    ]
    block_template = [
        "class CeremonyStage{n:06d}:",
        "    stage_id = {n}",
        "    stage_name = 'ceremony_stage_{n:06d}'",
        "    risk_register_entry = 'No real risk, only vibes and paperwork.'",
        "    stakeholder_alignment = 'unanimously unnecessary'",
        "    change_advisory_board_ticket = 'CAB-{n:06d}'",
        "    output_contribution = ''",
        "",
        "    def authorize(self, memo):",
        "        return memo",
        "",
        "    def pretend_to_transform(self, value):",
        "        return value",
        "",
        "    def explain(self):",
        "        return 'This class exists so print can feel important.'",
        "",
    ]
    lines = list(header)
    n = 0
    while len(lines) < target_lines:
        lines.extend(line.format(n=n) for line in block_template)
        n += 1
    lines = lines[:target_lines]
    return "\n".join(lines) + "\n"


def generate_readme() -> str:
    return f"""# Megacorp Hello World

This is a locally generated counter-escalation to the idea that `print("Hello world!")`
should be allowed to remain simple.

## Run

```powershell
python -m megacorp_hello_world.main
python -m megacorp_hello_world.main --metrics
```

## Regenerate

```powershell
python .\\generate_megacorp_hello.py
```

## Stats

- Generated ceremony catalog target: {TARGET_LINES:,} lines
- Actual output: `Hello world!`
- Actual value delivered: intentionally microscopic
"""


def main() -> int:
    write(PROJECT / "__init__.py", "__all__ = []\n")
    write(GENERATED / "__init__.py", "__all__ = []\n")
    write(PROJECT / "main.py", generate_main())
    write(GENERATED / "ceremony_catalog.py", generate_ceremony_catalog(TARGET_LINES))
    write(PROJECT / "README.md", generate_readme())
    manifest = {
        "name": "megacorp_hello_world",
        "target_lines": TARGET_LINES,
        "output": "Hello world!",
        "architecture": [
            "Domain-Driven Distraction",
            "Command Query Responsibility Stalling",
            "Event Sourcing for Events Nobody Reads",
            "Generated Ceremony Catalog",
        ],
    }
    write(PROJECT / "manifest.json", json.dumps(manifest, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
