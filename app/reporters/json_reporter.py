"""JSON report formatter"""

import json
from pathlib import Path
from typing import Dict, Any
from datetime import datetime


class JSONReporter:
    """Generates JSON reports"""

    def __init__(self, output_path: Path):
        self.output_path = output_path

    def generate(self, audit_id: str, results: Dict[str, Any]) -> str:
        """Generate JSON report"""
        report = {
            "audit_id": audit_id,
            "timestamp": datetime.now().isoformat(),
            "format": "json",
            "results": results,
        }

        output_file = self.output_path / f"audit-{audit_id}.json"
        with open(output_file, "w") as f:
            json.dump(report, f, indent=2)

        return str(output_file)
