from dataclasses import dataclass
from typing import Any, Dict, List, Literal, Union


@dataclass
class Report:
    log: List[Dict[str, str]]
    tailings: List[Dict[str, Union[str, int, List[str]]]]


@dataclass
class Job:
    id: int
    machine: Dict[str, Union[str, Dict[str, Any]]]
    project: Dict[str, Any]
    status: Literal["requested", "completed"]
    report: Report
