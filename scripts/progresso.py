"""Dashboard de progresso: pontos, nível e desafios pendentes."""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent.parent
CHALLENGES_DIR = ROOT / "challenges"

LEVELS: list[tuple[int, str]] = [
    (0, "Iniciante"),
    (100, "Aprendiz de SELECT"),
    (250, "Padawan SQL"),
    (450, "Caçador de JOINs"),
    (700, "Mestre de Agregações"),
    (1000, "Arquiteto de Queries"),
    (1400, "Guru do SQL"),
    (1850, "Lenda do SQL"),
]


def level_for_points(points: int) -> tuple[int, str]:
    level_number = 1
    level_name = LEVELS[0][1]
    for index, (threshold, name) in enumerate(LEVELS, start=1):
        if points >= threshold:
            level_number = index
            level_name = name
    return level_number, level_name


def render_bar(done: int, count: int, width: int = 10) -> str:
    filled = round((done / count) * width) if count else 0
    return "█" * filled + "·" * (width - filled)


def find_challenges() -> list[pathlib.Path]:
    return sorted(CHALLENGES_DIR.glob("*/*/meta.json"))


def run_challenge_test(challenge_dir: pathlib.Path) -> bool:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(challenge_dir), "-q"],
        cwd=ROOT,
        capture_output=True,
    )
    return result.returncode == 0


def build_report() -> dict:
    topics: dict[str, dict] = {}
    total_points = 0
    earned_points = 0

    for meta_path in find_challenges():
        challenge_dir = meta_path.parent
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        topic = meta_path.parent.parent.name
        points = meta["points"]
        passed = run_challenge_test(challenge_dir)

        topics.setdefault(topic, {"total": 0, "earned": 0, "done": 0, "count": 0})
        topics[topic]["total"] += points
        topics[topic]["count"] += 1
        total_points += points
        if passed:
            topics[topic]["earned"] += points
            topics[topic]["done"] += 1
            earned_points += points

    return {"topics": topics, "total_points": total_points, "earned_points": earned_points}


def next_suggested_challenge() -> str | None:
    for meta_path in find_challenges():
        challenge_dir = meta_path.parent
        if not run_challenge_test(challenge_dir):
            return str(challenge_dir.relative_to(ROOT))
    return None


def main() -> None:
    report = build_report()
    level_number, level_name = level_for_points(report["earned_points"])

    print(
        f"Pontos: {report['earned_points']}/{report['total_points']}   "
        f"Nível: {level_name} (nível {level_number} de {len(LEVELS)})"
    )
    print()
    print("Progresso por tópico:")
    for topic, data in report["topics"].items():
        bar = render_bar(data["done"], data["count"])
        print(f"  [{bar}] {topic:<25} {data['done']}/{data['count']}")

    suggestion = next_suggested_challenge()
    print()
    if suggestion:
        print(f"Próximo desafio sugerido: {suggestion}")
    else:
        print("Todos os desafios disponíveis foram concluídos!")


if __name__ == "__main__":
    main()
