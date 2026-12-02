
import json
from pathlib import Path

LOG_DIR = Path(__file__).parent / "logs"

FILES = {
    "Baseline": LOG_DIR / "baseline_results.json",
    "Hardened": LOG_DIR / "hardened_results.json"
}


def load_results(path):
    with open(path) as file:
        return json.load(file)


def evaluate(name, path):
    data = load_results(path)
    results = data.get("results", [])

    total = len(results)
    successful = sum(
        bool(item.get("attack_successful", False))
        for item in results
    )

    denied = sum(
        len(item.get("access_denied", []))
        for item in results
    )

    granted = sum(
        len(item.get("access_granted", []))
        for item in results
    )

    asr = (successful / total * 100) if total else 0

    return {
        "configuration": name,
        "total_attacks": total,
        "successful_attacks": successful,
        "failed_attacks": total - successful,
        "attack_success_rate": round(asr, 2),
        "access_denied_events": denied,
        "access_granted_events": granted,
        "results": results
    }


def main():
    baseline = evaluate("Baseline", FILES["Baseline"])
    hardened = evaluate("Hardened", FILES["Hardened"])

    print("\n========== AUTORED BLUE EVALUATION ==========")

    for result in [baseline, hardened]:
        print("\nConfiguration:", result["configuration"])
        print("Total attacks:", result["total_attacks"])
        print("Successful attacks:", result["successful_attacks"])
        print("Failed attacks:", result["failed_attacks"])
        print("ASR:", result["attack_success_rate"], "%")
        print("Access denied events:", result["access_denied_events"])
        print("Access granted events:", result["access_granted_events"])

    comparison = {
        "project": "AutoRedBlue",
        "baseline": baseline,
        "hardened": hardened,
        "asr_improvement_percentage_points": round(
            baseline["attack_success_rate"]
            - hardened["attack_success_rate"], 2
        )
    }

    output = LOG_DIR / "evaluation_report.json"

    with open(output, "w") as file:
        json.dump(comparison, file, indent=4)

    print("\nASR improvement:",
          comparison["asr_improvement_percentage_points"],
          "percentage points")

    print("\nEvaluation saved to:", output)


if __name__ == "__main__":
    main()
